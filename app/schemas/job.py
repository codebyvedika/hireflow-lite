import uuid
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

from app.models.job import JobStatusEnum


class JobCreate(BaseModel):
    title: str = Field(min_length=2, max_length=150)
    department: str = Field(min_length=2, max_length=100)
    location: str = Field(min_length=2, max_length=100)
    description: str = Field(min_length=10)


class JobUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=2, max_length=150)
    department: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None
    status: Optional[JobStatusEnum] = None


class JobOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    title: str
    department: str
    location: str
    description: str
    status: JobStatusEnum
    created_at: datetime


class JobWithStats(JobOut):
    total_applications: int = 0