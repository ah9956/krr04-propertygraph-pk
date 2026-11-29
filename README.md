# AI-3001 Phase 2: PropertyGraph-PK (Team krr-04)

A knowledge graph of Pakistani Supreme Court property-law judgments, extended in Phase 2 with
KG embeddings (Milestone 4) and a knowledge-grounded LLM question-answering app (Milestone 5).

**Team:** Abdul Hadi (24i-2599), Abdul Hannan (24i-2056), Muhammad Harris (24i-0020)

---

## 1. Prerequisites

| Requirement | Notes |
|---|---|
| Python 3.10 or newer | Developed on Python 3.12. Check with `python --version` |
| pip | Comes with Python |
| Git | To clone the repository |
| Gemini API key | Free tier is enough: <https://aistudio.google.com/apikey> |
| Internet access | Only for the LLM calls (`llm.py`, `evaluate.py`, `app.py`) |
| Protege (optional) | To open `Ontology/propertygraph_ontology.ttl` |

Everything up to and including the TransE experiment runs without an API key. Only the
LLM client, the evaluation script and the web app need one.

---

## 2. Setup

### 2.1 Clone the repository
```bash
git clone https://github.com/<OWNER>/krr04-propertygraph-pk.git
cd krr04-propertygraph-pk
```

### 2.2 Create and activate a virtual environment
Do this once per computer. Use the command for your system.

**Windows (PowerShell or Command Prompt)**
```bash
python -m venv .venv
.venv\Scripts\activate
```
If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then retry.

**Windows (Git Bash)**
```bash
python -m venv .venv
source .venv/Scripts/activate
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

The prompt now starts with `(.venv)`. To leave the environment later, run `deactivate`.

### 2.3 Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r Code/requirements.txt
```
Packages: `rdflib`, `owlrl`, `numpy`, `networkx`, `matplotlib`, `streamlit`, `pandas`.

### 2.4 Configure the API key
Copy the sample configuration and put your own key in it.

```bash
# Windows (Command Prompt)
copy .env.example .env
# Windows (PowerShell), macOS, Linux, Git Bash
cp .env.example .env
```

