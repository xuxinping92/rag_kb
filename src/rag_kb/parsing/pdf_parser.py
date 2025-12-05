from __future__ import annotations

from pathlib import Path

from ..io.readers import read_pdf_file
from ..preprocess.cleaners import basic_document_clean
from ..preprocess.normalizers import normalize_document
from ..preprocess.structure import detect_sections_from_text
from ..types import Document, StructuredDocument


def parse_pdf_to_structured(path: Path) -> StructuredDocument:
    """Parse a PDF file into a StructuredDocument (stub)."""
    doc: Document = read_pdf_file(path)
    doc = basic_document_clean(doc)
    doc = normalize_document(doc)
    sdoc = detect_sections_from_text(doc)
    return sdoc
