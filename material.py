import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from supabase import create_client, Client
import uuid
from storage3.exceptions import StorageApiError
import traceback

router = APIRouter(prefix="/materials", tags=["Materials"])

#These are defied on Render
SUPABASE_URL = os.getenv("SUPABASE_URL")
#SUPABASE_KEY = os.getenv("SUPABASE_ANON_KEY")
SUPABASE_SERVICE_ROLE = os.getenv("SUPABASE_SERVICE_ROLE")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_ROLE)
BUCKET_NAME = "materials"

@router.post("/upload")
async def upload_material(file: UploadFile = File(...)):
    try:
        file_bytes = await file.read()
        #Names unique to avoid collision
        filename = f"{uuid.uuid4()}_{file.filename}"

        res = supabase.storage.from_(BUCKET_NAME).upload(
            filename,
            file_bytes,
            file_options={"content-type": file.content_type}
        )

        #public_url = supabase.storage.from_(BUCKET_NAME).get_public_url(file.filename)

        return {
            "filename": file.filename,
            "path": res.path,
            #"url": public_url
        }

    except Exception as e:
        print("=== ERROR DETAIL ===")
        print(traceback.format_exc())
        print("====================")
        raise HTTPException(status_code=500, detail=f"Upload failed: {e}")