Open `.env` in any editor:
```
LLM_PROVIDER=gemini
LLM_MODEL=gemini-3.5-flash-lite
GEMINI_API_KEY=your_api_key_here
```
- `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) is your key. Both names are accepted.
- `LLM_MODEL` is optional. If it is missing, `Code/llm.py` uses `gemini-3.5-flash-lite`.
- `.env` is git-ignored. Never commit it. Only `.env.example` (no credentials) is in the repository.

### 2.5 Check the connection
```bash
python Code/llm.py
```
It should print `OK`. If it does not, see Troubleshooting below.

---

## 3. Data preparation

No download is needed. The source judgments are stored in the repository:

| File | Contents |
|---|---|
| `Dataset/cases.json` | 17 Supreme Court of Pakistan judgments typed from the judgment pages (12 are used in the graph). Each has a `url` field. |
| `Dataset/statutes.json` | Statutes referenced by the judgments |
| `Dataset/SOURCE.txt` | Provenance: where the judgments came from and when they were collected |

The graph is built from these files by `Code/build_kg.py`.

---

## 4. Running

Run every command from the project root, with the virtual environment active.

### 4.1 Phase 1 pipeline: knowledge graph, reasoning, SPARQL
```bash
python Code/build_kg.py       # builds RDF_Knowledge_Graph/propertygraph_data.ttl from Dataset/
python Code/reason.py         # RDFS/OWL + Res Judicata rule -> RDF_Knowledge_Graph/inferred_triples.ttl
python Code/run_queries.py    # runs SPARQL_Queries/*.rq and prints the results
```

### 4.2 Milestone 4: KG embeddings (TransE) and rules
```bash
python Code/kg_embeddings.py  # trains TransE, link prediction with hidden links, similar cases
python Code/visualize.py      # ontology and KG overview charts -> Visualization/
```
`kg_embeddings.py` hides part of the existing links, tries to recover them, and compares
TransE alone with TransE plus rules. It writes to `Results/m4/`:

| File | Contents |
|---|---|
| `summary.json` | Setup (dimension, epochs, splits) and MRR / Hits@k with standard deviation |
| `link_prediction_results.csv`, `link_prediction_examples.csv` | Held-out links and what the model predicted |
| `similar_cases.csv`, `similar_cases.json` | Most similar cases by embedding distance |
| `suggested_missing_links.csv` | Links the model suggests. These are **predictions**, not facts |
| `transe_full_model.npz` | Embeddings trained on the full graph |

It also saves `m4_link_prediction.png` and `m4_case_embeddings_pca.png` in `Visualization/`.

### 4.3 Milestone 5: knowledge-grounded question answering
```bash
python Code/evaluate.py --dry-run   # checks retrieval only, no LLM calls
python Code/evaluate.py             # LLM only vs LLM + KG on 10 competency questions (20 Gemini calls)
streamlit run Code/app.py           # the web app, opens in the browser (default http://localhost:8501)
```
`evaluate.py` writes to `Results/evaluation/`:

| File | Contents |
|---|---|
| `evaluation.csv` | The comparison table: expected answer, LLM only, KG-grounded, correct A / B, evidence A / B |
| `answers.md` | Every answer in full, with the numbered graph facts the grounded answer cited |
| `explanations.md` | Answers traced back to explicit facts, inferred facts and rules |
| `raw_runs.json` | Raw questions, answers and retrieved cases |
| `manual_review.csv` | Our manual check of the answers |

Free-tier limits apply (about 15 requests a minute), so the scripts wait a few seconds
between calls. A full evaluation takes a few minutes.

---

## 5. How the question answering works

```
User question -> KG retrieval -> numbered facts [F1], [F2], ... -> Gemini -> grounded answer + evidence
```
1. `Code/kg_rag.py` finds the cases, people, plots and statutes named in the question and pulls their facts from the graph.
2. The facts are numbered and given to the LLM, which must cite them.
3. If the graph has no relevant facts, the answer says the evidence is insufficient instead of inventing one.
4. The app shows the answer next to the exact facts used.

### Provenance labels
| Label | Meaning |
|---|---|
| **Explicit** | A fact stored directly in the graph |
| **Inferred** | A fact derived by schema reasoning (RDFS/OWL) or by a rule such as Res Judicata |
| **Generated** | The LLM's natural-language answer |
| **Prediction** | An embedding output (TransE). Never presented as a confirmed fact |

---

## 6. Repository layout

| Folder / file | Contents |
|---|---|
| `Code/` | All scripts: `build_kg.py`, `reason.py`, `run_queries.py`, `kg_embeddings.py`, `visualize.py`, `llm.py`, `kg_rag.py`, `evaluate.py`, `app.py`, `requirements.txt` |
| `Dataset/` | Source judgments, statutes and provenance |
| `Ontology/` | OWL ontology in Turtle (open in Protege) |
| `RDF_Knowledge_Graph/` | Explicit triples (`propertygraph_data.ttl`) and inferred triples (`inferred_triples.ttl`) |
| `SPARQL_Queries/` | Q01 to Q14 competency queries and the Res Judicata rule |
| `Results/m4/` | Link prediction metrics, similar cases, suggested (predicted) links |
| `Results/evaluation/` | LLM-only vs KG-grounded table, raw runs, explanations |
| `Visualization/` | Charts and app screenshots |
| `Report/` | Phase 2 report (PDF and DOCX) |
| `.env.example` | Sample configuration without credentials |
| `CONTRIBUTIONS.md` | Who did what |

---

## 7. Troubleshooting

| Problem | Fix |
|---|---|
| `python` or `pip` not found | Use `python3` / `pip3`, or reinstall Python and tick "Add to PATH" |
| `No API key found` | Check that `.env` is in the project root and has `GEMINI_API_KEY=...` with no quotes or spaces |
| HTTP 429 or quota errors | Free-tier limit reached. Wait a minute and run again |
| `ModuleNotFoundError` | The virtual environment is not active, or `pip install -r Code/requirements.txt` was not run |
| Streamlit does not open | Open <http://localhost:8501> manually |

---
