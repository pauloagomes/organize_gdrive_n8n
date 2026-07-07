from fastapi import FastAPI
from app.routers import api

app = FastAPI(title="organize_gdrive_files - OCR service")

app.include_router(api.router, prefix="/ocr", tags=["ocr"])


@app.get("/")
async def root():
    return {"status": "ok", "service": "organize_gdrive_files"}
