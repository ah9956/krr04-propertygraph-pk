"""
evaluate.py  (Milestone 5: LLM only vs LLM + knowledge graph)

Asks 10 of our competency questions in two ways:
  A) LLM only: the question goes straight to Gemini
  B) LLM + KG: our retriever adds numbered graph facts and Gemini must cite them

Each answer is checked against the right answer from our SPARQL results
(Phase 1). A question counts as correct when the answer contains at least 80%
of the key points. Citations in the answer that are not in our graph are
listed so we can check them by hand for hallucinations.

Uses 20 Gemini calls (well inside the free limit). Run from the project folder:
    python Code/evaluate.py             (needs the API key in .env)
    python Code/evaluate.py --dry-run   (no LLM, only checks retrieval)

Outputs in Results/evaluation/:
  evaluation.csv     the comparison table
  answers.md         every answer in full, plus the facts the grounded answer cited
  explanations.md    3 answers traced back to explicit facts, inferred facts and rules
"""

import csv
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kg_rag import KG, PG, ask  # noqa: E402

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "Results" / "evaluation"

# question, key points (each key point is a list of accepted spellings), right answer in short
QUESTIONS = [
    ("CQ1", "Which Supreme Court gift (Hiba) cases decided that the gift was void or not proved because physical possession was never given?",
     [["2003 scmr 41"], ["2016 scmr 662"], ["possession"]],
     "2003 SCMR 41 (gift void) and 2016 SCMR 662 (both gifts not proved); possession was never handed over."),
    ("CQ2", "An earlier decision covered Khasra No. 736/257. Can a new claim about Khasra No. 737/257 be dismissed under Res Judicata?",
     [["736/257"], ["737/257"], ["different", "not the same", "separate", "another plot"], ["no,", "no.", "cannot", "can't", "not barred", "does not apply", "not apply"]],
     "No. The 1963 decision was about Khasra 736/257, a different plot, so Res Judicata does not apply (1987 SCMR 1618)."),
    ("CQ3", "In 1987 SCMR 1618, why was Khasra No. 737/257 said to be not transferable under Section 10 of the Land Settlement Act 1958, and what did the Court actually decide?",
     [["ghair mumkin"], ["agricultural"], ["remand", "sent back", "fresh", "reconsider", "re-examin"],
      ["not examined", "never examined", "not been examined", "unexamined", "not checked", "never checked", "not decided", "never decided", "not determined"]],
     "It was claimed to be a Ghair Mumkin house, and Section 10 only covers agricultural land. That was never examined, so the Court upheld the remand; it did not rule the land non-transferable."),
    ("CQ4", "How many of our cases are there of each dispute type, and how many transactions in each type were found void or not proved?",
     [["6"], ["3"], ["4"], ["2"]],
     "Gift 6 cases (4 void/not proved), power of attorney 3 (4), Khasra 3 (2)."),
    ("CQ5", "Which judges sat on more than one case in the collection?",
     [["bhagwandas"], ["shafiur"]],
     "Justice Rana Bhagwandas (2002 SCMR 1801, 2006 SCMR 562) and Justice Shafiur Rahman (1987 SCMR 1618, 1993 SCMR 2018)."),
    ("CQ6", "Which disputed properties are in Punjab, and in which district and village?",
     [["khokharke"], ["gujranwala"], ["kharian"], ["gujrat"], ["dhudhial"], ["jhelum"]],
     "13 properties, e.g. 4 Khasra plots in Khokharke (Gujranwala), 2 at Kharian (Gujrat), land at Dhudhial (Jhelum)."),
    ("CQ7", "In each power of attorney case, was the sale cancelled, and what fraud warning signs were there?",
     [["2002 scmr 1801"], ["2008 scmr 1199"], ["2014 scmr 1469"], ["pardanashin"], ["brother"]],
     "2002 SCMR 1801 void (pardanashin owner, sold to her brother); 2008 SCMR 1199 void (no power to sell, sold to attorney's brother); 2014 SCMR 1469 upheld."),
    ("CQ10", "Who were the parties in the cases where Justice Shafiur Rahman was on the bench?",
     [["hakim ghulam rasul"], ["karam hussain shah"], ["fazal muhammad bhatti"], ["saeeda akhtar"]],
     "1987 SCMR 1618: Hakim Ghulam Rasul, Karam Hussain Shah; 1993 SCMR 2018: Fazal Muhammad Bhatti, Mst. Saeeda Akhtar."),
    ("CQ11", "Which Khasra numbers were allotted to Faqiria, how big was each plot, and who bought them later?",
     [["681/108/1/2"], ["736/257"], ["737/257"], ["856/544/502/3"], ["hakim ghulam rasul"]],
     "681/108/1/2 (4 Marlas), 736/257 (15 Marlas), 737/257 (15 Marlas), 856/544/502/3 (4.5 Marlas) in Khokharke; later sold to Hakim Ghulam Rasul."),
    ("CQ14", "Who received property with a fraud warning sign, either from a pardanashin woman or from an attorney who had no power to sell?",
     [["ghulam muhammad"], ["brother"], ["zaitoon"], ["2002 scmr 1801"], ["2008 scmr 1199"]],
     "Ghulam Muhammad (2002, from a pardanashin woman, void); the attorney's brother (2008, no power to sell, void); the attorney of Mst. Zaitoon Begum (2014, valid)."),
]
EXPLAIN = ["CQ2", "CQ6", "CQ10"]     # answers we trace in explanations.md
CITATION = re.compile(r"\b(?:(?:19|20)\d\d\s+(?:SCMR|PLD|CLC|MLD|YLR|SCR|PLJ)\s+\d+|PLD\s+(?:19|20)\d\d\s+\w+\s+\d+)", re.I)


