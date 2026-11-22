"""
kg_rag.py  (Milestone 5: knowledge-grounded question answering)

User question -> find the cases/people/plots it talks about -> pull their facts
from the knowledge graph -> number them [F1], [F2], ... -> give them to the LLM
-> the LLM must answer only from those facts and cite them.

Every fact is tagged:
  explicit   stored in propertygraph_data.ttl
  inferred   made by the reasoner or our Res Judicata rule (we also say which rule)
  M4         similar-case results from the embedding model (only when asked)

The text the LLM writes is the third kind of knowledge: generated.

Try it without an API key (just shows the retrieved facts):
    python Code/kg_rag.py "Which gift cases failed because possession was never given?"
"""

import json
import re
import sys
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, RDFS

HERE = Path(__file__).resolve().parent.parent
PG = Namespace("http://propertygraph.pk/ontology#")
RES = Namespace("http://propertygraph.pk/resource/")

MAX_CASES = 7      # more than this and we only give a short summary per case
MAX_FACTS = 300    # about 8k tokens, fine for Flash-Lite

# words in a question that point to a whole group of cases
TOPIC_WORDS = {
    PG.GiftDispute: ["gift", "hiba"],
    PG.PowerOfAttorneyDispute: ["power of attorney", "attorney", "poa"],
    PG.KhasraDispute: ["khasra", "evacuee", "allot", "settlement act", "ghair mumkin", "plot"],
}
INDEX_WORDS = ["how many", "count", "each", "every", "list", "all the", "which cases", "after", "before", "most"]
JUDGE_WORDS = ["judge", "justice", "bench"]

SYSTEM_GROUNDED = (
    "You are a legal research assistant for Pakistani land and property disputes. "
    "Answer ONLY from the numbered facts you are given. After every claim, cite the fact numbers "
    "it comes from, like [F3] or [F2, F7]. Do not add cases, citations, dates or holdings that are "
    "not in the facts. If the facts are not enough to answer, say what is missing. "
    "Write plain English, under 200 words."
)
SYSTEM_LLM_ONLY = (
    "You are a legal research assistant for Pakistani land and property disputes. "
    "Answer the question from your own knowledge. Give Supreme Court of Pakistan case citations "
    "where you can. Write plain English, under 200 words."
)


def why_inferred(g, s, p, o):
    """Name the rule or schema axiom that produced an inferred triple."""
    if p == PG.notBarredBy:
        return "Res Judicata rule (SPARQL rule)"
    if p == RDF.type and o == PG.IncompleteGift:
        return "IncompleteGift = Gift with possessionGiven false"
    if p == PG.locatedIn:
        return "locatedIn is transitive"
    if p == PG.caseLocatedIn:
        return "property chain: aboutProperty then locatedIn"
    if p == PG.satOn:
        return "inverse of hasJudge"
    if p == PG.hasParty:
        return "hasAppellant / hasRespondent are sub-properties of hasParty"
    if p == PG.hasJudge:
        return "writtenBy is a sub-property of hasJudge"
    if p == RDF.type:
        return "rdfs:subClassOf or rdfs:domain/range"
    return "OWL 2 RL reasoning"


