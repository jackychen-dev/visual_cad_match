from __future__ import annotations

from fastapi import APIRouter

from app.models.schemas import ComponentRow, SubassemblySummary
from app.services import metadata_store

router = APIRouter(prefix="", tags=["metadata"])


@router.get("/subassemblies", response_model=list[SubassemblySummary])
def list_subassemblies() -> list[SubassemblySummary]:
    ids = metadata_store.list_subassemblies()
    return [SubassemblySummary(internal_id=sid) for sid in ids]


@router.get("/subassemblies/{subassembly_id}/components", response_model=list[ComponentRow])
def get_components(subassembly_id: str) -> list[ComponentRow]:
    rows = metadata_store.get_components(subassembly_id=subassembly_id)
    # Pydantic will validate and coerce types as needed.
    return [ComponentRow(**row) for row in rows]


