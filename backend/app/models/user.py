from sqlalchemy import Column, Integer, String, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.enums import UserRole


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(SQLEnum(UserRole), nullable=False)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=True)
    national_id = Column(String, unique=True, nullable=True)

    # Relationships
    organization = relationship("Organization", back_populates="users")
    proposals = relationship("Proposal", foreign_keys="Proposal.submitted_by", back_populates="submitter")
    assigned_proposals = relationship("Proposal", foreign_keys="Proposal.assigned_to", back_populates="assignee")
    reviews = relationship("Review", back_populates="reviewer")
    provider_proposals = relationship("ProviderProposal", back_populates="provider")