class KG:
    def __init__(self):
        self.explicit = Graph()
        self.explicit.parse(HERE / "Ontology" / "propertygraph_ontology.ttl")
        self.explicit.parse(HERE / "RDF_Knowledge_Graph" / "propertygraph_data.ttl")
        self.inferred = Graph().parse(HERE / "RDF_Knowledge_Graph" / "inferred_triples.ttl")
        self.g = self.explicit + self.inferred
        self.cases = sorted(self.g.subjects(RDF.type, PG.SupremeCourtCase),
                            key=lambda c: int(self.g.value(c, PG.reportYear)))
        sim_file = HERE / "Results" / "m4" / "similar_cases.json"
        self.similar = json.loads(sim_file.read_text()) if sim_file.exists() else {}
        self._build_index()

    # names --------------------------------------------------------------

    def name(self, x):
        if isinstance(x, Literal):
            return str(x).replace("T00:00:00", "")   # dates are stored as dateTime
        text = str(self.g.value(x, PG.citation) or self.g.value(x, RDFS.label) or str(x).split("/")[-1])
        for level in (PG.Tehsil, PG.District):          # Gujranwala is both a tehsil and a district
            if (x, RDF.type, level) in self.g:
                text += " " + level.split("#")[-1].lower()
        return text

    def _build_index(self):
        """alias text (lower case) -> list of things it may refer to"""
        idx = {}

        def add(alias, thing):
            alias = re.sub(r"\s+", " ", alias.lower()).strip()
            if len(alias) >= 4:
                idx.setdefault(alias, set()).add(thing)

        for kind in (PG.Person, PG.Judge, PG.Place, PG.LegalPrinciple, PG.Statute, PG.LandType):
            for x in self.g.subjects(RDF.type, kind):
                lab = str(self.g.value(x, RDFS.label) or "")
                add(lab, x)
                if lab.startswith("Justice "):
                    add(lab[8:], x)
                for prefix in ("Mst. ", "Major (Retd.) ", "Capt. "):
                    if lab.startswith(prefix):
                        add(lab[len(prefix):], x)
        for c in self.cases:
            add(str(self.g.value(c, PG.citation)), c)
        for st in self.g.subjects(RDF.type, PG.Statute):
            short = re.sub(r",.*", "", str(self.g.value(st, RDFS.label)))
            add(short, st)
            add(re.sub(r"\s*\d{4}$", "", short), st)     # without the year
        self.index = idx

    # finding what the question is about ---------------------------------

    def link(self, question):
        q = " " + re.sub(r"\s+", " ", question.lower()) + " "
        found = {}
        # Khasra numbers like 737/257
        for k in re.findall(r"\d+(?:/\d+)+", q):
            for p in self.g.subjects(PG.khasraNumber, Literal(k)):
                found[p] = "Khasra " + k
        # names, longest first, so 'land settlement act' wins over 'settlement'
        taken = q
        for alias in sorted(self.index, key=len, reverse=True):
            if re.search(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])", taken):
                for x in self.index[alias]:
                    found[x] = alias
                taken = taken.replace(alias, " ")
        return found

    def cases_for(self, thing):
        """All cases connected to a person, plot, place, principle, statute or case."""
        g = self.g
        if thing in self.cases:
            return {thing}
        out = set()
        out |= set(g.subjects(PG.hasParty, thing)) | set(g.objects(thing, PG.satOn))
        for tx in set(g.subjects(PG.fromPerson, thing)) | set(g.subjects(PG.toPerson, thing)):
            out |= set(g.subjects(PG.hasTransaction, tx))
        out |= set(g.subjects(PG.aboutProperty, thing)) | set(g.subjects(PG.discussesPrinciple, thing))
        for p in g.subjects(PG.locatedIn, thing):                 # places (uses inferred locatedIn)
            out |= set(g.subjects(PG.aboutProperty, p))
        for sec in set(g.subjects(PG.partOf, thing)) | {thing}:  # statutes and sections
            out |= set(g.subjects(PG.appliesSection, sec))
        for p in g.subjects(PG.claimedLandType, thing):
            out |= set(g.subjects(PG.aboutProperty, p))
        return {c for c in out if c in self.cases}

    # collecting facts ---------------------------------------------------

    def _add(self, facts, seen, s, p, o):
        if (s, p, o) in seen or (s, p, o) not in self.g:
            return
        seen.add((s, p, o))
        if (s, p, o) in self.explicit:
            kind, why = "explicit", ""
        else:
            kind, why = "inferred", why_inferred(self.g, s, p, o)
        pname = "type" if p == RDF.type else str(self.g.value(p, RDFS.label) or str(p).split("#")[-1])
        facts.append({"subject": self.name(s), "predicate": pname, "object": self.name(o),
                      "kind": kind, "why": why, "triple": (str(s), str(p), str(o))})

    def case_facts(self, c, facts, seen, short=False):
        g = self.g
        add = lambda s, p, o: self._add(facts, seen, s, p, o)
        add(c, RDFS.label, g.value(c, RDFS.label))
        for p in (PG.hasDisputeType, PG.outcome, PG.mainPoint, PG.reportYear):
            for o in g.objects(c, p):
                add(c, p, o)
        for tx in g.objects(c, PG.hasTransaction):
            add(c, PG.hasTransaction, tx)
            for p in (PG.hasStatus, PG.possessionGiven):
                for o in g.objects(tx, p):
                    add(tx, p, o)
            if (tx, RDF.type, PG.IncompleteGift) in g:
                add(tx, RDF.type, PG.IncompleteGift)
            if short:
                continue
            for p in (PG.fromPerson, PG.toPerson, PG.transactionOf, PG.documentType, PG.isRegistered,
                      PG.transactionDate, PG.canSell, PG.receiverRelation, PG.courtNote):
                for o in g.objects(tx, p):
                    add(tx, p, o)
                    if p == PG.fromPerson and (o, PG.isPardanashin, None) in g:
                        add(o, PG.isPardanashin, g.value(o, PG.isPardanashin))
        for prop in g.objects(c, PG.aboutProperty):              # kept even in short mode
            add(c, PG.aboutProperty, prop)
            for place in g.objects(prop, PG.locatedIn):          # explicit and inferred
                add(prop, PG.locatedIn, place)
            if short:
                continue
            for p in (PG.khasraNumber, PG.area, PG.recordedLandType, PG.claimedLandType, PG.landTypeChecked):
                for o in g.objects(prop, p):
                    add(prop, p, o)
        if short:
            return
        for p in (PG.decisionDate, PG.hasAppellant, PG.hasRespondent, PG.hasJudge, PG.writtenBy,
                  PG.appliesSection, PG.discussesPrinciple, PG.citesCase):
            for o in g.objects(c, p):
                add(c, p, o)
        for place in g.objects(c, PG.caseLocatedIn):
            if (place, RDF.type, PG.Province) in g or (place, RDF.type, PG.District) in g:
                add(c, PG.caseLocatedIn, place)
        for claim in g.objects(c, PG.hasClaim):
            add(c, PG.hasClaim, claim)
            for p in (PG.claimAbout, PG.claimGround, PG.courtNote, PG.notBarredBy):
                for o in g.objects(claim, p):
                    add(claim, p, o)
        for old in g.objects(c, PG.hasEarlierDecision):
            add(c, PG.hasEarlierDecision, old)
            for p in (PG.decidedParcel, PG.decisionYear, PG.courtNote):
                for o in g.objects(old, p):
                    add(old, p, o)
        for sec in g.objects(c, PG.appliesSection):
            for p in (PG.about, PG.coversLandType):
                for o in g.objects(sec, p):
                    add(sec, p, o)

    def retrieve(self, question):
        q = question.lower()
        linked = self.link(question)
        focus = set()
        for thing in linked:
            focus |= self.cases_for(thing)
        topic_cases = set()
        for dtype, words in TOPIC_WORDS.items():
            if any(w in q for w in words):
                topic_cases |= set(self.g.subjects(PG.hasDisputeType, dtype))
        # named things narrow the search; a topic word alone brings in that whole group
        if not focus:
            focus = topic_cases
        elif topic_cases and len(focus & topic_cases) > 0:
            focus &= topic_cases

        facts, seen = [], set()
        wants_index = any(w in q for w in INDEX_WORDS) or not focus
        if wants_index:   # one short line per case so the LLM can count and filter
            for c in self.cases:
                for p in (RDFS.label, PG.hasDisputeType, PG.reportYear, PG.outcome):
                    for o in self.g.objects(c, p):
                        self._add(facts, seen, c, p, o)
                for tx in self.g.objects(c, PG.hasTransaction):
                    self._add(facts, seen, c, PG.hasTransaction, tx)
                    self._add(facts, seen, tx, PG.hasStatus, self.g.value(tx, PG.hasStatus))
        if any(w in q for w in JUDGE_WORDS) and not any((x, RDF.type, PG.Judge) in self.g for x in linked):
            for c in self.cases:
                for j in self.g.objects(c, PG.hasJudge):
                    self._add(facts, seen, c, PG.hasJudge, j)

        ordered = [c for c in self.cases if c in focus]
        short = len(ordered) > MAX_CASES
        judges = [x for x in linked if (x, RDF.type, PG.Judge) in self.g]
        for c in ordered:
            for j in judges:   # judge questions: which cases they sat on, and who the parties were
                self._add(facts, seen, j, PG.satOn, c)
                for party in self.g.objects(c, PG.hasParty):
                    self._add(facts, seen, c, PG.hasParty, party)
            self.case_facts(c, facts, seen, short=short)

        if "similar" in q or "like" in q:
            for c in ordered[:3]:
                for s in self.similar.get(self.name(c), []):
                    facts.append({"subject": self.name(c), "predicate": "is similar to (M4 embeddings + rules)",
                                  "object": f"{s['case']} (score {s['score']}; shared: {', '.join(s['shared']) or 'none'})",
                                  "kind": "M4", "why": "TransE cosine + shared principles/sections", "triple": None})

        facts = facts[:MAX_FACTS]
        for i, f in enumerate(facts, 1):
            f["id"] = f"F{i}"
        return {"question": question, "linked": {self.name(k): v for k, v in linked.items()},
                "cases": [self.name(c) for c in ordered], "facts": facts}

    @staticmethod
    def facts_text(facts):
        lines = []
        for f in facts:
            tag = f"inferred: {f['why']}" if f["kind"] == "inferred" else f["kind"]
            lines.append(f"[{f['id']}] {f['subject']} | {f['predicate']} | {f['object']}  ({tag})")
        return "\n".join(lines)


