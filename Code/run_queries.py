"""
run_queries.py

Runs every query in SPARQL_Queries/ two times:
  1. on the explicit graph only (ontology + data, no reasoning)
  2. on the full graph (after reasoning and the Res Judicata rule)

If a query returns fewer rows (or different values) without reasoning,
it depends on inference.

Results go to Results/ as one CSV per query.

Run from the project folder (after reason.py):
    python Code/run_queries.py
"""

import csv
from pathlib import Path

from rdflib import Graph

HERE = Path(__file__).resolve().parent.parent
QUERIES = HERE / "SPARQL_Queries"
RESULTS = HERE / "Results"
KG_DIR = HERE / "RDF_Knowledge_Graph"


def run(graph, query_text):
    result = graph.query(query_text)
    headers = [str(v) for v in result.vars]
    rows = []
    for row in result:
        rows.append(["" if value is None else str(value) for value in row])
    return headers, rows


def main():
    explicit = Graph()
    explicit.parse(HERE / "Ontology" / "propertygraph_ontology.ttl")
    explicit.parse(KG_DIR / "propertygraph_data.ttl")

    # full graph = stored triples + what reason.py found
    full = Graph()
    full.parse(HERE / "Ontology" / "propertygraph_ontology.ttl")
    full.parse(KG_DIR / "propertygraph_data.ttl")
    full.parse(KG_DIR / "inferred_triples.ttl")

    RESULTS.mkdir(exist_ok=True)
    summary = []

    for qfile in sorted(QUERIES.glob("Q*.rq")):
        text = qfile.read_text(encoding="utf-8")
        headers, rows = run(full, text)
        _, rows_plain = run(explicit, text)

        with open(RESULTS / (qfile.stem + ".csv"), "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)

        if len(rows_plain) != len(rows):
            needs = "yes"
        elif sorted(rows_plain) != sorted(rows):
            needs = "yes (values differ)"
        else:
            needs = "no"
        summary.append((qfile.stem, len(rows_plain), len(rows), needs))

        print(qfile.stem, "->", len(rows), "rows (", len(rows_plain), "without reasoning )")

    print()
    print("query | rows without reasoning | rows with reasoning | needs inference?")
    for row in summary:
        print(" | ".join(str(x) for x in row))
    print("CSV files saved in", RESULTS)


if __name__ == "__main__":
    main()
