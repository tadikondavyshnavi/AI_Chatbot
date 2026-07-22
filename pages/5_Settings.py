import streamlit as st
from config.settings import settings

st.set_page_config(page_title="Settings", page_icon="⚙️", layout="wide")

st.title("⚙️ System Settings")
st.markdown("View and configure the underlying AI parameters.")

st.warning("Note: In this implementation, these settings are read-only views of the environment configuration.")

st.subheader("LLM Configuration")
col1, col2 = st.columns(2)
with col1:
    st.text_input("Model Name", value=settings.DEFAULT_MODEL, disabled=True)

with col2:
    st.text_input("Embedding Model", value=settings.EMBEDDING_MODEL_NAME, disabled=True)

st.subheader("RAG Configuration")
col3, col4 = st.columns(2)
with col3:
    settings.CHUNK_SIZE = st.number_input("Chunk Size", value=settings.CHUNK_SIZE)
    settings.CHUNK_OVERLAP = st.number_input("Chunk Overlap", value=settings.CHUNK_OVERLAP)
with col4:
    settings.TOP_K_RETRIEVAL = st.number_input("Top K Retrieval", value=settings.TOP_K_RETRIEVAL)

