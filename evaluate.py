"""Pose les questions de test et mesure la qualité."""
import csv
import json
import statistics
import time

from rag import LLM_MODEL, REFUS, ask, client, load_index, with_retry


def judge(question, expected, answer):
    prompt = (f"Question : {question}\nRéponse attendue : {expected}\nRéponse obtenue : {answer}\n"
              "La réponse obtenue est-elle correcte sur le fond ? Réponds seulement OUI ou NON.")
    r = with_retry(lambda: client().models.generate_content(model=LLM_MODEL, contents=prompt))
    return (r.text or "").strip().upper().startswith("OUI")


chunks, vectors = load_index()
rows = []
with open("questions.jsonl", encoding="utf-8") as f:
    for line in filter(str.strip, f):
        t = json.loads(line)
        r = ask(t["question"], chunks, vectors)
        if t["source"] is None:  # hors corpus : il faut refuser
            found, ok = "", REFUS in r["answer"]
        else:
            wanted = t["source"] if isinstance(t["source"], list) else [t["source"]]
            found = all(any(s["source"] == w for s in r["sources"]) for w in wanted)
            ok = judge(t["question"], t["expected"], r["answer"])
        rows.append({"question": t["question"], "source_retrouvee": found, "correct": ok,
                     "latence_s": round(r["latency"], 2), "cout_usd": r["cost"], "reponse": r["answer"]})
        print("OK " if ok else "KO ", t["question"])
        time.sleep(8)  # respecter le débit de l'offre gratuite

with open("results.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)

found = [r["source_retrouvee"] for r in rows if r["source_retrouvee"] != ""]
print(f"\nSource retrouvée : {sum(found)}/{len(found)}")
print(f"Réponses correctes : {sum(r['correct'] for r in rows)}/{len(rows)}")
print(f"Latence médiane : {statistics.median(r['latence_s'] for r in rows)} s")
print(f"Coût moyen pour 1000 questions : {1000 * statistics.mean(r['cout_usd'] for r in rows):.3f} $")
