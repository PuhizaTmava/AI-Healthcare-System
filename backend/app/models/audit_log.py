from sqlalchemy import Column, Integer, String
from app.database.db import Base

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    action = Column(String, nullable=False)
    user_email = Column(String, nullable=True)
    description = Column(String, nullable=True)