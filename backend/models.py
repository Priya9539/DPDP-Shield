
from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.sql import func
from database import Base


class ConsentRecord(Base):
    __tablename__ = "consent_records"

    consent_id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    purpose = Column(String, nullable=False)
    consent_given = Column(Boolean, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

