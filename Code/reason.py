"""
reason.py

Loads the ontology and the data, runs the OWL 2 RL reasoner (owlrl library)
and then our own Res Judicata rule. It saves:

  RDF_Knowledge_Graph/inferred_triples.ttl   the new facts the reasoner found
  Results/inference_examples.txt             worked examples: facts -> rule -> new fact

Run from the project folder:
    python Code/reason.py
"""

from pathlib import Path

import owlrl
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import OWL, RDF, RDFS, XSD

HERE = Path(__file__).resolve().parent.parent
ONTOLOGY = HERE / "Ontology" / "propertygraph_ontology.ttl"
DATA = HERE / "RDF_Knowledge_Graph" / "propertygraph_data.ttl"
RULE = HERE / "SPARQL_Queries" / "RULE_res_judicata.rq"
KG_DIR = HERE / "RDF_Knowledge_Graph"
RESULTS = HERE / "Results"

PG = Namespace("http://propertygraph.pk/ontology#")
RES = Namespace("http://propertygraph.pk/resource/")


def load_explicit():
    g = Graph()
    g.parse(ONTOLOGY)
    g.parse(DATA)
    return g


def run_reasoning(g):
    """OWL 2 RL reasoning first, then our SPARQL rule, then OWL 2 RL again
    in case the rule output lets the reasoner find anything else."""
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    g.update(RULE.read_text(encoding="utf-8"))
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    return g


def is_useful(triple):
    """
    The reasoner also adds a lot of boring facts, like 'x sameAs x' or
    'every class is a subclass of owl:Thing'. We only keep new facts about
    our own cases, people, plots and places.
    """
    s, p, o = triple
    if not str(s).startswith(str(RES)):
        return False
    if p == RDF.type:
        return str(o).startswith(str(PG))
    return str(p).startswith(str(PG))


def short(term):
    """Print a URI in a short readable way."""
    text = str(term)
    text = text.replace(str(PG), "pg:").replace(str(RES), "res:")
    text = text.replace(str(RDF), "rdf:").replace(str(RDFS), "rdfs:")
    if isinstance(term, Literal):
        return '"' + text + '"'
    return text


def show(triple):
    return "  " + "  ".join(short(t) for t in triple)


def check(explicit, full, facts, new_fact):
    """Make sure the example really works: facts are stored, new fact is not stored but inferred."""
    for f in facts:
        assert f in explicit, "explicit fact missing: " + show(f)
    assert new_fact not in explicit, "this fact is already stored: " + show(new_fact)
    assert new_fact in full, "reasoner did not infer: " + show(new_fact)


