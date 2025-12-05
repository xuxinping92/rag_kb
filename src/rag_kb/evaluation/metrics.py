from __future__ import annotations

from typing import List


def recall_at_k(
    retrieved_ids: List[str],
    relevant_ids: List[str],
    k: int,
) -> float:
    """Compute recall@k for a single query."""
    top_k = set(retrieved_ids[:k])
    rel = set(relevant_ids)
    if not rel:
        return 0.0
    return len(top_k & rel) / len(rel)
