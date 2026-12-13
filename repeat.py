import time
from rag import REFUS, ask, load_index

chunks, vectors = load_index()
q = ("What are the similarities and differences between a geopolymer intended "
     "for methylene blue adsorption and a geopolymer intended for CO2 capture?")

for i in range(5):
    r = ask(q, chunks, vectors)
    print(i + 1, "REFUS" if REFUS in r["answer"] else "RÉPONSE")
    time.sleep(8)  # limite de débit gratuite