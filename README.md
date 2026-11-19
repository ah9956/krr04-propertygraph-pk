AI-3001 Phase 2, Team krr-04 (PropertyGraph-PK)
Abdul Hadi (24i-2599), Abdul Hannan (24i-2056), Muhammad Harris (24i-0020)

Setup (once)
  pip install -r Code/requirements.txt
  Put your Gemini API key in the .env file:  GEMINI_API_KEY=...

Phase 1 part (knowledge graph, reasoning, SPARQL)
  python Code/build_kg.py
  python Code/reason.py
  python Code/run_queries.py

Phase 2 part
  python Code/kg_embeddings.py        M4: TransE + rules, link prediction, similar cases
  python Code/llm.py                  checks the API key (should print OK)
  python Code/evaluate.py             LLM only vs LLM + KG on 10 questions
  streamlit run Code/app.py           the web app (opens in the browser)

Folders
  Code                 all scripts
  Dataset              source data (17 judgments collected, 12 used)
  Ontology             ontology (open in Protege)
  RDF_Knowledge_Graph  data and inferred triples
  SPARQL_Queries       Q01 to Q14 and the Res Judicata rule
  Results/m4           link prediction results, similar cases, suggested links
  Results/evaluation   LLM only vs LLM + KG table, all answers, explanations
  Visualization        charts and screenshots
  Report               Phase 2 report
