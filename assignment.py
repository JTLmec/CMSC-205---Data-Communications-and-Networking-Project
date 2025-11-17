from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import SessionLocal
from module import Assignment
from datetime import datetime

router = APIRouter(prefix="/assignments", tags=["Assignments"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_assignment(title: str, description: str = "", due_date: datetime = None, db: Session = Depends(get_db)):
    assignment = Assignment(title=title, description=description, due_date=due_date)
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    return {"message": "Assignment created", "assignment": assignment}


@router.get("/")
def list_assignments(db: Session = Depends(get_db)):
    assignments = db.query(Assignment).all()
    return assignments


@router.get("/{assignment_id}")
def get_assignment(assignment_id: int, db: Session = Depends(get_db)):
    assignment = db.query(Assignment).filter(Assignment.id == assignment_id).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return assignment
