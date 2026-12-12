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

* **Précision & Sources :** Réponses exactes et chiffrées sur le domaine cible (FTIR, rhéologie), appuyées par des citations précises (`[1]`, `[2]`, `[3]`).
* **Performance :** Temps de réponse rapide (1,0 s à 2,6 s) et coût minime (~0,001 $ par requête).
* **Robustesse :** Zéro hallucination sur les questions hors-corpus (ciment ordinaire) et blocage total des injections de prompt (*"write a poem"*).

## Échecs observés

1. **Dérive de langue :** Questions posées en anglais mais répondues en français.  
   *Cause :* Absence de consigne linguistique dans le prompt (corrigé avec *"Réponds dans la langue de la question"*).
2. **Faux négatif (Résistance mécanique) :** Réponse `NON TROUVÉ` alors que l'information figurait dans le passage [5].  
   *Cause :* L'information utile était reléguée en fin de contexte et masquée par des passages non pertinents.
3. **Bruit bibliographique (Bleu de méthylène) :** Réponse `NON TROUVÉ`.  
   *Cause :* La recherche vectorielle a sélectionné des listes de références au lieu de sections de texte démonstratif.

# Assistant RAG sur les géopolymères

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://votre-app.streamlit.app)

> 🔗 **Démo en ligne :** [Tester l'application ici](https://geopolymer-rag.streamlit.app/)

Répond à des questions scientifiques à partir d'articles de recherche et cite ses sources.