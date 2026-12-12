"""Lit les PDF du dossier data/ et construit l'index dans index/."""
import json
from pathlib import Path
import re

import numpy as np
from pypdf import PdfReader

from rag import chunk_text, embed

chunks = []
for pdf in sorted(Path("data").glob("*.pdf")):
    for page, content in enumerate(PdfReader(pdf).pages, 1):
        raw = content.extract_text() or ""
        end = re.search(r"(?im)^\s*references\s*$", raw)
        if end:
            raw = raw[:end.start()]
        for text in chunk_text(raw):
            chunks.append({"source": pdf.name, "page": page, "text": text})
        if end:
            break  # on ignore tout ce qui suit la bibliographie
        
if not chunks:
    raise SystemExit("Aucun texte trouvé : ajoutez des PDF (non scannés) dans data/")

print(f"{len(chunks)} passages à vectoriser...")
vectors = embed([c["text"] for c in chunks], "RETRIEVAL_DOCUMENT")
Path("index").mkdir(exist_ok=True)
np.save("index/vectors.npy", vectors)
with open("index/chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False)
print("Index créé.")
