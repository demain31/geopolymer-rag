import numpy as np

from rag import chunk_text, top_k


def test_chunks_se_chevauchent():
    text = " ".join(str(i) for i in range(500))
    chunks = chunk_text(text, size=250, overlap=50)
    assert chunks[0].split()[-50:] == chunks[1].split()[:50]
    assert chunks[-1].split()[-1] == "499"


def test_texte_vide():
    assert chunk_text("") == []


def test_top_k():
    vectors = np.array([[1.0, 0.0], [0.0, 1.0], [0.7, 0.7]])
    assert top_k(np.array([1.0, 0.0]), vectors, k=2) == [0, 2]
