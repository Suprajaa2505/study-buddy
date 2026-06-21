def find_relevant_chunk(question, chunks, top_n=2):
    if not chunks:
        return ""

    question_words = set(question.lower().split())

    scored_chunks = []

    for chunk in chunks:
        chunk_words = set(chunk["content"].lower().split())
        matching_words = question_words.intersection(chunk_words)
        score = len(matching_words)
        scored_chunks.append((score, chunk))

    scored_chunks.sort(key=lambda x: x[0], reverse=True)

    top_chunks = scored_chunks[:top_n]
    best_score = top_chunks[0][0] if top_chunks else 0

    combined_content = "\n\n".join([chunk["content"] for score, chunk in top_chunks])

    return combined_content, best_score