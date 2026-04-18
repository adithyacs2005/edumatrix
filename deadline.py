from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.database import Base

class Deadline(Base):
    __tablename__ = "deadlines"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    subject = Column(String)
    deadline_date = Column(DateTime)

    # 🔥 NEW: link to teacher
    created_by = Column(Integer, ForeignKey("users.id"))