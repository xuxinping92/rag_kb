from __future__ import annotations

from pathlib import Path
from typing import List

from ..types import Document, DocumentMetadata


def read_text_file(path: Path) -> Document:
    """Read a plain text or markdown file and build a Document object."""
    raw = path.read_text(encoding="utf-8", errors="ignore")
    meta = DocumentMetadata(title=path.stem, source="text")
    return Document(id=str(path), path=path, raw_content=raw, metadata=meta)


def read_pdf_file(path: Path) -> Document:
    """Read a PDF file and build a Document (stub)."""
    # raw_text = pdf_extract_text(path)
    # meta = DocumentMetadata(title=extract_title_from_pdf(path), source="pdf")
    # return Document(
    #     id=str(path),
    #     path=path,
    #     raw_content=raw_text,
    #     metadata=meta,
    # )
    raise NotImplementedError("Implement PDF text extraction in read_pdf_file")


def load_documents_from_dir(root: Path) -> List[Document]:
    """Scan a directory and load all supported documents into memory."""
    docs: List[Document] = []
    for p in root.rglob("*"):
        if p.is_dir():
            continue
        suffix = p.suffix.lower()
        if suffix in {".txt", ".md"}:
            docs.append(read_text_file(p))
        elif suffix in {".pdf"}:
            docs.append(read_pdf_file(p))
    return docs