def score(answer, keys):
    a = answer.lower()
    hits = [any(k in a for k in alts) for alts in keys]
    return sum(hits) / len(keys)


def citations_outside_kg(answer, kg):
    """Case citations in the answer that are not in our graph (could be real cases or made up)."""
    ours = {str(c).lower() for c in kg.g.objects(None, PG.citation)}
    found = {re.sub(r"\s+", " ", m).strip() for m in CITATION.findall(answer)}
    return sorted(c for c in found if c.lower() not in ours)


def main():
    dry = "--dry-run" in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    kg = KG()
    rows, md, saved = [], ["# LLM only vs LLM + knowledge graph: all answers", ""], {}

    for cq, question, keys, gold in QUESTIONS:
        r = kg.retrieve(question)
        if dry:
            print(f"{cq}: {len(r['facts'])} facts, cases {r['cases'][:4]}")
            continue
        print(f"{cq}: asking LLM only ...", flush=True)
        a = ask(kg, question, llm_only=True)["answer"]
        print(f"{cq}: asking LLM + KG ...", flush=True)
        b = ask(kg, question)
        saved[cq] = b

        sa, sb = score(a, keys), score(b["answer"], keys)
        outside_a, outside_b = citations_outside_kg(a, kg), citations_outside_kg(b["answer"], kg)
        rows.append({
            "question": f"{cq}: {question}",
            "right answer": gold,
            "LLM only answer": a,
            "LLM only key points": f"{sa:.0%}",
            "LLM only correct?": "yes" if sa >= 0.8 else "no",
            "LLM only citations not in our KG": "; ".join(outside_a),
            "LLM only evidence?": "no",
            "KG-grounded answer": b["answer"],
            "KG-grounded key points": f"{sb:.0%}",
            "KG-grounded correct?": "yes" if sb >= 0.8 else "no",
            "KG-grounded citations not in our KG": "; ".join(outside_b),
            "KG-grounded evidence?": f"yes, {len(b['used'])} facts cited" if b["used"] else "no facts cited",
        })
        md += [f"## {cq}: {question}", "", f"**Right answer (from our SPARQL results):** {gold}", "",
               "**LLM only:**", "", a, "", "**LLM + KG:**", "", b["answer"], "",
               f"Facts retrieved: {len(b['facts'])}. Facts cited:", ""]
        md += [f"- [{f['id']}] {f['subject']} | {f['predicate']} | {f['object']} ({f['kind']}{': ' + f['why'] if f['why'] else ''})"
               for f in b["used"]] or ["- none"]
        md.append("")

    if dry:
        return
    with open(OUT / "evaluation.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (OUT / "answers.md").write_text("\n".join(md), encoding="utf-8")

    # explanations: explicit vs inferred vs generated, for 3 answers
    ex = ["# How three answers were obtained", ""]
    for cq in EXPLAIN:
        b = saved[cq]
        ex += [f"## {cq}: {b['question']}", "", "**Generated text (written by the LLM):**", "", b["answer"], ""]
        for kind, title in (("explicit", "Explicit knowledge (stored in the graph)"),
                            ("inferred", "Inferred knowledge (made by reasoning)"),
                            ("M4", "Embedding results (M4)")):
            used = [f for f in b["used"] if f["kind"] == kind]
            if used:
                ex += [f"**{title}:**", ""]
                ex += [f"- [{f['id']}] {f['subject']} | {f['predicate']} | {f['object']}"
                       + (f"  (rule: {f['why']})" if kind == "inferred" else "") for f in used]
                ex.append("")
    (OUT / "explanations.md").write_text("\n".join(ex), encoding="utf-8")
    (OUT / "raw_runs.json").write_text(json.dumps({k: {x: v[x] for x in ("question", "answer", "cases")}
                                                   | {"used": [{y: f[y] for y in ("id", "subject", "predicate", "object", "kind", "why")} for f in v["used"]]}
                                                   for k, v in saved.items()}, indent=2), encoding="utf-8")

    a_ok = sum(r["LLM only correct?"] == "yes" for r in rows)
    b_ok = sum(r["KG-grounded correct?"] == "yes" for r in rows)
    print(f"\nLLM only correct: {a_ok}/10   LLM + KG correct: {b_ok}/10")
    print("Saved to", OUT)


if __name__ == "__main__":
    main()
