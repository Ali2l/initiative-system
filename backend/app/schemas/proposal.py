from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.core.enums import ProposalStatus


class ProposalAttachmentBase(BaseModel):
    filename: str
    original_filename: str
    file_size: Optional[int] = None
    content_type: Optional[str] = None


class ProposalAttachment(ProposalAttachmentBase):
    id: int
    proposal_id: int
    file_path: str
    uploaded_at: datetime

    class Config:
        from_attributes = True


class ProposalBase(BaseModel):
    title: str
    description: str
    objectives: str
    scope: str
    requirements: Optional[str] = None
    preferred_handler: Optional[str] = None


class ProposalCreate(ProposalBase):
    pass


class ProposalUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    objectives: Optional[str] = None
    scope: Optional[str] = None
    requirements: Optional[str] = None
    preferred_handler: Optional[str] = None


class Proposal(ProposalBase):
    id: int
    status: ProposalStatus
    submitted_by: int
    organization_id: int
    assigned_to: Optional[int] = None
    created_at: datetime
    submitted_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ProposalWithDetails(Proposal):
    submitter_name: Optional[str] = None
    organization_name: Optional[str] = None
    assignee_name: Optional[str] = None
    attachments: List[ProposalAttachment] = []
    provider_proposals_count: int = 0


class ProposalStatusUpdate(BaseModel):
    status: ProposalStatus
