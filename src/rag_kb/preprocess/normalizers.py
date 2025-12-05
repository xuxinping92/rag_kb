from __future__ import annotations

from ..types import Document


def normalize_whitespace(text: str) -> str:
    """Normalize whitespace characters in a text string (stub)."""
    return text


def normalize_document(document: Document) -> Document:
    """Normalize whitespace and other formatting for a whole document."""
    document.raw_content = normalize_whitespace(document.raw_content)
    return document
