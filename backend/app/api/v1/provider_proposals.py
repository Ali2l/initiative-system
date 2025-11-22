from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.core.enums import UserRole, ProposalStatus, ProviderProposalStatus
from app.models.user import User
from app.models.proposal import Proposal
from app.models.provider_proposal import ProviderProposal
from app.models.award import Award
from app.schemas.provider_proposal import (
    ProviderProposalCreate,
    ProviderProposal as ProviderProposalSchema,
    ProviderProposalWithDetails
)

router = APIRouter()


@router.post("/", response_model=ProviderProposalSchema)
def create_provider_proposal(
    proposal_data: ProviderProposalCreate,
    current_user: User = Depends(require_role(UserRole.SERVICE_PROVIDER)),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_data.proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.status != ProposalStatus.SENT_TO_PROVIDERS:
        raise HTTPException(status_code=400, detail="Proposal not open for provider submissions")

    # Check if provider already submitted
    existing = db.query(ProviderProposal).filter(
        ProviderProposal.proposal_id == proposal_data.proposal_id,
        ProviderProposal.provider_id == current_user.id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="You have already submitted a proposal")

    provider_proposal = ProviderProposal(
        **proposal_data.dict(),
        provider_id=current_user.id,
        status=ProviderProposalStatus.SUBMITTED
    )

    db.add(provider_proposal)

    # Update main proposal status to PROPOSALS_RECEIVED
    if proposal.status == ProposalStatus.SENT_TO_PROVIDERS:
        proposal.status = ProposalStatus.PROPOSALS_RECEIVED

    db.commit()
    db.refresh(provider_proposal)

    return provider_proposal


@router.get("/my-proposals", response_model=List[ProviderProposalWithDetails])
def get_my_provider_proposals(
    current_user: User = Depends(require_role(UserRole.SERVICE_PROVIDER)),
    db: Session = Depends(get_db)
):
    proposals = db.query(ProviderProposal).filter(
        ProviderProposal.provider_id == current_user.id
    ).all()

    result = []
    for pp in proposals:
        is_awarded = db.query(Award).filter(Award.provider_proposal_id == pp.id).first() is not None
        result.append({
            **pp.__dict__,
            "provider_name": pp.provider.full_name if pp.provider else None,
            "provider_organization": pp.provider.organization.name if pp.provider and pp.provider.organization else None,
            "proposal_title": pp.proposal.title if pp.proposal else None,
            "is_awarded": is_awarded
        })

    return result


@router.get("/proposal/{proposal_id}", response_model=List[ProviderProposalWithDetails])
def get_provider_proposals_for_proposal(
    proposal_id: int,
    current_user: User = Depends(require_role(UserRole.SDAIA_REVIEWER)),
    db: Session = Depends(get_db)
):
    proposals = db.query(ProviderProposal).filter(
        ProviderProposal.proposal_id == proposal_id
    ).all()

    result = []
    for pp in proposals:
        is_awarded = db.query(Award).filter(Award.provider_proposal_id == pp.id).first() is not None
        result.append({
            **pp.__dict__,
            "provider_name": pp.provider.full_name if pp.provider else None,
            "provider_organization": pp.provider.organization.name if pp.provider and pp.provider.organization else None,
            "proposal_title": pp.proposal.title if pp.proposal else None,
            "is_awarded": is_awarded
        })

    return result
