from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AwardBase(BaseModel):
    award_notes: Optional[str] = None


class AwardCreate(AwardBase):
    proposal_id: int
    provider_proposal_id: int


class Award(AwardBase):
    id: int
    proposal_id: int
    provider_proposal_id: int
    awarded_at: datetime

    class Config:
        from_attributes = True


class AwardWithDetails(Award):
    provider_name: Optional[str] = None
    provider_organization: Optional[str] = None
    proposal_title: Optional[str] = None
