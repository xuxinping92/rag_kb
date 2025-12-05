from __future__ import annotations

from pathlib import Path
from typing import List

from ..chunking.strategies import chunk_document
from ..cleaning.annotators import annotate_chunk_positions
from ..cleaning.text_cleaners import clean_chunks
from ..cleaning.validators import filter_useless_chunks
from ..config import RAGConfig
from ..io.readers import load_documents_from_dir
from ..io.writers import write_manifest
from ..preprocess.cleaners import basic_document_clean
from ..preprocess.normalizers import normalize_document
from ..preprocess.structure import detect_sections_from_text
from ..types import Chunk, Document, StructuredDocument
from ..vectorstore.embeddings import EmbeddingBackend
from ..vectorstore.stores import VectorStore
from .base import BasePipeline


class IngestPipeline(BasePipeline):
    """Pipeline for ingesting raw files and writing them to a vector store."""

    def __init__(self, config: RAGConfig):
        super().__init__(config)
        self.embedding_backend = EmbeddingBackend(config.embedding)
        self.vector_store = VectorStore(config.vectorstore)

    @classmethod
    def from_yaml(cls, path: str | None = None) -> "IngestPipeline":
        cfg = RAGConfig.from_yaml(path)
        return cls(cfg)

    def _preprocess_documents(self, docs: List[Document]) -> List[Document]:
        processed: List[Document] = []
        for d in docs:
            d = basic_document_clean(d)
            d = normalize_document(d)
            processed.append(d)
        return processed

    def _parse_to_structured(self, docs: List[Document]) -> List[StructuredDocument]:
        sdocs: List[StructuredDocument] = []
        for d in docs:
            sdoc = detect_sections_from_text(d)
            sdocs.append(sdoc)
        return sdocs

    def _chunk_documents(self, sdocs: List[StructuredDocument]) -> List[Chunk]:
        all_chunks: List[Chunk] = []
        for sdoc in sdocs:
            chunks = chunk_document(
                sdoc,
                config=self.config,
                embedding_backend=self.embedding_backend,
            )
            chunks = clean_chunks(chunks)
            chunks = filter_useless_chunks(chunks)
            chunks = annotate_chunk_positions(chunks)
            all_chunks.extend(chunks)
        return all_chunks

    def _embed_and_store(self, chunks: List[Chunk]) -> None:
        texts = [c.text for c in chunks]
        embeddings = self.embedding_backend.embed_texts(texts)
        self.vector_store.add_chunks(chunks, embeddings)

    def run(
        self,
        source_dir: str | Path,
        manifest_path: str | Path | None = None,
    ) -> None:
        """Run the full ingest pipeline on a source directory."""
        src = Path(source_dir)
        docs = load_documents_from_dir(src)
        docs = self._preprocess_documents(docs)
        sdocs = self._parse_to_structured(docs)
        chunks = self._chunk_documents(sdocs)
        self._embed_and_store(chunks)

        if manifest_path is not None:
            write_manifest(docs, Path(manifest_path))
