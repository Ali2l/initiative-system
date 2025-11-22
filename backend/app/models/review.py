from sqlalchemy import Column, Integer, Text, ForeignKey, DateTime, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
from app.core.enums import RoutingDecision


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    proposal_id = Column(Integer, ForeignKey("proposals.id"), nullable=False)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    strategic_alignment = Column(Text, nullable=True)
    feasibility = Column(Text, nullable=True)
    innovation_level = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)

    routing_decision = Column(SQLEnum(RoutingDecision), nullable=True)
    selected_providers = Column(Text, nullable=True)  # Comma-separated provider IDs

    reviewed_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    proposal = relationship("Proposal", back_populates="reviews")
    reviewer = relationship("User", back_populates="reviews")
