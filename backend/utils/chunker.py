def chunk_text(text, chunk_size=500):
    if not text or not text.strip():
        return []

    words = text.split()

    if len(words) == 0:
        return []

    chunks = []
    current_chunk = []
    current_count = 0

    for word in words:
        current_chunk.append(word)
        current_count += 1

        if current_count >= chunk_size:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
            current_count = 0

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks