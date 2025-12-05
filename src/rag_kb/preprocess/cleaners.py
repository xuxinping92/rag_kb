from __future__ import annotations

from ..types import Document


def remove_headers_and_footers(text: str) -> str:
    """Remove obvious headers/footers from text (stub)."""
    return text


def basic_document_clean(document: Document) -> Document:
    """Apply basic cleaning to a document's raw content."""
    cleaned = remove_headers_and_footers(document.raw_content)
    document.raw_content = cleaned
    return document
