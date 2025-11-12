from fastapi import APIRouter

router = APIRouter()

@router.post("/signup")
def signup():
    return {"message": "User signup (to be implemented)"}

@router.post("/login")
def login():
    return {"message": "User login (to be implemented)"}
