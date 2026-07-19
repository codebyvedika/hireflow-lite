import uuid
from typing import Optional

from sqlalchemy.orm import Session, joinedload

from app.models.application import Application
from app.schemas.application import ApplicationCreate


def create_application(db: Session, app_in: ApplicationCreate) -> Application:
    application = Application(
        job_id=app_in.job_id,
        candidate_id=app_in.candidate_id,
        notes=app_in.notes,
    )
    db.add(application)
    db.commit()
    db.refresh(application)
    return application


def get_application(db: Session, application_id: uuid.UUID) -> Optional[Application]:
    return (
        db.query(Application)
        .options(joinedload(Application.candidate), joinedload(Application.job))
        .filter(Application.id == application_id)
        .first()
    )


def get_existing_application(db: Session, job_id: uuid.UUID, candidate_id: uuid.UUID) -> Optional[Application]:
    return (
        db.query(Application)
        .filter(Application.job_id == job_id, Application.candidate_id == candidate_id)
        .first()
    )


def list_applications_for_job(db: Session, job_id: uuid.UUID, skip: int = 0, limit: int = 100):
    return (
        db.query(Application)
        .options(joinedload(Application.candidate))
        .filter(Application.job_id == job_id)
        .order_by(Application.applied_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_application_status(db: Session, application: Application, status, notes: Optional[str]) -> Application:
    application.status = status
    if notes is not None:
        application.notes = notes
    db.commit()
    db.refresh(application)
    return application