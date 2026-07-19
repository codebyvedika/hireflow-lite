import uuid
from typing import Optional

from sqlalchemy.orm import Session

from app.models.candidate import Candidate
from app.schemas.candidate import CandidateCreate


def get_candidate_by_email(db: Session, email: str) -> Optional[Candidate]:
    return db.query(Candidate).filter(Candidate.email == email).first()


def get_candidate(db: Session, candidate_id: uuid.UUID) -> Optional[Candidate]:
    return db.query(Candidate).filter(Candidate.id == candidate_id).first()


def create_candidate(db: Session, candidate_in: CandidateCreate) -> Candidate:
    candidate = Candidate(**candidate_in.model_dump())
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    return candidate


def list_candidates(db: Session, skip: int = 0, limit: int = 50):
    return db.query(Candidate).order_by(Candidate.created_at.desc()).offset(skip).limit(limit).all()