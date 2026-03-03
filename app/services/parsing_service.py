from pdfminer.high_level import extract_text
import re
from .qr_service import extract_qr_from_pdf
from .aade_client import fetch_aade_data
from .ocr_service import ocr_pdf_from_bytes
from app.services.text_invoice_parser import parse_text_invoice


def parse_invoice(pdf_bytes: bytes) -> dict:
    # STEP 1: Try QR detection first
    qr_url = extract_qr_from_pdf(pdf_bytes)
    if qr_url and "aade" in qr_url.lower():
        data = fetch_aade_data(qr_url)
        return {
            "source": "AADE_QR",
            "data": data,
            "raw_text": None
        }

    # STEP 2: Try digital PDF text extraction
    text = extract_text_from_bytes(pdf_bytes)

    # STEP 3: If digital text is too small → probably scanned
    if not text or len(text.strip()) < 50:
        print("PDF appears scanned, running OCR...")
        text = ocr_pdf_from_bytes(pdf_bytes)
        source = "OCR_FALLBACK"
    else:
        source = "TEXT_FALLBACK"

    text = normalize_text(text)
    data = parse_text_invoice(text)

    return {
        "source": source,
        "data": data,
        "raw_text": text
    }


def extract_text_from_bytes(pdf_bytes: bytes) -> str:
    import tempfile

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(pdf_bytes)
        tmp_path = tmp.name

    return extract_text(tmp_path)

def normalize_text(text: str) -> str:
    text = re.sub(r"\n+", "\n", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()