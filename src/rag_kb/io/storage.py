from __future__ import annotations

from pathlib import Path


class StorageManager:
    """Manage local storage paths for intermediate artifacts."""

    def __init__(self, root_dir: str | Path):
        self.root_dir = Path(root_dir).expanduser().resolve()
        self.root_dir.mkdir(parents=True, exist_ok=True)

    def get_clean_text_path(self, doc_id: str) -> Path:
        """Return path for the cleaned fulltext of a document (stub)."""
        raise NotImplementedError

    def get_structured_doc_path(self, doc_id: str) -> Path:
        """Return path for a structured document JSON (stub)."""
        raise NotImplementedError
