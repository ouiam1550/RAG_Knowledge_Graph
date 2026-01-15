"""
PDF text extraction (Marker fallback disabled for stability)
"""

from pathlib import Path
import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path, output_dir):
    """
    Extract text from a text-based PDF using PyMuPDF.
    OCR fallback for Windows compatibility.
    """
    doc = fitz.open(pdf_path)
    text = ""

    for page in doc:
        text += page.get_text()

    output_path = Path(output_dir) / (Path(pdf_path).stem + ".txt")
    output_path.write_text(text, encoding="utf-8")

    return text
