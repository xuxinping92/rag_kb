from __future__ import annotations

from typing import List


class EvalExample:
    """Single evaluation example: query + relevant chunk ids."""

    def __init__(self, query: str, relevant_chunk_ids: List[str]):
        self.query = query
        self.relevant_chunk_ids = relevant_chunk_ids


def load_eval_dataset_from_json(path: str) -> List[EvalExample]:
    """Load evaluation examples from a JSON file (stub)."""
    raise NotImplementedError("Implement loading of evaluation datasets")
