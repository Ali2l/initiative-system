from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import require_role
from app.core.enums import UserRole, ProposalStatus, ProviderProposalStatus
from app.models.user import User
from app.models.proposal import Proposal
from app.models.provider_proposal import ProviderProposal
from app.models.award import Award
from app.schemas.award import AwardCreate, Award as AwardSchema, AwardWithDetails

router = APIRouter()


@router.post("/", response_model=AwardSchema)
def create_award(
    award_data: AwardCreate,
    current_user: User = Depends(require_role(UserRole.SDAIA_REVIEWER)),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == award_data.proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.status != ProposalStatus.PROPOSALS_RECEIVED:
        raise HTTPException(status_code=400, detail="Proposal must be in PROPOSALS_RECEIVED status")

    provider_proposal = db.query(ProviderProposal).filter(
        ProviderProposal.id == award_data.provider_proposal_id
    ).first()

    if not provider_proposal:
        raise HTTPException(status_code=404, detail="Provider proposal not found")

    if provider_proposal.proposal_id != award_data.proposal_id:
        raise HTTPException(status_code=400, detail="Provider proposal does not match proposal")

    # Check if award already exists
    existing_award = db.query(Award).filter(Award.proposal_id == award_data.proposal_id).first()
    if existing_award:
        raise HTTPException(status_code=400, detail="Award already exists for this proposal")

    # Create award
    award = Award(
        proposal_id=award_data.proposal_id,
        provider_proposal_id=award_data.provider_proposal_id,
        award_notes=award_data.award_notes
    )

    db.add(award)

    # Update statuses
    proposal.status = ProposalStatus.AWARDED
    provider_proposal.status = ProviderProposalStatus.AWARDED

    # Mark other provider proposals as not selected
    other_proposals = db.query(ProviderProposal).filter(
        ProviderProposal.proposal_id == award_data.proposal_id,
        ProviderProposal.id != award_data.provider_proposal_id
    ).all()

    for pp in other_proposals:
        pp.status = ProviderProposalStatus.NOT_SELECTED

    db.commit()
    db.refresh(award)

    return award


@router.get("/{proposal_id}", response_model=AwardWithDetails)
def get_award(
    proposal_id: int,
    db: Session = Depends(get_db)
):
    award = db.query(Award).filter(Award.proposal_id == proposal_id).first()

    if not award:
        raise HTTPException(status_code=404, detail="Award not found")

    return {
        **award.__dict__,
        "provider_name": award.provider_proposal.provider.full_name if award.provider_proposal and award.provider_proposal.provider else None,
        "provider_organization": award.provider_proposal.provider.organization.name if award.provider_proposal and award.provider_proposal.provider and award.provider_proposal.provider.organization else None,
        "proposal_title": award.proposal.title if award.proposal else None
    }


@router.post("/{proposal_id}/close")
def close_awarded_proposal(
    proposal_id: int,
    current_user: User = Depends(require_role(UserRole.SDAIA_REVIEWER)),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.status != ProposalStatus.AWARDED:
        raise HTTPException(status_code=400, detail="Only awarded proposals can be closed")

    proposal.status = ProposalStatus.CLOSED

    db.commit()

    return {"message": "Proposal closed successfully"}
