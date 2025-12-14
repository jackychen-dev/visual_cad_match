from __future__ import annotations

import logging
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from app.services.embeddings import EmbeddingsService #imports the embeddings service, which is the class that was written

logger = logging.getLogger(__name__)


def _default_subassemblies_dir() -> Path:
    """Return the default path to reference images."""
    # backend/app/services/reference_index.py -> backend -> visual_cad_match -> data/subassemblies
    return (Path(__file__).resolve().parents[3] / "data" / "subassemblies").resolve() 
    #returns the path to the subassemblies directory images and so on


@dataclass
class ReferenceIndex:
    """In-memory index of reference image embeddings."""

    subassemblies_dir: Path = field(default_factory=_default_subassemblies_dir) 
    #returns the path to the subassemblies directory images and so on
    _embedder: EmbeddingsService = field(default_factory=EmbeddingsService, repr=False) #embeddings service
    _index: dict[str, np.ndarray] = field(default_factory=dict, init=False, repr=False)#dictionary of subassembly_id and embedding
    _loaded: bool = field(default=False, init=False, repr=False)#boolean to check if the index is loaded

    def _ensure_loaded(self) -> None:
        if self._loaded: #if the index is already loaded, return
            return

        if not self.subassemblies_dir.exists(): #if the subassemblies directory does not exist, log a warning and set the loaded flag to true
            logger.warning("Subassemblies directory not found: %s", self.subassemblies_dir) 
            self._loaded = True #set the loaded flag to true
            return

        for img_path in self.subassemblies_dir.glob("*.jpg"):#img_path is all of the images in the subassemblies directory
            subassembly_id = img_path.stem  # e.g. "station_1" from "station_1.jpg", this is a string 
            try:
                image_bytes = img_path.read_bytes() #reads the image bytes from the image path
                embedding = self._embedder.embed_image(image_bytes) #embeds the image bytes using the embeddings service
                self._index[subassembly_id] = np.array(embedding, dtype=np.float32)#stores the embedding in the dictionary, _index calls that dictionary 
                logger.info("Indexed %s", subassembly_id) #logs the subassembly_id that was indexed
            except Exception as exc:
                logger.exception("Failed to index %s: %s", img_path, exc) #logs the exception if the image fails to index

        logger.info("Reference index loaded: %d subassemblies", len(self._index)) #logs the number of subassemblies that were indexed
        self._loaded = True #set the loaded flag to true

    def query(self, embedding: list[float], top_k: int = 5) -> list[tuple[str, float]]:
        """Return top_k most similar (subassembly_id, score) pairs."""
        self._ensure_loaded() #ensures the index is loaded

        if not self._index: #if the index is empty, return an empty list
            return []

        query_vec = np.array(embedding, dtype=np.float32)#converts the embedding to a numpy array of the photo the user just uploaded
        query_vec = query_vec / (np.linalg.norm(query_vec) + 1e-12)#normalizes the query vector

        scores: list[tuple[str, float]] = []#list of tuples of subassembly_id and score
        for sid, ref_vec in self._index.items():#sid is the subassembly_id and ref_vec is the embedding of the reference image
            # Cosine similarity (both are unit-normalized)
            sim = float(np.dot(query_vec, ref_vec))#computes the cosine similarity between the query vector and the reference vector
            scores.append((sid, sim))

        # Sort descending by score
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:top_k]


# Module-level singleton (lazy-loaded on first query)
index = ReferenceIndex()


def query(embedding: list[float], top_k: int = 5) -> list[tuple[str, float]]:
    return index.query(embedding, top_k)