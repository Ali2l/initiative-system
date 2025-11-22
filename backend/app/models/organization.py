from sqlalchemy import Column, Integer, String, Enum as SQLEnum
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.enums import OrganizationType


class Organization(Base):
    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    name_ar = Column(String, nullable=True)
    type = Column(SQLEnum(OrganizationType), nullable=False)
    sector = Column(String, nullable=True)

    # Relationships
    users = relationship("User", back_populates="organization")
    proposals = relationship("Proposal", back_populates="organization")
