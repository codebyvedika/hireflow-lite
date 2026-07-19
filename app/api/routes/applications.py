import uuid

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.crud import application as application_crud
from app.crud import candidate as candidate_crud
from app.crud import job as job_crud
from app.db.session import get_db
from app.schemas.application import ApplicationCreate, ApplicationOut, ApplicationStatusUpdate, ApplicationWithCandidate
from app.services.notifications import send_new_application_alert, send_status_update_email

router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("", response_model=ApplicationOut, status_code=status.HTTP_201_CREATED)
def apply_to_job(
    app_in: ApplicationCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    job = job_crud.get_job(db, app_in.job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")

    candidate = candidate_crud.get_candidate(db, app_in.candidate_id)
    if not candidate:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found")

    existing = application_crud.get_existing_application(db, app_in.job_id, app_in.candidate_id)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This candidate has already applied to this job",
        )

    application = application_crud.create_application(db, app_in)

    background_tasks.add_task(send_new_application_alert, job.title, candidate.full_name)

    return application


@router.get("/{application_id}", response_model=ApplicationWithCandidate)
def get_application(application_id: uuid.UUID, db: Session = Depends(get_db)):
    application = application_crud.get_application(db, application_id)
    if not application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")
    return application


@router.get("/by-job/{job_id}", response_model=list[ApplicationWithCandidate])
def list_applications_for_job(job_id: uuid.UUID, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    job = job_crud.get_job(db, job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return application_crud.list_applications_for_job(db, job_id, skip=skip, limit=limit)


@router.patch("/{application_id}/status", response_model=ApplicationOut)
def update_application_status(
    application_id: uuid.UUID,
    status_in: ApplicationStatusUpdate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    application = application_crud.get_application(db, application_id)
    if not application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")

    updated = application_crud.update_application_status(
        db, application, status_in.status, status_in.notes
    )

    background_tasks.add_task(
        send_status_update_email,
        application.candidate.email,
        application.job.title,
        status_in.status.value,
    )

    return updated