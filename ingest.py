"""Lit les PDF du dossier data/ et construit l'index dans index/."""
import json
from pathlib import Path

import numpy as np
from pypdf import PdfReader

from rag import chunk_text, embed

chunks = []
for pdf in sorted(Path("data").glob("*.pdf")):
    for page, content in enumerate(PdfReader(pdf).pages, 1):
        for text in chunk_text(content.extract_text() or ""):
            chunks.append({"source": pdf.name, "page": page, "text": text})

if not chunks:
    raise SystemExit("Aucun texte trouvé : ajoutez des PDF (non scannés) dans data/")

print(f"{len(chunks)} passages à vectoriser...")
vectors = embed([c["text"] for c in chunks], "RETRIEVAL_DOCUMENT")
Path("index").mkdir(exist_ok=True)
np.save("index/vectors.npy", vectors)
with open("index/chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False)
print("Index créé.")
