from sqlalchemy import Column, Integer, String, Float
from app.database.db import Base
from sqlalchemy import Column, Integer, String, Float, ForeignKey


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    specialization = Column(String, nullable=False)
    phone = Column(String, nullable=True)
    rating = Column(Float, default=0.0)
    tenant_id = Column(Integer, ForeignKey("tenants.id"), nullable=True)