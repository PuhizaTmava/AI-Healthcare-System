from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.db import Base


class Insurance(Base):
    __tablename__ = "insurance"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"))
    provider = Column(String, nullable=False)
    policy_number = Column(String, nullable=False)