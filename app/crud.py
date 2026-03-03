from sqlalchemy.orm import Session
from .models.invoice import Invoice, InvoiceStatus
from datetime import datetime
from typing import Dict, Any

# ------------------------
# CREATE
# ------------------------
def create_invoice(db: Session, file_key: str, uploaded_by: str | None = None) -> Invoice:
    invoice = Invoice(file_key=file_key, status=InvoiceStatus.PENDING, uploaded_by=uploaded_by)
    db.add(invoice)
    db.commit()
    db.refresh(invoice)  # get the generated id and timestamps
    return invoice


# ------------------------
# READ
# ------------------------
def get_invoice(db: Session, invoice_id: str) -> Invoice | None:
    return db.get(Invoice, invoice_id)


def get_invoices(db: Session, skip: int = 0, limit: int = 100) -> list[Invoice]:
    return db.query(Invoice).offset(skip).limit(limit).all()


# ------------------------
# UPDATE
# ------------------------
def update_invoice(db: Session, invoice: Invoice, updates: Dict[str, Any]) -> Invoice:
    for key, value in updates.items():
        setattr(invoice, key, value)
    invoice.updated_at = datetime.utcnow()  # always update timestamp
    db.commit()
    db.refresh(invoice)
    return invoice


# ------------------------
# DELETE
# ------------------------
def delete_invoice(db: Session, invoice: Invoice) -> None:
    db.delete(invoice)
    db.commit()