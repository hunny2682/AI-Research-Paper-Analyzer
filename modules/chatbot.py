
from modules.gemini_client import generate_response


def ask_question(question, paper_text):
    prompt = f"""
    You are an academic research paper assistant.

    Answer the user's question using the research paper
    provided below.

    Instructions:
    1. Give accurate and clear answers.
    2. Use simple language.
    3. Answer according to the paper.
    4. If the answer is not available in the paper,
       clearly say so.
    5. Do not invent facts.

    RESEARCH PAPER:
    {paper_text[:15000]}

    USER QUESTION:
    {question}

    Provide your answer:
    """

    return generate_response(prompt)
