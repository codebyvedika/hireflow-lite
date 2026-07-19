import uuid
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.crud import job as job_crud
from app.db.session import get_db
from app.schemas.job import JobCreate, JobOut, JobUpdate, JobWithStats

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.post("", response_model=JobOut, status_code=status.HTTP_201_CREATED)
def create_job(job_in: JobCreate, db: Session = Depends(get_db)):
    return job_crud.create_job(db, job_in)


@router.get("", response_model=list[JobOut])
def list_jobs(
    skip: int = 0,
    limit: int = 50,
    status_filter: Optional[str] = None,
    db: Session = Depends(get_db),
):
    return job_crud.list_jobs(db, skip=skip, limit=limit, status=status_filter)


@router.get("/{job_id}", response_model=JobWithStats)
def get_job(job_id: uuid.UUID, db: Session = Depends(get_db)):
    job = job_crud.get_job(db, job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")

    total = job_crud.count_applications_for_job(db, job_id)
    return JobWithStats(**JobOut.model_validate(job).model_dump(), total_applications=total)


@router.patch("/{job_id}", response_model=JobOut)
def update_job(job_id: uuid.UUID, job_in: JobUpdate, db: Session = Depends(get_db)):
    job = job_crud.get_job(db, job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")

    data = job_in.model_dump(exclude_unset=True)
    return job_crud.update_job(db, job, data)


@router.delete("/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job(job_id: uuid.UUID, db: Session = Depends(get_db)):
    job = job_crud.get_job(db, job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")

    job_crud.delete_job(db, job)
    return None