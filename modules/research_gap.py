
from modules.gemini_client import generate_response


def find_research_gaps(text):
    prompt = f"""
    Analyze this academic research paper and identify
    its research gaps.

    Include:
    1. Limitations of the existing research
    2. Unanswered research questions
    3. Areas that need further investigation
    4. Possible future research directions

    Give clear explanations in simple language.
    Do not invent information. If a gap is not
    supported by the paper, label it as a suggestion.

    Research Paper:
    {text[:15000]}
    """

    return generate_response(prompt)
