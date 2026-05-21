from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.db import Base


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    appointment_date = Column(String, nullable=False)
    reason = Column(String, nullable=True)
    status = Column(String, default="pending")