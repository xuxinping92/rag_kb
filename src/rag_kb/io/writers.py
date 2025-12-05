from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import List

from ..types import Document


def write_manifest(docs: List[Document], path: Path) -> None:
    """Write a simple manifest for a batch of ingested documents."""
    manifest = {
        "created_at": datetime.utcnow().isoformat(),
        "documents": [
            {
                "id": d.id,
                "path": str(d.path),
                "title": d.metadata.title,
                "source": d.metadata.source,
            }
            for d in docs
        ],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
