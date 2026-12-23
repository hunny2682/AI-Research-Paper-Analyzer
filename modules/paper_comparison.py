
from modules.gemini_client import generate_response


def compare_papers(paper1, paper2):
    prompt = f"""
    You are an academic research analyst.

    Compare the following two research papers.

    Explain these points:

    1. Research objectives
    2. Methodologies used
    3. Main findings
    4. Similarities
    5. Differences
    6. Strengths and limitations
    7. Which research areas need further investigation?

    Use clear headings and simple language.
    Do not invent information. If something is missing,
    mention that it is not provided in the paper.

    PAPER 1:
    {paper1[:7000]}

    PAPER 2:
    {paper2[:7000]}
    """

    return generate_response(prompt)
