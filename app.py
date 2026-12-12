import streamlit as st

from rag import ask, load_index

st.title("Assistant géopolymères")
chunks, vectors = load_index()
question = st.text_input("Votre question")

if question:
    result = ask(question, chunks, vectors)
    st.write(result["answer"])
    st.caption(f"{result['latency']:.1f} s · {result['cost']:.6f} $")
    for n, s in enumerate(result["sources"], 1):
        with st.expander(f"[{n}] {s['source']}, page {s['page']}"):
            st.write(s["text"])
