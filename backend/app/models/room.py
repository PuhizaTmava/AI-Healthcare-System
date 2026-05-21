from sqlalchemy import Column, Integer, String
from app.database.db import Base


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    room_number = Column(String, nullable=False)
    floor = Column(Integer, nullable=False)