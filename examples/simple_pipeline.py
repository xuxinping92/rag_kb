"""Minimal example showing how to instantiate and run the ingest pipeline.

This will not run end-to-end until you implement the missing pieces (e.g.
embeddings, vector store backends, PDF readers, etc.), but serves as a template.
"""

from pathlib import Path

from rag_kb.config import RAGConfig
from rag_kb.pipeline.ingest_pipeline import IngestPipeline


def main() -> None:
    cfg = RAGConfig()
    pipeline = IngestPipeline(cfg)
    pipeline.run(
        source_dir=Path("./data"),
        manifest_path=Path("./manifests/ingest_run1.json"),
    )


if __name__ == "__main__":
    main()
