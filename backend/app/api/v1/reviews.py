from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.core.enums import UserRole, ProposalStatus, RoutingDecision
from app.models.user import User
from app.models.proposal import Proposal
from app.models.review import Review
from app.schemas.review import ReviewCreate, Review as ReviewSchema, ReviewWithReviewer

router = APIRouter()


@router.post("/", response_model=ReviewSchema)
def create_review(
    review_data: ReviewCreate,
    current_user: User = Depends(require_role(UserRole.SDAIA_REVIEWER)),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == review_data.proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.status != ProposalStatus.SUBMITTED:
        raise HTTPException(status_code=400, detail="Proposal must be in SUBMITTED status")

    # Create review
    selected_providers_str = None
    if review_data.selected_providers:
        selected_providers_str = ",".join(str(p) for p in review_data.selected_providers)

    review = Review(
        proposal_id=review_data.proposal_id,
        reviewer_id=current_user.id,
        strategic_alignment=review_data.strategic_alignment,
        feasibility=review_data.feasibility,
        innovation_level=review_data.innovation_level,
        notes=review_data.notes,
        routing_decision=review_data.routing_decision,
        selected_providers=selected_providers_str
    )

    db.add(review)

    # Update proposal status based on routing decision
    proposal.status = ProposalStatus.UNDER_REVIEW

    if review_data.routing_decision == RoutingDecision.SDAIA_INTERNAL:
        proposal.status = ProposalStatus.ASSIGNED_TO_SDAIA
        proposal.assigned_to = current_user.id
    elif review_data.routing_decision == RoutingDecision.SERVICE_PROVIDERS:
        proposal.status = ProposalStatus.SENT_TO_PROVIDERS

    db.commit()
    db.refresh(review)

    return review


@router.get("/proposal/{proposal_id}", response_model=List[ReviewWithReviewer])
def get_proposal_reviews(
    proposal_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    reviews = db.query(Review).filter(Review.proposal_id == proposal_id).all()

    result = []
    for review in reviews:
        result.append({
            **review.__dict__,
            "reviewer_name": review.reviewer.full_name if review.reviewer else None,
            "selected_providers": review.selected_providers.split(",") if review.selected_providers else []
        })

    return result


@router.post("/{proposal_id}/complete")
def complete_proposal(
    proposal_id: int,
    current_user: User = Depends(require_role(UserRole.SDAIA_REVIEWER)),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.status != ProposalStatus.ASSIGNED_TO_SDAIA:
        raise HTTPException(status_code=400, detail="Only ASSIGNED_TO_SDAIA proposals can be completed")

    proposal.status = ProposalStatus.CLOSED

    db.commit()

    return {"message": "Proposal marked as completed"}
