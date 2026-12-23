
import faiss
import numpy as np


def create_vector_store(embeddings):

    if len(embeddings) == 0:
        raise ValueError("No embeddings available.")

    embeddings = np.asarray(
        embeddings,
        dtype="float32"
    )

    dimension = embeddings.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatL2(dimension)

    # Store embeddings
    index.add(embeddings)

    return index


def search_vectors(index, query_embedding, chunks, top_k=3):

    if index.ntotal == 0 or not chunks:
        return []

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    ).reshape(1, -1)

    top_k = min(top_k, index.ntotal)

    distances, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for idx in indices[0]:

        if idx != -1 and idx < len(chunks):
            results.append(chunks[idx])

    return results