def main():
    explicit = load_explicit()
    full = run_reasoning(load_explicit())

    inferred = Graph()
    inferred.bind("pg", PG)
    inferred.bind("res", RES)
    for t in full:
        if t not in explicit and is_useful(t):
            inferred.add(t)

    inferred.serialize(KG_DIR / "inferred_triples.ttl", format="turtle")

    onto_count = len(Graph().parse(ONTOLOGY))
    data_count = len(Graph().parse(DATA))
    print("Ontology triples :", onto_count)
    print("Data triples     :", data_count)
    print("Explicit total   :", len(explicit))
    print("Useful inferred  :", len(inferred))

    # Worked inference examples. Each one is checked against the graphs.
    case_1987 = RES["case/1987-SCMR-1618"]
    gift_1986 = RES["transaction/2016-SCMR-662/gift-1986"]
    plot_737 = RES["property/1987-SCMR-1618/khasra-737-257"]
    khokharke = RES["place/village/khokharke"]
    tehsil = RES["place/tehsil/gujranwala"]
    district = RES["place/district/gujranwala"]
    punjab = RES["place/province/punjab"]
    claim = RES["claim/1987-SCMR-1618/mukhbari-claim"]
    earlier = RES["earlier-decision/1987-SCMR-1618/proceedings-1963"]
    plot_736 = RES["property/1987-SCMR-1618/khasra-736-257"]
    shafiur = RES["judge/shafiur-rahman"]
    rasul = RES["person/hakim-ghulam-rasul"]
    false = Literal(False, datatype=XSD.boolean)

    examples = [
        {
            "title": "Incomplete gift (owl:equivalentClass with owl:hasValue)",
            "facts": [
                (gift_1986, RDF.type, PG.Gift),
                (gift_1986, PG.possessionGiven, false),
            ],
            "rule": "pg:IncompleteGift is defined as pg:Gift AND (pg:possessionGiven value false). "
                    "Any gift where possession was not given is put in this class by the reasoner.",
            "new": (gift_1986, RDF.type, PG.IncompleteGift),
            "why": "Used by Q01 to find gift cases that failed because possession was never handed over.",
        },
        {
            "title": "Plot is in Punjab (owl:TransitiveProperty)",
            "facts": [
                (plot_737, PG.locatedIn, khokharke),
                (khokharke, PG.locatedIn, tehsil),
                (tehsil, PG.locatedIn, district),
                (district, PG.locatedIn, punjab),
            ],
            "rule": "pg:locatedIn is an owl:TransitiveProperty, so locatedIn(a, b) and locatedIn(b, c) gives locatedIn(a, c).",
            "new": (plot_737, PG.locatedIn, punjab),
            "why": "We never typed 'Khasra 737/257 is in Punjab'. Used by Q06.",
        },
        {
            "title": "Case is located in Punjab (owl:propertyChainAxiom)",
            "facts": [
                (case_1987, PG.aboutProperty, plot_737),
                (plot_737, PG.locatedIn, khokharke),
            ],
            "rule": "pg:caseLocatedIn has the chain pg:aboutProperty then pg:locatedIn. Together with the "
                    "transitive locatedIn above, the case gets every place of its plot.",
            "new": (case_1987, PG.caseLocatedIn, punjab),
            "why": "Lets us search cases by province without storing it for every case.",
        },
        {
            "title": "Judge sat on the case (owl:inverseOf)",
            "facts": [
                (case_1987, PG.hasJudge, shafiur),
            ],
            "rule": "pg:hasJudge owl:inverseOf pg:satOn, so hasJudge(case, judge) gives satOn(judge, case).",
            "new": (shafiur, PG.satOn, case_1987),
            "why": "Used by Q05 and Q10.",
        },
        {
            "title": "Appellant is a party (rdfs:subPropertyOf)",
            "facts": [
                (case_1987, PG.hasAppellant, rasul),
            ],
            "rule": "pg:hasAppellant rdfs:subPropertyOf pg:hasParty, so every appellant is also a party.",
            "new": (case_1987, PG.hasParty, rasul),
            "why": "Used by Q10, which asks only for 'parties' and does not care about the role.",
        },
        {
            "title": "Khasra parcel is a Property (rdfs:subClassOf)",
            "facts": [
                (plot_737, RDF.type, PG.LandParcel),
            ],
            "rule": "pg:LandParcel rdfs:subClassOf pg:Property.",
            "new": (plot_737, RDF.type, PG.Property),
            "why": "Used by Q06, which asks for any kind of property.",
        },
        {
            "title": "Res Judicata does not apply (our own SPARQL rule)",
            "facts": [
                (case_1987, PG.hasClaim, claim),
                (case_1987, PG.hasEarlierDecision, earlier),
                (claim, PG.claimAbout, plot_737),
                (earlier, PG.decidedParcel, plot_736),
            ],
            "rule": "If a claim is about a plot that the earlier decision did not decide, the earlier decision "
                    "cannot bar the claim (SPARQL_Queries/RULE_res_judicata.rq). "
                    "The earlier decision covered Khasra 736/257 only, the claim is about 737/257.",
            "new": (claim, PG.notBarredBy, earlier),
            "why": "Used by Q02 to answer the Res Judicata question.",
        },
    ]

    lines = ["Inference examples", "Format: Explicit facts -> Rule or schema knowledge -> Inferred fact", ""]
    for i, ex in enumerate(examples, 1):
        check(explicit, full, ex["facts"], ex["new"])
        lines.append(str(i) + ". " + ex["title"])
        lines.append("Explicit facts (stored in propertygraph_data.ttl):")
        lines.extend(show(f) for f in ex["facts"])
        lines.append("Rule or schema knowledge:")
        lines.append("  " + ex["rule"])
        lines.append("Inferred fact (not stored, produced by reasoning):")
        lines.append(show(ex["new"]))
        lines.append("Why it matters: " + ex["why"])
        lines.append("")

    # quick totals per kind of inferred fact, useful for the report
    lines.append("How many inferred facts of each kind:")
    counts = {}
    for s, p, o in inferred:
        key = "rdf:type " + short(o) if p == RDF.type else short(p)
        counts[key] = counts.get(key, 0) + 1
    for key, n in sorted(counts.items(), key=lambda x: -x[1]):
        lines.append("  " + key + ": " + str(n))

    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "inference_examples.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("All", len(examples), "inference examples checked and saved.")


if __name__ == "__main__":
    main()
