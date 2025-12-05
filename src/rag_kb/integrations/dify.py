from __future__ import annotations

from typing import List

from ..types import Chunk


class DifyClient:
    """Minimal stub for Dify knowledge base integration."""

    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key

    def upload_chunks(self, kb_id: str, chunks: List[Chunk]) -> None:
        """Upload chunks to a Dify knowledge base (stub)."""
        # payload = [serialize_chunk(c) for c in chunks]
        # requests.post(
        #     f"{self.base_url}/v1/kb/{kb_id}/documents",
        #     json=payload,
        #     headers={"Authorization": f"Bearer {self.api_key}"}
        # )
        raise NotImplementedError("Implement Dify knowledge base upload")
