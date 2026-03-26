import streamlit as st
import os

from utils.file_loader import load_file
from db.chroma_db import get_vectorstore
from rag.pipeline import rag_pipeline

  # 🔥 PAGE CONFIG
st.set_page_config(page_title="RAG Chatbot", layout="wide")


# 🔥 SESSION INIT
if "messages" not in st.session_state:
    st.session_state.messages = []

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "pdf_uploaded" not in st.session_state:
    st.session_state.pdf_uploaded = False


# 🔥 BATCH INSERT FUNCTION
def add_in_batches(vectorstore, documents, batch_size=1000):
    print(f"\n📦 Adding {len(documents)} documents in batches...")

    for i in range(0, len(documents), batch_size):
        batch = documents[i:i + batch_size]
        print(f"➡️ Adding batch {i//batch_size + 1} ({len(batch)} docs)")
        vectorstore.add_documents(batch)

    print("✅ All documents added successfully")


# 🔥 UI TITLE
st.title("🤖 ChatGPT-style RAG Bot")


# 🔥 FILE UPLOAD
uploaded_file = st.file_uploader("📄 Upload PDF", type=["pdf"])

if uploaded_file is not None:

    file_path = f"temp_{uploaded_file.name}"

    # Save file locally
    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("✅ File uploaded")

    # 🔥 LOAD FILE
    documents = load_file(file_path)

    if documents:
        # 🔥 INIT VECTOR DB
        st.session_state.vectorstore = get_vectorstore()

        # 🔥 ADD DOCUMENTS SAFELY
        add_in_batches(st.session_state.vectorstore, documents)

        st.session_state.pdf_uploaded = True
        st.success("✅ PDF processed. Now asking from uploaded file only.")

    else:
        st.error("❌ Failed to load PDF")


# 🔥 CHAT DISPLAY
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# 🔥 USER INPUT
if prompt := st.chat_input("Ask something..."):

    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # 🔥 BOT RESPONSE
    with st.chat_message("assistant"):
        with st.spinner("🤖 Thinking..."):

            # 🔥 USE PDF VECTOR DB
            if st.session_state.vectorstore:
                answer = rag_pipeline(prompt, st.session_state.vectorstore)
            else:
                answer = "Please upload a PDF first."

            st.markdown(answer)

    # Save bot response
    st.session_state.messages.append({"role": "assistant", "content": answer})