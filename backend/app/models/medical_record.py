from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.db import Base


class MedicalRecord(Base):
    __tablename__ = "medical_records"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    diagnosis = Column(String, nullable=False)
    notes = Column(String, nullable=True)