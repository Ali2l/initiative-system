from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.core.enums import RoutingDecision


class ReviewBase(BaseModel):
    strategic_alignment: Optional[str] = None
    feasibility: Optional[str] = None
    innovation_level: Optional[str] = None
    notes: Optional[str] = None
    routing_decision: Optional[RoutingDecision] = None
    selected_providers: Optional[List[int]] = None


class ReviewCreate(ReviewBase):
    proposal_id: int


class Review(ReviewBase):
    id: int
    proposal_id: int
    reviewer_id: int
    reviewed_at: datetime

    class Config:
        from_attributes = True


class ReviewWithReviewer(Review):
    reviewer_name: Optional[str] = None
