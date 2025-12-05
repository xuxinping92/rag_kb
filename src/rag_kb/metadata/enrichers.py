from __future__ import annotations

from ..types import Document


def infer_title_from_content(document: Document) -> str | None:
    """Infer a title from the document content (very simple heuristic)."""
    for line in document.raw_content.splitlines():
        stripped = line.strip()
        if stripped:
            return stripped[:80]
    return None


def enrich_document_metadata(document: Document) -> Document:
    """Populate or fix document metadata fields as needed."""
    if not document.metadata.title:
        title = infer_title_from_content(document)
        if title:
            document.metadata.title = title
    return document
