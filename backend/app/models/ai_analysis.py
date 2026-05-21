from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.db import Base

class AIAnalysis(Base):
    __tablename__ = "ai_analysis"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    input_text = Column(String, nullable=False)
    result = Column(String, nullable=False)