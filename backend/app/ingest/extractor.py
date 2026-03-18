import fitz
import pytesseract
from PIL import Image
from docx import Document
from io import BytesIO
from typing import Tuple

SUPPORTED = {
    "application/pdf": "pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "docx",
    "image/jpeg": "image",
    "image/png":  "image",
    "image/jpg":  "image",
}

def extract_text(file_bytes: bytes, content_type: str) -> Tuple[str, str]:
    """Returns (raw_text, file_type)"""
    file_type = SUPPORTED.get(content_type)
    if not file_type:
        raise ValueError(f"Unsupported file type: {content_type}")

    if file_type == "pdf":
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        text = "\n".join(page.get_text() for page in doc)
    elif file_type == "docx":
        doc = Document(BytesIO(file_bytes))
        text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    elif file_type == "image":
        image = Image.open(BytesIO(file_bytes))
        text = pytesseract.image_to_string(image)

    return text.strip(), file_type
