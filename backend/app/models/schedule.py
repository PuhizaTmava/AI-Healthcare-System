from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.db import Base


class Schedule(Base):
    __tablename__ = "schedules"

    id = Column(Integer, primary_key=True, index=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    available_day = Column(String, nullable=False)
    available_time = Column(String, nullable=False)