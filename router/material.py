from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import SessionLocal
from module import Material

router = APIRouter(prefix="/materials", tags=["Materials"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_material(title: str, description: str = "", file_url: str = "", db: Session = Depends(get_db)):
    new_material = Material(title=title, description=description, file_url=file_url)
    db.add(new_material)
    db.commit()
    db.refresh(new_material)
    return {"message": "Material uploaded", "material": new_material}


@router.get("/")
def list_materials(db: Session = Depends(get_db)):
    materials = db.query(Material).all()
    return materials


@router.get("/{material_id}")
def get_material(material_id: int, db: Session = Depends(get_db)):
    material = db.query(Material).filter(Material.id == material_id).first()
    if not material:
        raise HTTPException(status_code=404, detail="Material not found")
    return material
