"""
PDF text extraction utilities for ResearchFlow AI.
"""

import pymupdf


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract all readable text from a PDF.

    Parameters
    ----------
    file_bytes:
        PDF file represented as bytes.

    Returns
    -------
    str
        Extracted text from the PDF.

    Raises
    ------
    ValueError
        If the bytes are not a readable PDF (corrupted or not a PDF).
    """

    try:
        document = pymupdf.open(
            stream=file_bytes,
            filetype="pdf"
        )
    except Exception as error:
        raise ValueError(
            "This file could not be read as a PDF."
        ) from error

    pages = []

    for page in document:

        text = page.get_text()

        if text:
            pages.append(text)

    document.close()

    return "\n\n".join(pages)
