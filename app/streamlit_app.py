import asyncio
import streamlit as st
from app.rag_engine import query_text, insert_text, close_rag

st.set_page_config(page_title="LightRAG Assistant", page_icon="🔎")
st.title("Local LightRAG Assistant")
st.caption("Ollama + LightRAG · local model and embedding configuration")

mode = st.selectbox("Query mode", ["hybrid", "local", "global", "naive"])
question = st.text_area("Ask a question")
if st.button("Ask") and question.strip():
    with st.spinner("Retrieving and generating..."):
        try:
            answer = asyncio.run(query_text(question.strip(), mode))
            st.markdown(answer)
        except Exception as exc:
            st.error(str(exc))
        finally:
            try:
                asyncio.run(close_rag())
            except Exception:
                pass

st.divider()
st.subheader("Add text")
new_text = st.text_area("Paste text to ingest", key="ingest_text")
if st.button("Ingest text") and new_text.strip():
    try:
        asyncio.run(insert_text(new_text.strip()))
        st.success("Text ingested.")
    except Exception as exc:
        st.error(str(exc))
    finally:
        try:
            asyncio.run(close_rag())
        except Exception:
            pass
