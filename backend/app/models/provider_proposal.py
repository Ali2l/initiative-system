from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Numeric, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
from app.core.enums import ProviderProposalStatus


class ProviderProposal(Base):
    __tablename__ = "provider_proposals"

    id = Column(Integer, primary_key=True, index=True)
    proposal_id = Column(Integer, ForeignKey("proposals.id"), nullable=False)
    provider_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    technical_approach = Column(Text, nullable=False)
    cost_estimate = Column(Numeric(12, 2), nullable=True)
    timeline_estimate = Column(String, nullable=True)
    additional_notes = Column(Text, nullable=True)

    status = Column(SQLEnum(ProviderProposalStatus), default=ProviderProposalStatus.SUBMITTED, nullable=False)

    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    proposal = relationship("Proposal", back_populates="provider_proposals")
    provider = relationship("User", back_populates="provider_proposals")
    award = relationship("Award", back_populates="provider_proposal", uselist=False)
