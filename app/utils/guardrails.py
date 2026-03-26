def check_safety(query):
    banned_words = ["hack", "illegal", "attack"]
    return not any(word in query.lower() for word in banned_words)