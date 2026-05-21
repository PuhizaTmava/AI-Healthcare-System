from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.database.db import Base


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    rating = Column(Float, nullable=False)
    comment = Column(String, nullable=True)