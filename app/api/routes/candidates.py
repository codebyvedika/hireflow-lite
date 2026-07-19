import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.crud import candidate as candidate_crud
from app.db.session import get_db
from app.schemas.candidate import CandidateCreate, CandidateOut

router = APIRouter(prefix="/candidates", tags=["Candidates"])


@router.post("", response_model=CandidateOut, status_code=status.HTTP_201_CREATED)
def create_candidate(candidate_in: CandidateCreate, db: Session = Depends(get_db)):
    existing = candidate_crud.get_candidate_by_email(db, candidate_in.email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A candidate with this email already exists",
        )
    return candidate_crud.create_candidate(db, candidate_in)


@router.get("", response_model=list[CandidateOut])
def list_candidates(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return candidate_crud.list_candidates(db, skip=skip, limit=limit)


@router.get("/{candidate_id}", response_model=CandidateOut)
def get_candidate(candidate_id: uuid.UUID, db: Session = Depends(get_db)):
    candidate = candidate_crud.get_candidate(db, candidate_id)
    if not candidate:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found")
    return candidate