"""
build_kg.py

Turns our collected case data (Dataset/cases.json and Dataset/statutes.json)
into an RDF knowledge graph in Turtle format.

We collected 17 judgments in total, but for Iteration 1 we only use the 12 that
match our topic best and have the easiest names and terms:
  - 6 gift (Hiba) cases
  - 3 power of attorney fraud cases
  - 3 Khasra (plot number) and evacuee land cases

Run from the project folder:
    python Code/build_kg.py
Output:
    RDF_Knowledge_Graph/propertygraph_data.ttl
"""

import json
import re
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, RDFS, XSD

HERE = Path(__file__).resolve().parent.parent
DATASET = HERE / "Dataset"
OUT_FILE = HERE / "RDF_Knowledge_Graph" / "propertygraph_data.ttl"

PG = Namespace("http://propertygraph.pk/ontology#")
RES = Namespace("http://propertygraph.pk/resource/")

# The 12 cases we picked for this iteration
SELECTED_CASES = [
    # gift (Hiba) cases
    "2016-SCMR-662",   # Mst. Saadia v. Mst. Gul Bibi
    "2003-SCMR-41",    # Muhammad Yaqoob v. Feroze Khan
    "2020-SCMR-276",   # Muhammad Sarwar v. Mumtaz Bibi
    "2005-SCMR-911",   # Khalil Ahmad v. Abdul Jabbar Khan
    "1993-SCMR-2018",  # Fazal Muhammad Bhatti v. Mst. Saeeda Akhtar
    "2000-SCMR-1021",  # Mst. Hajran Bibi v. Mst. Maryam Bibi
    # power of attorney fraud cases
    "2008-SCMR-1199",  # Zeb Ellahi v. Muhammad Ramzan
    "2002-SCMR-1801",  # Ghulam Muhammad v. Farooq Ahmed
    "2014-SCMR-1469",  # Mst. Zaitoon Begum v. Nazar Hussain
    # Khasra (plot number) and evacuee land cases
    "1987-SCMR-1618",  # Hakim Ghulam Rasul v. Karam Hussain Shah
    "2006-SCMR-562",   # Major (Retd.) Barkat Ali v. Qaim Din
    "1994-SCMR-456",   # Capt. Asmat Hayat Khan v. Yousaf Masih
]

# Simple lookup tables to turn the codes in our JSON into ontology terms
DISPUTE_TYPES = {
    "GiftDispute": PG.GiftDispute,
    "PowerOfAttorneyDispute": PG.PowerOfAttorneyDispute,
    "EvacueeLandDispute": PG.KhasraDispute,
}

PROPERTY_CLASSES = {
    "ResidentialHouse": PG.House,
    "AgriculturalLand": PG.AgriculturalLand,
    "LandParcel": PG.LandParcel,
}

TRANSACTION_CLASSES = {
    "Hiba": PG.Gift,
    "Sale": PG.Sale,
    "PowerOfAttorney": PG.PowerOfAttorney,
    "Allotment": PG.Allotment,
    "Auction": PG.Auction,
}

DOCUMENT_NAMES = {
    "GiftDeed": "Gift deed",
    "GiftMutation": "Gift mutation",
    "SaleDeed": "Sale deed",
    "SaleMutation": "Sale mutation",
    "GeneralPowerOfAttorney": "General power of attorney",
    "AllotmentOrder": "Allotment order",
    "AuctionSale": "Auction sale",
}

STATUSES = {
    "Valid": PG.Valid,
    "Void": PG.Void,
    "NotProved": PG.NotProved,
    "Unexamined": PG.NotDecided,
}

LAND_TYPES = {
    "GhairMumkinHouse": PG.GhairMumkinHouse,
    "GhairMumkinAbadi": PG.GhairMumkinAbadi,
    "AgriculturalLand": PG.AgriculturalLandType,
}


def slug(text):
    """Make a short, URL safe name out of any text. 'Mst. Gul Bibi' becomes 'mst-gul-bibi'."""
    text = text.lower().replace("&", "and")
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


# Dates are stored as xsd:dateTime because the HermiT reasoner in Protege
# does not accept xsd:date.


def citation_year(citation):
    """Pull the year out of a citation like '2016 SCMR 662' or 'PLD 1964 SC 143'."""
    match = re.search(r"(19|20)\d\d", citation)
    return int(match.group(0)) if match else None


def clean(text):
    """Small text clean up: trim spaces and replace long dashes with a normal hyphen."""
    if text is None:
        return None
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    return re.sub(r"\s+", " ", text).strip()


def add_person(g, name, is_judge=False):
    """Add a person (or judge) once and return the URI."""
    if is_judge:
        uri = RES["judge/" + slug(name)]
        g.add((uri, RDF.type, PG.Judge))
        g.add((uri, RDFS.label, Literal("Justice " + name)))
    else:
        uri = RES["person/" + slug(name)]
        g.add((uri, RDF.type, PG.Person))
        g.add((uri, RDFS.label, Literal(clean(name))))
    return uri


