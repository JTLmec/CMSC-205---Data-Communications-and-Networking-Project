from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import SessionLocal
from module import Submission, Assignment

router = APIRouter(prefix="/submissions", tags=["Submissions"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def submit_assignment(assignment_id: int, student_name: str, file_url: str = "", db: Session = Depends(get_db)):
    # Check assignment exists
    assignment = db.query(Assignment).filter(Assignment.id == assignment_id).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")

    submission = Submission(
        assignment_id=assignment_id,
        student_name=student_name,
        file_url=file_url
    )
    db.add(submission)
    db.commit()
    db.refresh(submission)
    return {"message": "Submission uploaded", "submission": submission}


@router.get("/")
def list_submissions(db: Session = Depends(get_db)):
    return db.query(Submission).all()


@router.get("/assignment/{assignment_id}")
def get_submissions_for_assignment(assignment_id: int, db: Session = Depends(get_db)):
    return db.query(Submission).filter(Submission.assignment_id == assignment_id).all()
