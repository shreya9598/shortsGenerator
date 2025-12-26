from pydantic import BaseModel
from typing import List

# Equivalent to a Java Request DTO
class VideoRequest(BaseModel):
    url: str
    timestamps: List[str]

# Equivalent to a Java Response DTO
class JobResponse(BaseModel):
    message: str
    job_id: str
    status: str