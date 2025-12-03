from pydantic import BaseModel
from typing import Optional

class TrackSummary(BaseModel):
    filename: str
    distance_km: float
    time_min: Optional[float]
    points_count: int
    start_time: Optional[str]
    end_time: Optional[str]
