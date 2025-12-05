from __future__ import annotations

from ..config import RAGConfig


class BasePipeline:
    """Base class for end-to-end pipelines."""

    def __init__(self, config: RAGConfig):
        self.config = config

    def run(self, *args, **kwargs):
        """Run the pipeline (stub)."""
        raise NotImplementedError("Implement run in concrete pipeline classes")
