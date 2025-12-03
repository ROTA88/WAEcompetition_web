from sqlalchemy import Column, Integer, Float, String, TIMESTAMP, ForeignKey
from .database import Base

class Tracklog(Base):
    __tablename__ = "tracklogs"

    id = Column(Integer, primary_key=True, index=True)
    pilot_id = Column(Integer, ForeignKey("pilots.id", ondelete="CASCADE"), nullable=False)
    task_id = Column(Integer, ForeignKey("tasks.id", ondelete="CASCADE"), nullable=False)
    filename = Column(String(255))
    distance = Column(Float)
    max_altitude = Column(Float)
    max_climb_rate = Column(Float)
    total_points = Column(Float)
    created_at = Column(TIMESTAMP)
