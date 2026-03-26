def generate_hypothetical_doc(llm, query):
    prompt = f"Write a detailed answer for: {query}"
    return llm(prompt)