def add_place(g, place_class, folder, name):
    uri = RES["place/" + folder + "/" + slug(name)]
    g.add((uri, RDF.type, place_class))
    g.add((uri, RDFS.label, Literal(clean(name))))
    return uri


def add_location_chain(g, location):
    """
    Builds village -> tehsil -> district -> province links and returns the
    smallest place we know, so the property can be linked to it.
    We only store the direct step. The reasoner works out the rest.
    """
    levels = [
        ("village", PG.Village, location.get("village")),
        ("tehsil", PG.Tehsil, location.get("tehsil")),
        ("district", PG.District, location.get("district")),
        ("province", PG.Province, location.get("province")),
    ]
    places = []
    for folder, place_class, name in levels:
        if name:
            places.append(add_place(g, place_class, folder, name))

    # link each place only to the next bigger one
    for small, big in zip(places, places[1:]):
        g.add((small, PG.locatedIn, big))

    return places[0] if places else None


def main():
    cases = json.loads((DATASET / "cases.json").read_text(encoding="utf-8"))["cases"]
    law = json.loads((DATASET / "statutes.json").read_text(encoding="utf-8"))

    g = Graph()
    g.bind("pg", PG)
    g.bind("res", RES)

    court = RES["court/supreme-court-of-pakistan"]
    g.add((court, RDF.type, PG.Court))
    g.add((court, RDFS.label, Literal("Supreme Court of Pakistan")))

    picked = [c for c in cases if c["id"] in SELECTED_CASES]
    print("Cases picked:", len(picked))

    used_sections = set()
    used_principles = set()

    for case in picked:
        c = RES["case/" + case["id"]]
        g.add((c, RDF.type, PG.SupremeCourtCase))
        g.add((c, RDFS.label, Literal(clean(case["title"]) + " (" + case["citation"] + ")")))
        g.add((c, PG.citation, Literal(case["citation"])))
        g.add((c, PG.reportYear, Literal(citation_year(case["citation"]), datatype=XSD.integer)))
        g.add((c, PG.caseNumber, Literal(case["case_no"])))
        if case.get("decision_date"):
            g.add((c, PG.decisionDate, Literal(case["decision_date"] + "T00:00:00", datatype=XSD.dateTime)))
        g.add((c, PG.outcome, Literal(clean(case["outcome_text"]))))
        g.add((c, PG.mainPoint, Literal(clean(case["principle"]))))
        g.add((c, RDFS.comment, Literal(clean(case["summary"]))))
        g.add((c, PG.sourceURL, Literal(case["url"], datatype=XSD.anyURI)))
        g.add((c, PG.decidedBy, court))
        g.add((c, PG.hasDisputeType, DISPUTE_TYPES[case["dispute_type"]]))

        # bench and author
        for judge_name in case["bench"]:
            g.add((c, PG.hasJudge, add_person(g, judge_name, is_judge=True)))
        if case.get("author"):
            # writtenBy is a sub property of hasJudge in the ontology
            g.add((c, PG.writtenBy, add_person(g, case["author"], is_judge=True)))

        # parties
        for name in case["appellants"]:
            g.add((c, PG.hasAppellant, add_person(g, name)))
        for name in case["respondents"]:
            g.add((c, PG.hasRespondent, add_person(g, name)))

        # properties and where they are
        smallest_place = add_location_chain(g, case["location"])
        property_uris = {}
        for prop in case["properties"]:
            p = RES["property/" + case["id"] + "/" + prop["key"]]
            property_uris[prop["key"]] = p
            g.add((p, RDF.type, PROPERTY_CLASSES[prop["class"]]))
            g.add((p, RDFS.label, Literal(clean(prop["label"]))))
            if prop.get("khasra"):
                g.add((p, PG.khasraNumber, Literal(prop["khasra"])))
            if prop.get("area"):
                g.add((p, PG.area, Literal(prop["area"])))
            if prop.get("recorded_classification"):
                g.add((p, PG.recordedLandType, LAND_TYPES[prop["recorded_classification"]]))
            if prop.get("alleged_classification"):
                g.add((p, PG.claimedLandType, LAND_TYPES[prop["alleged_classification"]]))
                g.add((p, PG.landTypeChecked,
                       Literal(bool(prop.get("classification_examined")), datatype=XSD.boolean)))
            if smallest_place is not None:
                g.add((p, PG.locatedIn, smallest_place))
            g.add((c, PG.aboutProperty, p))

        # transactions (gift, sale, power of attorney, allotment, auction)
        for t in case["transactions"]:
            tx = RES["transaction/" + case["id"] + "/" + t["key"]]
            g.add((tx, RDF.type, TRANSACTION_CLASSES[t["type"]]))
            label = TRANSACTION_CLASSES[t["type"]].split("#")[-1]
            label = re.sub(r"(?<!^)(?=[A-Z])", " ", label)  # PowerOfAttorney -> Power Of Attorney
            g.add((tx, RDFS.label, Literal(label + " from " + clean(t["from"]) + " to " + clean(t["to"]))))
            g.add((c, PG.hasTransaction, tx))
            g.add((tx, PG.fromPerson, add_person(g, t["from"])))
            g.add((tx, PG.toPerson, add_person(g, t["to"])))
            g.add((tx, PG.hasStatus, STATUSES[t["status"]]))
            g.add((tx, PG.documentType, Literal(DOCUMENT_NAMES[t["instrument"]])))
            if t.get("date"):
                g.add((tx, PG.transactionDate, Literal(t["date"] + "T00:00:00", datatype=XSD.dateTime)))
            if t.get("registered") is not None:
                g.add((tx, PG.isRegistered, Literal(t["registered"], datatype=XSD.boolean)))
            if t.get("possession_delivered") is not None:
                g.add((tx, PG.possessionGiven, Literal(t["possession_delivered"], datatype=XSD.boolean)))
            if t.get("power_to_sell") is not None:
                g.add((tx, PG.canSell, Literal(t["power_to_sell"], datatype=XSD.boolean)))
            if t.get("beneficiary_relation"):
                g.add((tx, PG.receiverRelation, Literal(t["beneficiary_relation"])))
            if t.get("principal_pardanashin"):
                g.add((RES["person/" + slug(t["from"])], PG.isPardanashin, Literal(True, datatype=XSD.boolean)))
            if t.get("note"):
                g.add((tx, PG.courtNote, Literal(clean(t["note"]))))

            # one transaction can cover one plot or a list of plots
            props = t["property"] if isinstance(t["property"], list) else [t["property"]]
            for key in props:
                g.add((tx, PG.transactionOf, property_uris[key]))

        # earlier decisions and new claims (only 1987 SCMR 1618 has these)
        for old in case.get("prior_proceedings", []):
            e = RES["earlier-decision/" + case["id"] + "/" + old["key"]]
            g.add((e, RDF.type, PG.EarlierDecision))
            g.add((e, RDFS.label, Literal(clean(old["label"]))))
            g.add((e, PG.decisionYear, Literal(old["year"], datatype=XSD.integer)))
            g.add((e, PG.courtNote, Literal(clean(old["note"]))))
            for key in old["parcels"]:
                g.add((e, PG.decidedParcel, property_uris[key]))
            g.add((c, PG.hasEarlierDecision, e))

        for claim in case.get("claims", []):
            cl = RES["claim/" + case["id"] + "/" + claim["key"]]
            g.add((cl, RDF.type, PG.Claim))
            g.add((cl, RDFS.label, Literal(clean(claim["label"]))))
            g.add((cl, PG.claimGround, Literal(clean(claim["ground"]))))
            g.add((cl, PG.courtNote, Literal(clean(claim["supreme_court_view"]))))
            for key in claim["parcels"]:
                g.add((cl, PG.claimAbout, property_uris[key]))
            g.add((c, PG.hasClaim, cl))

        # older judgments cited by this case
        for cited in case["precedents"]:
            old_case = RES["case/" + slug(cited).upper()]
            g.add((old_case, RDF.type, PG.LegalCase))
            g.add((old_case, PG.citation, Literal(cited)))
            g.add((old_case, PG.reportYear, Literal(citation_year(cited), datatype=XSD.integer)))
            name = law["precedent_names"].get(cited)
            g.add((old_case, RDFS.label, Literal(name + " (" + cited + ")" if name else cited)))
            g.add((c, PG.citesCase, old_case))

        for code in case["provisions"]:
            used_sections.add(code)
            g.add((c, PG.appliesSection, RES["section/" + code]))
        for code in case["doctrines"]:
            used_principles.add(code)
            g.add((c, PG.discussesPrinciple, RES["principle/" + code]))

    # statutes and sections (all sections we collected, not only the used ones)
    for statute in law["statutes"]:
        s = RES["statute/" + statute["id"]]
        g.add((s, RDF.type, PG.Statute))
        g.add((s, RDFS.label, Literal(clean(statute["label"]))))
        for sec in statute["sections"]:
            code = statute["id"] + "/" + sec["id"]
            sec_uri = RES["section/" + code]
            g.add((sec_uri, RDF.type, PG.Section))
            g.add((sec_uri, RDFS.label, Literal(sec["label"] + ", " + clean(statute["short"]))))
            g.add((sec_uri, PG.about, Literal(clean(sec["about"]))))
            g.add((sec_uri, PG.partOf, s))

    # Section 10 of the Land Settlement Act 1958 only covers agricultural land
    g.add((RES["section/DPLSA-1958/s10"], PG.coversLandType, PG.AgriculturalLandType))

    # legal principles used by our 12 cases
    for p in law["doctrines"]:
        if p["id"] in used_principles:
            uri = RES["principle/" + p["id"]]
            g.add((uri, RDF.type, PG.LegalPrinciple))
            g.add((uri, RDFS.label, Literal(clean(p["label"]))))

    missing = [s for s in used_sections if (RES["section/" + s], RDF.type, PG.Section) not in g]
    if missing:
        print("Warning, sections used but not described:", missing)

    OUT_FILE.parent.mkdir(exist_ok=True)
    g.serialize(OUT_FILE, format="turtle")
    print("Triples written:", len(g))
    print("Saved to", OUT_FILE)


if __name__ == "__main__":
    main()
