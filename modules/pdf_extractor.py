
import pymupdf


def extract_text(pdf_path):

    pages = []

    try:
        document = pymupdf.open(pdf_path)

        for page_number, page in enumerate(document, start=1):

            text = page.get_text()

            pages.append({
                "page": page_number,
                "text": text
            })

        document.close()

        return pages

    except Exception as error:
        raise Exception(f"PDF extraction failed: {error}")
