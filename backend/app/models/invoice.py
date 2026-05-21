from sqlalchemy import Column, Integer, Float, ForeignKey
from app.database.db import Base


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float, nullable=False)