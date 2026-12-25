from fastapi import APIRouter, UploadFile, File, Depends
from core.security import user
from documents.loader import render_upload
from documents.vision import extract_fields

router = APIRouter()

@router.post("/api/extract")
def extract(file: UploadFile = File(...), uid=Depends(user)):
    return extract_fields(render_upload(file))
