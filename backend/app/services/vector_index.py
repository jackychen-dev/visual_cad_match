from __future__ import annotations

from dataclasses import dataclass


@dataclass
class VectorIndex:
    """Template for a vector index.

    TODO: Replace this with a real vector database or ANN index.
    """

    def query(self, embedding: list[float], top_k: int = 5) -> list[tuple[str, float]]:
        """Return a list of (subassembly_id, score).

        Placeholder returns empty list.
        """

        # TODO: implement real similarity search
        return []


