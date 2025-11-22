from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from decimal import Decimal
from app.core.enums import ProviderProposalStatus


class ProviderProposalBase(BaseModel):
    technical_approach: str
    cost_estimate: Optional[Decimal] = None
    timeline_estimate: Optional[str] = None
    additional_notes: Optional[str] = None


class ProviderProposalCreate(ProviderProposalBase):
    proposal_id: int


class ProviderProposal(ProviderProposalBase):
    id: int
    proposal_id: int
    provider_id: int
    status: ProviderProposalStatus
    submitted_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ProviderProposalWithDetails(ProviderProposal):
    provider_name: Optional[str] = None
    provider_organization: Optional[str] = None
    proposal_title: Optional[str] = None
    is_awarded: bool = False
