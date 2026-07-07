import io
import os
import re
from typing import Optional

from PIL import Image
import pytesseract
from pdf2image import convert_from_bytes

from app.models.document import CATEGORIAS, Document
        
TESSERACT_CMD = os.getenv("TESSERACT_CMD")
if TESSERACT_CMD:
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

PASTA_IMAGENS = "imagens"
PASTA_SAIDA = "Organizado"

def process_document(file_bytes: bytes, filename: str) -> Document:
    """Processa o documento, extraindo texto e classificando."""
    text_extract = extract_text_from_file(file_bytes, filename)
    doctype = classificar(text_extract)
    year, month = extrair_data(text_extract)

    document = Document(
        file_bytes=file_bytes,
        filename=filename,
        format=os.path.splitext(filename)[1].lower(),
        doctype=doctype,
        text_extract=text_extract,
        docdate=f"{year}_{month}" if year and month else "Desconhecido",
        year=year if year else 0,
        month=month if month else 0
    )

    return document

def extract_text_from_file(file_bytes: bytes, filename: Optional[str] = None) -> str:
    """Extract text from images or PDFs (bytes).

    Supports common image formats and PDF (via pdf2image).
    """
    try:
        # PDF handling
        if filename and filename.lower().endswith(".pdf"):
            images = convert_from_bytes(file_bytes)
            texts = []
            for img in images:
                texts.append(pytesseract.image_to_string(img))
            return "\n\n".join(texts)

        # Image handling
        image = Image.open(io.BytesIO(file_bytes))
        return pytesseract.image_to_string(image)
    except FileNotFoundError as exc:
        raise RuntimeError(
            "OCR dependencies not found. Install poppler-utils and tesseract-ocr (or the equivalent for your distro)."
        ) from exc

def classificar(texto):
    t = texto.lower()

    melhor_categoria = "Nao_Classificados"
    maior_score = 0

    for categoria, palavras in CATEGORIAS.items():
        score = sum(1 for p in palavras if p in t)

        if score > maior_score:
            maior_score = score
            melhor_categoria = categoria

    return melhor_categoria

def extrair_data(texto):
    # DD/MM/AAAA ou DD-MM-AAAA
    match = re.search(r"(\d{2})[/-](\d{2})[/-](\d{4})", texto)
    if match:
        dia, mes, ano = match.groups()
        return int(ano), int(mes)
    return None, None


