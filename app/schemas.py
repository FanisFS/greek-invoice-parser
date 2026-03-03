from app.models.invoice import Invoice

def invoice_to_response(invoice: Invoice) -> dict:
    return {
        "id": str(invoice.id),
        "uploaded_by": invoice.uploaded_by,
        "status": invoice.status.value,
        "invoice": {
            "number": invoice.invoice_number,
            "date": invoice.invoice_date.isoformat() if invoice.invoice_date else None,
            "issuer": {
                "name": invoice.issuer_name,
                "vat": invoice.issuer_vat
            },
            "client": {
                "name": invoice.client_name,
                "vat": invoice.client_vat
            },
            "amounts": {
                "net": invoice.net_amount,
                "vat": invoice.vat_amount,
                "total": (invoice.net_amount or 0) + (invoice.vat_amount or 0)
            }
        }
    }