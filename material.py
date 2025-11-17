import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from supabase import create_client, Client

router = APIRouter(prefix="/materials", tags=["Materials"])

# --- Supabase 設定 ---
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_ANON_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

BUCKET_NAME = "materials"   # Buket name tha is made by Supabase


@router.post("/upload")
async def upload_material(file: UploadFile = File(...)):
    try:
        #Read file
        file_bytes = await file.read()

        #Uplaod to Supabase Storage
        supabase.storage.from_(BUCKET_NAME).upload(
            path=file.filename,
            file=file_bytes,
            file_options={"content-type": file.content_type},
        )

        #Get public URL
        public_url = supabase.storage.from_(BUCKET_NAME).get_public_url(file.filename)

        return {
            "filename": file.filename,
            "url": public_url
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {e}")
