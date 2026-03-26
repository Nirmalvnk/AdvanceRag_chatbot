import streamlit as st
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


@st.cache_resource
def get_vectorstore():
    print("\n📦 Initializing Embeddings Model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("✅ Embeddings Loaded")

    print("\n📁 Loading / Creating Chroma Vector DB...")

    vectordb = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    print("✅ Vector DB Ready")

    return vectordb