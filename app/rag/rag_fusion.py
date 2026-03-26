def generate_queries(llm, query):
    prompt = f"Generate 3 different search queries for: {query}"
    response = llm(prompt)

    queries = [q.strip() for q in response.split("\n") if q.strip()]

    if len(queries) == 0:
        queries = [query]

    return queries