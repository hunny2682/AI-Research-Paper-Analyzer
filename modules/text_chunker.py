
def split_text(text, chunk_size=1000, overlap=150):

    chunks = []

    if not text:
        return chunks

    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
