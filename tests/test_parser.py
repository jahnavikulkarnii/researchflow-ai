import pymupdf
import pytest

from core.pdf_parser import extract_text_from_pdf


def make_pdf(*pages: str) -> bytes:
    """Build a small PDF in memory, one page per string."""
    document = pymupdf.open()
    for text in pages:
        page = document.new_page()
        if text:
            page.insert_text((72, 72), text)
    data = document.tobytes()
    document.close()
    return data


def test_extracts_text_from_every_page():
    text = extract_text_from_pdf(make_pdf("Photocatalysis results", "Membrane flux data"))
    assert "Photocatalysis results" in text
    assert "Membrane flux data" in text


def test_blank_pdf_gives_empty_text():
    assert extract_text_from_pdf(make_pdf("")).strip() == ""


def test_invalid_pdf_raises_a_clear_error():
    with pytest.raises(ValueError, match="could not be read as a PDF"):
        extract_text_from_pdf(b"not a real pdf")
