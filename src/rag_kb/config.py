from __future__ import annotations

from typing import Any

from pydantic import BaseModel


class ChunkingConfig(BaseModel):
    """Configuration for document chunking."""

    strategy: str = "section_then_length"  # or "paragraph", "fixed_length"
    max_tokens: int = 512
    overlap_tokens: int = 64
    use_semantic_merge: bool = False


class EmbeddingConfig(BaseModel):
    """Configuration for embedding backend."""

    provider: str = "openai"  # or "hf", "local", etc.
    model_name: str = "text-embedding-3-small"
    batch_size: int = 32


class VectorStoreConfig(BaseModel):
    """Configuration for the vector store backend."""

    backend: str = "chroma"  # or "qdrant", "faiss"
    persist_dir: str = "./vector_store"
    collection_name: str = "default"


class RAGConfig(BaseModel):
    """Top-level configuration for the RAG pipeline."""

    data_dir: str = "./data"
    kb_name: str = "default_kb"

    chunking: ChunkingConfig = ChunkingConfig()
    embedding: EmbeddingConfig = EmbeddingConfig()
    vectorstore: VectorStoreConfig = VectorStoreConfig()

    @classmethod
    def from_yaml(cls, path: str | None = None) -> "RAGConfig":
        """
        TODO: Load configuration from a YAML file;
        if path is None, load the default configuration or environment variables.
        """
        if path is None:
            return cls()
        # Example:
        # import yaml
        # with open(path, "r", encoding="utf-8") as f:
        #     data: dict[str, Any] = yaml.safe_load(f)
        # return cls.model_validate(data)
        raise NotImplementedError("Implement YAML loading for RAGConfig.from_yaml")
