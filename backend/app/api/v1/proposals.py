from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List
from datetime import datetime
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.core.enums import UserRole, ProposalStatus
from app.models.user import User
from app.models.proposal import Proposal, ProposalAttachment
from app.schemas.proposal import (
    ProposalCreate,
    ProposalUpdate,
    Proposal as ProposalSchema,
    ProposalWithDetails,
    ProposalStatusUpdate
)

router = APIRouter()


@router.get("/", response_model=List[ProposalWithDetails])
def list_proposals(
    status: ProposalStatus = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Proposal)

    # Filter based on user role
    if current_user.role == UserRole.END_USER:
        query = query.filter(Proposal.submitted_by == current_user.id)
    elif current_user.role == UserRole.SERVICE_PROVIDER:
        # Providers see proposals sent to providers
        query = query.filter(
            or_(
                Proposal.status == ProposalStatus.SENT_TO_PROVIDERS,
                Proposal.status == ProposalStatus.PROPOSALS_RECEIVED,
                Proposal.status == ProposalStatus.AWARDED
            )
        )
    # SDAIA reviewers see all proposals

    if status:
        query = query.filter(Proposal.status == status)

    proposals = query.order_by(Proposal.created_at.desc()).all()

    result = []
    for proposal in proposals:
        result.append({
            **proposal.__dict__,
            "submitter_name": proposal.submitter.full_name if proposal.submitter else None,
            "organization_name": proposal.organization.name if proposal.organization else None,
            "assignee_name": proposal.assignee.full_name if proposal.assignee else None,
            "attachments": proposal.attachments,
            "provider_proposals_count": len(proposal.provider_proposals)
        })

    return result


@router.get("/{proposal_id}", response_model=ProposalWithDetails)
def get_proposal(
    proposal_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    # Check permissions
    if current_user.role == UserRole.END_USER and proposal.submitted_by != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    if current_user.role == UserRole.SERVICE_PROVIDER:
        if proposal.status not in [ProposalStatus.SENT_TO_PROVIDERS, ProposalStatus.PROPOSALS_RECEIVED, ProposalStatus.AWARDED]:
            raise HTTPException(status_code=403, detail="Access denied")

    return {
        **proposal.__dict__,
        "submitter_name": proposal.submitter.full_name if proposal.submitter else None,
        "organization_name": proposal.organization.name if proposal.organization else None,
        "assignee_name": proposal.assignee.full_name if proposal.assignee else None,
        "attachments": proposal.attachments,
        "provider_proposals_count": len(proposal.provider_proposals)
    }


@router.post("/", response_model=ProposalSchema)
def create_proposal(
    proposal_data: ProposalCreate,
    current_user: User = Depends(require_role(UserRole.END_USER)),
    db: Session = Depends(get_db)
):
    proposal = Proposal(
        **proposal_data.dict(),
        submitted_by=current_user.id,
        organization_id=current_user.organization_id,
        status=ProposalStatus.DRAFT
    )

    db.add(proposal)
    db.commit()
    db.refresh(proposal)

    return proposal


@router.put("/{proposal_id}", response_model=ProposalSchema)
def update_proposal(
    proposal_id: int,
    proposal_data: ProposalUpdate,
    current_user: User = Depends(require_role(UserRole.END_USER)),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.submitted_by != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    if proposal.status != ProposalStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Can only edit draft proposals")

    for key, value in proposal_data.dict(exclude_unset=True).items():
        setattr(proposal, key, value)

    db.commit()
    db.refresh(proposal)

    return proposal


@router.post("/{proposal_id}/submit", response_model=ProposalSchema)
def submit_proposal(
    proposal_id: int,
    current_user: User = Depends(require_role(UserRole.END_USER)),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.submitted_by != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    if proposal.status != ProposalStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Proposal already submitted")

    proposal.status = ProposalStatus.SUBMITTED
    proposal.submitted_at = datetime.utcnow()

    db.commit()
    db.refresh(proposal)

    return proposal


@router.delete("/{proposal_id}")
def delete_proposal(
    proposal_id: int,
    current_user: User = Depends(require_role(UserRole.END_USER)),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.submitted_by != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    if proposal.status != ProposalStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Can only delete draft proposals")

    db.delete(proposal)
    db.commit()

    return {"message": "Proposal deleted successfully"}
