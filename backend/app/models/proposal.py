from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
from app.core.enums import ProposalStatus


class Proposal(Base):
    __tablename__ = "proposals"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    objectives = Column(Text, nullable=False)
    scope = Column(Text, nullable=False)
    requirements = Column(Text, nullable=True)
    preferred_handler = Column(String, nullable=True)
    status = Column(SQLEnum(ProposalStatus), default=ProposalStatus.DRAFT, nullable=False)

    submitted_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    submitted_at = Column(DateTime(timezone=True), nullable=True)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    submitter = relationship("User", foreign_keys=[submitted_by], back_populates="proposals")
    assignee = relationship("User", foreign_keys=[assigned_to], back_populates="assigned_proposals")
    organization = relationship("Organization", back_populates="proposals")
    attachments = relationship("ProposalAttachment", back_populates="proposal", cascade="all, delete-orphan")
    reviews = relationship("Review", back_populates="proposal", cascade="all, delete-orphan")
    provider_proposals = relationship("ProviderProposal", back_populates="proposal", cascade="all, delete-orphan")
    award = relationship("Award", back_populates="proposal", uselist=False, cascade="all, delete-orphan")


class ProposalAttachment(Base):
    __tablename__ = "proposal_attachments"

    id = Column(Integer, primary_key=True, index=True)
    proposal_id = Column(Integer, ForeignKey("proposals.id"), nullable=False)
    filename = Column(String, nullable=False)
    original_filename = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    file_size = Column(Integer, nullable=True)
    content_type = Column(String, nullable=True)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    proposal = relationship("Proposal", back_populates="attachments")
