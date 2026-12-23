
from modules.gemini_client import generate_response


def summarize_paper(text):
    prompt = f"""
    Analyze the following academic research paper.

    Create a structured summary with these sections:

    1. Research Paper Overview
    2. Main Objective
    3. Methodology
    4. Key Findings
    5. Conclusion

    Use simple and informative language.
    Do not invent information.

    Research Paper:
    {text[:15000]}
    """

    return generate_response(prompt)
