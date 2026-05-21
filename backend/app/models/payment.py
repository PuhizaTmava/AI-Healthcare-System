from sqlalchemy import Column, Integer, Float, String, ForeignKey
from app.database.db import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    appointment_id = Column(Integer, ForeignKey("appointments.id"))
    amount = Column(Float, nullable=False)
    status = Column(String, default="pending")