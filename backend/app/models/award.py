from sqlalchemy import Column, Integer, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class Award(Base):
    __tablename__ = "awards"

    id = Column(Integer, primary_key=True, index=True)
    proposal_id = Column(Integer, ForeignKey("proposals.id"), nullable=False, unique=True)
    provider_proposal_id = Column(Integer, ForeignKey("provider_proposals.id"), nullable=False, unique=True)

    award_notes = Column(Text, nullable=True)
    awarded_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    proposal = relationship("Proposal", back_populates="award")
    provider_proposal = relationship("ProviderProposal", back_populates="award")
