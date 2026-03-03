from PIL import Image
import io


def image_to_pdf_bytes(image_bytes: bytes) -> bytes:
    """
    Convert an image (JPEG, PNG, etc.) to PDF in memory.
    Returns PDF as bytes.
    """
    with Image.open(io.BytesIO(image_bytes)) as img:
        # Ensure image is in RGB mode
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        pdf_bytes_io = io.BytesIO()
        img.save(pdf_bytes_io, format="PDF")
        pdf_bytes_io.seek(0)
        return pdf_bytes_io.read()
