
from modules.text_chunker import split_text
from modules.embeddings import create_embeddings
from modules.vector_store import create_vector_store, search_vectors
from modules.gemini_client import generate_response


def build_rag_index(paper_text):

    if not paper_text or not paper_text.strip():
        raise ValueError("No paper text provided.")

    # Step 1: Split PDF text into chunks
    chunks = split_text(paper_text)

    if not chunks:
        raise ValueError("No text chunks generated.")

    # Step 2: Generate embeddings
    embeddings = create_embeddings(chunks)

    # Step 3: Create FAISS vector index
    index = create_vector_store(embeddings)

    return index, chunks


def rag_answer(question, index, chunks):

    if not question.strip():
        return "Please enter a question."

    # Step 1: Convert question into embedding
    query_embedding = create_embeddings([question])[0]

    # Step 2: Retrieve relevant chunks
    relevant_chunks = search_vectors(
        index,
        query_embedding,
        chunks,
        top_k=3
    )

    if not relevant_chunks:
        return "No relevant information found in the paper."

    # Step 3: Prepare context
    context = "\n\n".join(relevant_chunks)

    # Step 4: Send context to Gemini
    prompt = f"""
    You are an academic research paper assistant.

    Answer the user's question using ONLY the
    provided research paper context.

    If the answer is not available in the context,
    clearly say that it is not available.

    RESEARCH PAPER CONTEXT:
    {context}

    USER QUESTION:
    {question}

    Give a clear and simple answer.
    """

    return generate_response(prompt)