def cited_ids(answer):
    ids = []
    for group in re.findall(r"\[(F\d+(?:\s*,\s*F?\d+)*)\]", answer):
        for part in group.split(","):
            part = part.strip()
            ids.append(part if part.startswith("F") else "F" + part)
    return list(dict.fromkeys(ids))


def ask(kg, question, llm_only=False):
    """Returns a dict with the answer, the facts it used and the full retrieval."""
    import llm
    if llm_only:
        return {"question": question, "answer": llm.generate(question, system=SYSTEM_LLM_ONLY), "mode": "LLM only"}
    r = kg.retrieve(question)
    prompt = f"Question: {question}\n\nFacts from the knowledge graph:\n{KG.facts_text(r['facts'])}"
    answer = llm.generate(prompt, system=SYSTEM_GROUNDED)
    used = cited_ids(answer)
    r.update({"answer": answer, "mode": "LLM + KG",
              "used": [f for f in r["facts"] if f["id"] in used]})
    return r


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    question = " ".join(sys.argv[1:]) or "Which gift cases failed because possession was never given?"
    kg = KG()
    r = kg.retrieve(question)
    print("Linked:", r["linked"])
    print("Cases:", r["cases"])
    print(f"{len(r['facts'])} facts")
    print(KG.facts_text(r["facts"]))
