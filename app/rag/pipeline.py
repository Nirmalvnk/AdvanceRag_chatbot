from groq import Groq
from config import GROQ_API_KEY
from rag.hyde import generate_hypothetical_doc
from rag.rag_fusion import generate_queries
from rag.retriever import retrieve_docs
from langchain_community.embeddings import HuggingFaceEmbeddings

client = Groq(api_key=GROQ_API_KEY)


# 🔹 LLM CALL
def call_llm(prompt):
    try:
        print("\n🤖 Calling LLM...")

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": prompt}
            ]
        )

        print("✅ LLM Response received")
        return response.choices[0].message.content.strip()

    except Exception as e:
        print("❌ LLM ERROR:", str(e))
        return ""


# 🔥 MAIN PIPELINE
def rag_pipeline(query, vectorstore):

    print("\n==============================")
    print("🚀 RAG PIPELINE STARTED")
    print("📝 Query:", query)

    # 🔹 Step 1: HYDE
    print("\n🔹 Step 1: HYDE")
    hyde_doc = generate_hypothetical_doc(call_llm, query)

    # 🔹 Step 2: Query Generation
    print("\n🔹 Step 2: Query Generation")
    queries = generate_queries(call_llm, query)

    # 🔥 LIMIT queries
    queries = queries[:3]

    if hyde_doc:
        queries.append(hyde_doc)

    # 🔹 Step 3: Retrieval
    print("\n🔹 Step 3: Retrieval")
    docs = retrieve_docs(vectorstore, queries)

    if not docs:
        print("❌ No documents found")
        return "I don't know"

    print(f"✅ Retrieved {len(docs)} docs")

    # 🔥 LIMIT DOCS
    docs = docs[:5]

    # 🔍 DEBUG
    print("\n📄 Retrieved Content Preview:")
    for i, doc in enumerate(docs[:2]):
        print(f"\n--- Doc {i+1} ---")
        print(doc.page_content[:200])

    # 🔹 Step 4: Build Context
    print("\n🔹 Step 4: Building Context")

    MAX_CHARS = 3000
    context = ""

    for doc in docs:
        content = doc.page_content.strip()

        # 🔥 skip useless chunks
        if len(content) < 30:
            continue

        # 🔥 avoid duplicates
        if content in context:
            continue

        if len(context) + len(content) < MAX_CHARS:
            context += content + "\n"
        else:
            break

    # 🔥 SAFETY CHECK
    if not context.strip():
        print("❌ Empty context")
        return "I don't know"

    # 🔹 Step 5: Final Answer
    print("\n🔹 Step 5: Final Answer Generation")

    final_prompt = f"""
Answer ONLY from context.

Rules:
- Keep answer VERY SHORT (2-3 lines)
- No extra explanation
- If not found → say "I don't know"

Context:
{context}

Question: {query}
"""

    answer = call_llm(final_prompt)

    print("✅ FINAL ANSWER READY")
    print("==============================\n")

    return answer