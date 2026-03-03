from fastapi import FastAPI, UploadFile, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from .db import SessionLocal
from .crud import create_invoice, get_invoice
from .tasks import process_invoice
from .storage import create_bucket_if_not_exists, upload_file
from .schemas import invoice_to_response
from .utils.file_utils import image_to_pdf_bytes
import uuid

app = FastAPI()

@app.on_event("startup")
def startup_event():
    create_bucket_if_not_exists()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/invoices")
async def upload_invoice(file: UploadFile, db: Session = Depends(get_db), uploaded_by: str | None = Header(default=None)):
    # Read the file into memory
    file_bytes = await file.read()

    # Convert to PDF if needed
    if file.content_type in ("image/jpeg", "image/png", "image/tiff"):
        pdf_bytes = image_to_pdf_bytes(file_bytes)
        file_ext = "pdf"
    elif file.content_type == "application/pdf":
        pdf_bytes = file_bytes
        file_ext = "pdf"
    else:
        raise HTTPException(status_code=400, detail="Unsupported file type. Use JPEG, PNG, TIFF, or PDF.")
    
    # Generate unique key for S3 and Upload
    file_key = f"{uuid.uuid4()}_{file.filename.rsplit('.',1)[0]}.{file_ext}"
    try:
        upload_file(pdf_bytes, file_key)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to upload to storage: {e}")
    
    # Create invoice record in DB
    try:
        invoice = create_invoice(db, file_key=file_key, uploaded_by=uploaded_by)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save invoice: {e}")

    # Trigger Celery worker with only the invoice ID
    process_invoice.delay(str(invoice.id))

    return {"message": "Invoice uploaded and processing started.", "invoice_id": str(invoice.id)}


@app.get("/invoices/{invoice_id}")
def read_invoice(invoice_id: str, db: Session = Depends(get_db)):
    invoice = get_invoice(db, invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice_to_response(invoice)

@app.get("/health")
def health():
    return {"status": "ok"}