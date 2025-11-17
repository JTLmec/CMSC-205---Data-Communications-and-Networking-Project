#You need to install 
# pip fastapi
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
#router is a parent
from router import auth, material, assignment, submission

app = FastAPI(title="Remote Learning Platform MVP")

#Register router
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(material.router, prefix="/materials", tags=["Materials"])
app.include_router(assignment.router, prefix="/assignments", tags=["Assignments"])
app.include_router(submission.router, prefix="/submissions", tags=["Submissions"])

#it's allowed to show uploaded file
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Remote Learning Platform API"}
