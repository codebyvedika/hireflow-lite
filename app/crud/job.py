import uuid
from typing import Optional

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.application import Application
from app.models.job import Job
from app.schemas.job import JobCreate


def create_job(db: Session, job_in: JobCreate) -> Job:
    job = Job(**job_in.model_dump())
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def get_job(db: Session, job_id: uuid.UUID) -> Optional[Job]:
    return db.query(Job).filter(Job.id == job_id).first()


def list_jobs(db: Session, skip: int = 0, limit: int = 50, status: Optional[str] = None):
    query = db.query(Job)
    if status:
        query = query.filter(Job.status == status)
    return query.order_by(Job.created_at.desc()).offset(skip).limit(limit).all()


def update_job(db: Session, job: Job, data: dict) -> Job:
    for field, value in data.items():
        setattr(job, field, value)
    db.commit()
    db.refresh(job)
    return job


def delete_job(db: Session, job: Job) -> None:
    db.delete(job)
    db.commit()


def count_applications_for_job(db: Session, job_id: uuid.UUID) -> int:
    return db.query(func.count(Application.id)).filter(Application.job_id == job_id).scalar()