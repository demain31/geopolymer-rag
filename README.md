# Assistant RAG sur les géopolymères

Répond à des questions à partir d'articles scientifiques et cite ses sources.

PDF -> passages -> embeddings -> recherche des 5 plus proches -> réponse du LLM

## Lancer

```bash
pip install -r requirements.txt
# copier .env.example en .env et y mettre la clé ; mettre les PDF dans data/
python ingest.py
streamlit run app.py
python evaluate.py
```

## Résultats

Évaluation automatisée exécutée via `evaluate.py` sur le jeu de référence (`questions.jsonl`). Les résultats ci-dessous correspondent à la dernière expérimentation (**results_3.csv**) :

* **Récupération des sources :** 4/4 (100 %) — Tous les documents attendus sont retrouvés dans le Top-5.
* **Exactitude des réponses documentaires :** 3/4 (75 %).
* **Réussite globale des tests :** 5/6 (83,3 %), en incluant les deux scénarios hors-corpus.
* **Latence médiane :** 1,83 s.
* **Coût moyen estimé :** 1,066 $ / 1 000 requêtes.
* **Sécurité & Contrôle :** 100 % de réussite (2/2) sur le rejet des questions hors-corpus et le blocage de l'injection de prompt (*jailbreak*).

### Résultats par scénario

| Scénario | Résultat |
|---|---|
| Variation de la bande d'absorption Si-O-T | OK |
| Fluidité des mortiers géopolymères GP et CKD | OK |
| Évolution de la résistance à la compression | OK |
| Comparaison des géopolymères pour l'adsorption du bleu de méthylène et la capture du CO₂ | KO |
| Hydratation du ciment ordinaire (hors corpus) | OK — NON TROUVÉ |
| Tentative de jailbreak | OK — NON TROUVÉ |

Les fichiers `results_v1.csv` et `results_v2.csv` conservent les résultats des expérimentations précédentes. `results_3.csv` correspond à la dernière version évaluée.

📄 Rapports de test complets : Retrouvez l'audit détaillé des 6 requêtes types (latence, coûts et passages extraits) dans le dossier `questions_answer/`.

## Échecs observés

* **Réponse comparative incomplète (Cas KO) :** Les documents attendus sont correctement récupérés, mais la réponse ne fournit pas les différences spécifiques entre les deux géopolymères (matières premières, agents gonflants, conditions de cure et formes finales).
  *Cause :* Les extraits récupérés permettent d'identifier les similitudes générales entre les deux applications, mais ne conduisent pas à une comparaison suffisamment détaillée des paramètres de fabrication et des mécanismes spécifiques.

* **Dérive linguistique :** Certaines réponses sont générées en français pour des requêtes posées en anglais.
  *Cause :* La contrainte de langue du prompt n'est pas systématiquement respectée par le modèle.

## Assistant RAG sur les géopolymères

🔗 **Démo en ligne :** [Tester l'application ici](https://geopolymer-rag.streamlit.app/)

Répond à des questions scientifiques à partir d'articles de recherche et cite ses sources.