"""
visualize.py

Draws two pictures of our knowledge graph with networkx and matplotlib:

  Visualization/ontology_class_hierarchy.png  the class tree (rdfs:subClassOf)
  Visualization/kg_overview.png               all cases, people, plots and places

Run from the project folder (after reason.py):
    python Code/visualize.py
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import OWL, RDF, RDFS

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "Visualization"
PG = Namespace("http://propertygraph.pk/ontology#")
RES = Namespace("http://propertygraph.pk/resource/")

# one colour per kind of thing
COLOURS = {
    "SupremeCourtCase": "#2b6cb0",
    "LegalCase": "#90cdf4",
    "Judge": "#805ad5",
    "Person": "#d69e2e",
    "Property": "#38a169",
    "Transaction": "#e53e3e",
    "Place": "#718096",
    "Section": "#dd6b20",
    "Statute": "#9c4221",
    "LegalPrinciple": "#319795",
    "Other": "#a0aec0",
}
ORDER = ["SupremeCourtCase", "Judge", "Transaction", "Property", "Place",
         "Section", "Statute", "LegalPrinciple", "LegalCase", "Person"]


def kind_of(g, node):
    types = {str(t).split("#")[-1] for t in g.objects(node, RDF.type)}
    for k in ORDER:
        if k in types:
            return k
    return "Other"


def label_of(g, node, limit=28):
    text = g.value(node, RDFS.label)
    text = str(text) if text else str(node).split("/")[-1]
    return text if len(text) <= limit else text[: limit - 3] + "..."


def legend(ax, kinds):
    handles = [plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=COLOURS[k],
                          markersize=10, label=k) for k in kinds]
    ax.legend(handles=handles, loc="lower left", fontsize=9, frameon=False)


def draw_class_tree():
    g = Graph().parse(HERE / "Ontology" / "propertygraph_ontology.ttl")
    tree = nx.DiGraph()
    for child, parent in g.subject_objects(RDFS.subClassOf):
        if isinstance(child, URIRef) and isinstance(parent, URIRef):
            tree.add_edge(str(parent).split("#")[-1], str(child).split("#")[-1])
    for c in g.subjects(RDF.type, OWL.Class):
        if isinstance(c, URIRef):
            tree.add_node(str(c).split("#")[-1])

    # simple layered layout: roots on the left, children to the right
    roots = [n for n in tree.nodes if tree.in_degree(n) == 0]
    pos, y = {}, 0
    for root in sorted(roots):
        pos[root] = (0, -y)
        children = sorted(tree.successors(root))
        if not children:
            y += 1
        for child in children:
            pos[child] = (1, -y)
            y += 1
        if children:
            y += 0.4

    fig, ax = plt.subplots(figsize=(11, 13))
    nx.draw_networkx_edges(tree, pos, ax=ax, arrows=True, arrowstyle="-|>", edge_color="#888")
    for n, (x, yy) in pos.items():
        ax.text(x, yy, n, ha="center", va="center", fontsize=10,
                bbox=dict(boxstyle="round,pad=0.35", fc="#ebf4ff" if x == 0 else "#f0fff4", ec="#555"))
    ax.set_title("PropertyGraph-PK class hierarchy (arrow goes from parent class to subclass)", fontsize=12)
    ax.set_xlim(-0.6, 1.6)
    ax.set_ylim(-y - 0.5, 1)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT / "ontology_class_hierarchy.png", dpi=150)
    plt.close(fig)


def instance_graph(g):
    """Only links between our own resources (no text values, no schema)."""
    G = nx.Graph()
    for s, p, o in g:
        if isinstance(o, Literal) or p == RDF.type:
            continue
        if str(s).startswith(str(RES)) and str(o).startswith(str(RES)):
            if p in (PG.satOn, PG.hasParty, PG.caseLocatedIn):
                continue  # inferred duplicates of stored links, they only add clutter
            G.add_edge(s, o, label=str(p).split("#")[-1])
    return G


def draw_overview(g):
    G = instance_graph(g)
    kinds = {n: kind_of(g, n) for n in G.nodes}
    pos = nx.spring_layout(G, k=0.35, iterations=200, seed=7)

    fig, ax = plt.subplots(figsize=(18, 14))
    nx.draw_networkx_edges(G, pos, ax=ax, alpha=0.25, width=0.6)
    for k in COLOURS:
        nodes = [n for n in G.nodes if kinds[n] == k]
        size = 260 if k == "SupremeCourtCase" else 60
        nx.draw_networkx_nodes(G, pos, nodelist=nodes, node_color=COLOURS[k], node_size=size, ax=ax)
    case_labels = {n: g.value(n, PG.citation) for n in G.nodes if kinds[n] == "SupremeCourtCase"}
    nx.draw_networkx_labels(G, pos, labels=case_labels, font_size=9, font_weight="bold", ax=ax)
    ax.set_title("PropertyGraph-PK knowledge graph: 12 Supreme Court cases and everything linked to them",
                 fontsize=14)
    legend(ax, [k for k in ORDER if k in set(kinds.values())])
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT / "kg_overview.png", dpi=130)
    plt.close(fig)
    return G.number_of_nodes(), G.number_of_edges()


def main():
    OUT.mkdir(exist_ok=True)
    g = Graph()
    g.parse(HERE / "Ontology" / "propertygraph_ontology.ttl")
    g.parse(HERE / "RDF_Knowledge_Graph" / "propertygraph_data.ttl")
    g.parse(HERE / "RDF_Knowledge_Graph" / "inferred_triples.ttl")
    draw_class_tree()
    nodes, edges = draw_overview(g)
    print("Overview drawn with", nodes, "nodes and", edges, "links")
    print("Pictures saved in", OUT)


if __name__ == "__main__":
    main()
