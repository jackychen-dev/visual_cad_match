from __future__ import annotations

from typing import Optional, Union

from pydantic import BaseModel, Field


class SubassemblySummary(BaseModel):
    internal_id: str #internal id of the subassembly


class ComponentRow(BaseModel):
    internal_id: str #internal id of the component
    part_number: str #part number of the component
    description : str #description of the component
  


class MatchCandidate(BaseModel):
    internal_id: str #internal id of the component
    score: float = Field(ge=0.0, le=1.0) #score of the match


class BoundingBox(BaseModel):
    x1: int #x coordinate of the top left corner of the bounding box
    y1: int #y coordinate of the top left corner of the bounding box
    x2: int
    y2: int #y coordinate of the bottom right corner of the bounding box


class DetectionResult(BaseModel):
    internal_id: str #internal id of the component  
    score: float = Field(ge=0.0, le=1.0) #score of the match
    bbox: Optional[BoundingBox] = None #bounding box of the component


class MatchResponse(BaseModel):
    top_matches: list[MatchCandidate] #top matches of the component
    detections: list[DetectionResult] #detections of the component


