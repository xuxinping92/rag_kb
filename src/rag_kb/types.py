from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

from pydantic import BaseModel


class DocumentMetadata(BaseModel):
    """Metadata associated with a document."""

    title: Optional[str] = None
    author: Optional[str] = None
    created_at: Optional[str] = None  # ISO formatted timestamp
    source: Optional[str] = None  # e.g. "pdf", "docx", "web"
    tags: List[str] = []
    extra: Dict[str, Any] = {}  # arbitrary additional fields


class ChunkMetadata(BaseModel):
    """Metadata associated with a text chunk."""

    document_id: str
    section_title: Optional[str] = None
    section_index: Optional[int] = None
    page_range: Optional[str] = None  # e.g. "1-2"
    order_in_document: int = 0
    labels: List[str] = []
    extra: Dict[str, Any] = {}


class Document(BaseModel):
    """Raw document loaded from some source."""

    id: str
    path: Path
    raw_content: str
    metadata: DocumentMetadata


class StructuredBlock(BaseModel):
    """A block in a structured document, e.g. a title or paragraph."""

    type: str  # "title" / "paragraph" / "table" / "list" etc.
    text: str
    page_num: Optional[int] = None
    extra: Dict[str, Any] = {}


class StructuredDocument(BaseModel):
    """Document with structural information (sections, paragraphs, etc.)."""

    id: str
    path: Path
    blocks: List[StructuredBlock]
    metadata: DocumentMetadata


class Chunk(BaseModel):
    """Smallest unit of text used for embedding and retrieval."""

    id: str
    text: str
    metadata: ChunkMetadata
