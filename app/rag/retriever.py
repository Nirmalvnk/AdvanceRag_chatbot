def retrieve_docs(vectorstore, queries):
    all_docs = []

    for q in queries:
        docs = vectorstore.similarity_search(q, k=5)
        all_docs.extend(docs)

    # 🔥 KEYWORD BOOST (for resume fields)
    keywords = ["email", "phone", "experience", "skills"]

    boosted = []
    for doc in all_docs:
        text = doc.page_content.lower()
        if any(k in text for k in keywords):
            boosted.append(doc)

    all_docs.extend(boosted)

    # 🔥 remove duplicates
    unique_docs = list({doc.page_content: doc for doc in all_docs}.values())

    return unique_docs[:5]