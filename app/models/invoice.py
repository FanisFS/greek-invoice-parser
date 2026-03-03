import uuid
from sqlalchemy import Column, String, Float, DateTime, Enum
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from app.db import Base
import enum



class InvoiceStatus(str, enum.Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    file_key = Column(String, nullable=False)
    status = Column(Enum(InvoiceStatus), default=InvoiceStatus.PENDING)
    uploaded_by = Column(String, nullable=True)

    invoice_number = Column(String)
    invoice_date = Column(DateTime)
    updated_at = Column(DateTime, default=datetime.utcnow)

    issuer_name = Column(String)
    client_name = Column(String)
    
    issuer_vat = Column(String)
    client_vat = Column(String)
    
    net_amount = Column(Float)
    vat_amount = Column(Float)