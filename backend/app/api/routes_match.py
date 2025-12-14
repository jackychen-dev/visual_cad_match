from __future__ import annotations

from fastapi import APIRouter, File, UploadFile

from app.models.schemas import MatchCandidate, MatchResponse
from app.services.embeddings import EmbeddingsService
from app.services import reference_index
from app.utils.image_io import read_upload_bytes

router = APIRouter(prefix="", tags=["match"])

# Create one embeddings service (loads model once)
_embedder = EmbeddingsService()#creates one embeddings service to load the model once


@router.post("/match", response_model=MatchResponse)#this is the endpoint that will be used to match the uploaded image to the known subassemblies
async def match_image(image: UploadFile = File(...)) -> MatchResponse:#this is the function that will be used to match the uploaded image to the known subassemblies
    """Match an uploaded photo to known subassemblies."""

    # 1. Read the uploaded image
    image_bytes = await read_upload_bytes(image)#reads the uploaded image from the user

    # 2. Convert to embedding
    embedding = _embedder.embed_image(image_bytes)#converts the uploaded image to an embedding

    # 3. Query the reference index
    top_results = reference_index.query(embedding, top_k=5)#queries the reference index for the top 5 matches

    # 4. Build response
    top_matches = [
        MatchCandidate(internal_id=sid, score=min(score, 1.0))  # clamp to max 1.0
        for sid, score in top_results
    ]
    

    return MatchResponse(top_matches=top_matches, detections=[])#returns the response with the top 5 matches


