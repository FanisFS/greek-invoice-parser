from pdf2image import convert_from_bytes
from pyzbar.pyzbar import decode


def extract_qr_from_pdf(pdf_bytes: bytes) -> str | None:
    pages = convert_from_bytes(pdf_bytes)

    for page in pages:
        decoded_objects = decode(page)
        for obj in decoded_objects:
            return obj.data.decode("utf-8")

    return None