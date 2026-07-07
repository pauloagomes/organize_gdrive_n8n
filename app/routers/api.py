from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.ocr_service import process_document

router = APIRouter()


@router.post("/process")
async def process_ocr(file: UploadFile = File(...)):
    contents = await file.read()
    filename = file.filename or "unknown"
    try:
        document = process_document(contents, filename)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {
        "filename": document.filename,
        "format": document.format,
        "doctype": document.doctype,
        "docdate": document.docdate,
        "year": document.year,
        "month": document.month,
        "text": document.text_extract,
    }
