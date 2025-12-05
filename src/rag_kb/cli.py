from __future__ import annotations

import argparse

from .config import RAGConfig
from .pipeline.ingest_pipeline import IngestPipeline


def main() -> None:
    """Entry point for the `rag-kb` command-line interface."""
    parser = argparse.ArgumentParser(prog="rag-kb")
    subparsers = parser.add_subparsers(dest="command")

    ingest_parser = subparsers.add_parser("ingest")
    ingest_parser.add_argument("--config", type=str, required=False)
    ingest_parser.add_argument("--source-dir", type=str, required=True)
    ingest_parser.add_argument("--manifest", type=str, required=False)

    args = parser.parse_args()

    if args.command == "ingest":
        cfg = RAGConfig.from_yaml(args.config)
        pipeline = IngestPipeline(cfg)
        pipeline.run(args.source_dir, manifest_path=args.manifest)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
