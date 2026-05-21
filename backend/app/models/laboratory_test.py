from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.db import Base

class LaboratoryTest(Base):
    __tablename__ = "laboratory_tests"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    test_name = Column(String, nullable=False)
    result = Column(String, nullable=True)
    status = Column(String, default="pending")