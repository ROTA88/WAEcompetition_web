from sqlalchemy import Column, Integer, String, TIMESTAMP
from .database import Base

class Pilot(Base):
    __tablename__ = "pilots"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    glider = Column(String(100))
    category = Column(String(50))
    created_at = Column(TIMESTAMP)
