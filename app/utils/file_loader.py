from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_file(file_path):
    print("\n📄 FILE LOADER STARTED")
    print(f"📂 File Path: {file_path}")

    try:
        # 🔹 Detect file type
        if file_path.endswith(".pdf"):
            print("📘 Detected PDF file")
            loader = PyPDFLoader(file_path)

        elif file_path.endswith(".txt"):
            print("📄 Detected TXT file")
            loader = TextLoader(file_path)

        elif file_path.endswith(".docx"):
            print("📝 Detected DOCX file")
            loader = Docx2txtLoader(file_path)

        else:
            print("❌ Unsupported file")
            return []

        print("⏳ Loading document...")
        docs = loader.load()
        print(f"✅ Loaded {len(docs)} raw documents")

        # 🔥 PROPER CHUNKING
        print("📦 Splitting into chunks...")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=300,       # 🔥 smaller chunks
            chunk_overlap=50
        )

        chunks = splitter.split_documents(docs)

        print(f"✅ Created {len(chunks)} chunks")

        # 🔥 ADD METADATA (VERY IMPORTANT)
        for chunk in chunks:
            chunk.metadata["source"] = file_path

        print("📄 FILE LOADER COMPLETED\n")
        return chunks

    except Exception as e:
        print("❌ ERROR:", str(e))
        return []