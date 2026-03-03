import os
from celery import Celery
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from .db import SessionLocal
from app.models.invoice import Invoice, InvoiceStatus
from .storage import download_file
from .services.parsing_service import parse_invoice

REDIS_URL = os.getenv("REDIS_URL")

celery = Celery(
    "invoice_worker",
    broker=REDIS_URL,
)

celery.conf.update(
    task_acks_late=True,  # safer processing
    worker_prefetch_multiplier=1,
)


@celery.task(bind=True, max_retries=3, default_retry_delay=5)
def process_invoice(self, invoice_id: str):
    db: Session = SessionLocal()

    try:
        invoice: Invoice | None = db.get(Invoice, invoice_id)

        if not invoice:
            print(f"Invoice {invoice_id} not found")
            return

        # 🔹 Idempotency guard
        if invoice.status == InvoiceStatus.COMPLETED:
            print(f"Invoice {invoice_id} already processed")
            return

        # 🔹 Update status to PROCESSING
        invoice.status = InvoiceStatus.PROCESSING
        db.commit()

        # 🔹 Download file from MinIO
        file_bytes = download_file(invoice.file_key)

        # 🔹 Parse invoice
        result = parse_invoice(file_bytes)

        data = result["data"]
        
        invoice.invoice_number = data.get("invoice_number")
        invoice.invoice_date = data.get("invoice_date")
        
        invoice.issuer_name = data.get("issuer_name")
        invoice.client_name = data.get("client_name")
        invoice.issuer_vat = data.get("issuer_vat")
        invoice.client_vat = data.get("client_vat")
        
        invoice.net_amount = data.get("net_amount")
        invoice.vat_amount = data.get("vat_amount")


        invoice.status = InvoiceStatus.COMPLETED
        db.commit()

        print(f"Invoice {invoice_id} processed successfully")

    except SQLAlchemyError as db_error:
        db.rollback()
        print(f"Database error: {db_error}")
        raise self.retry(exc=db_error)

    except Exception as e:
        db.rollback()

        if invoice:
            invoice.status = InvoiceStatus.FAILED
            db.commit()

        print(f"Processing failed for {invoice_id}: {e}")
        raise self.retry(exc=e)

    finally:
        db.close()