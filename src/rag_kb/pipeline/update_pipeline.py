from __future__ import annotations

from .base import BasePipeline


class UpdatePipeline(BasePipeline):
    """
    TODO: Implement incremental knowledge base updates based on manifest:
    - Read the old and new manifests
    - Compare file paths + hash
    - Reconstruct chunks & vectors only for newly added/modified files
    """

    pass
