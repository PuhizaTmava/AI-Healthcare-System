from sqlalchemy import Column, Integer, String
from app.database.db import Base

class Medicine(Base):
    __tablename__ = "medicines"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    dosage_form = Column(String, nullable=False)
    description = Column(String, nullable=True)