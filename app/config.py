# import os
# from dotenv import load_dotenv

# load_dotenv()

# GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# CHROMA_PATH = "chroma_store"
# EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

import os
from dotenv import load_dotenv

load_dotenv()

# 🔐 API KEY
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# 📦 Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# 📁 Chroma DB path
CHROMA_PATH = "chroma_store"