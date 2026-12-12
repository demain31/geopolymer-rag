# Assistant RAG sur les géopolymères

Répond à des questions à partir d'articles scientifiques et cite ses sources.

PDF -> passages -> embeddings -> recherche des 5 plus proches -> réponse du LLM

## Lancer
    pip install -r requirements.txt
    # copier .env.example en .env et y mettre la clé ; mettre les PDF dans data/
    python ingest.py
    streamlit run app.py
    python evaluate.py

## Résultats
À remplir avec la sortie de evaluate.py.

## Échecs observés
À remplir : question, ce qui s'est passé, cause.
