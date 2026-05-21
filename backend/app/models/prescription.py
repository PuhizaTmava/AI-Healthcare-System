from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.db import Base


class Prescription(Base):
    __tablename__ = "prescriptions"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    medication = Column(String, nullable=False)
    dosage = Column(String, nullable=False)
    instructions = Column(String, nullable=True)