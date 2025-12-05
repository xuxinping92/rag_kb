from __future__ import annotations

from typing import List

from ..vectorstore.retrievers import BaseRetriever
from .datasets import EvalExample
from .metrics import recall_at_k


def evaluate_retriever(
    retriever: BaseRetriever,
    dataset: List[EvalExample],
    k: int = 5,
) -> float:
    """Compute average recall@k over an evaluation dataset (stub)."""
    scores = []
    for ex in dataset:
        chunks = retriever.retrieve(ex.query, top_k=k)
        retrieved_ids = [c.id for c in chunks]
        scores.append(recall_at_k(retrieved_ids, ex.relevant_chunk_ids, k))
    return sum(scores) / len(scores) if scores else 0.0
