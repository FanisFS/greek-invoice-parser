import re
from datetime import datetime


def parse_text_invoice(text: str) -> dict:
    """
    Extract structured invoice fields from raw OCR or PDF text.
    """

    def extract_invoice_number():
        patterns = [
            r"ΤΠΥ[-\w\d]+",
            r"Invoice No[:\s]*([A-Z0-9\-]+)",
            r"Αρ\.?\s*τιμολογίου[:\s]*([A-Z0-9\-]+)"
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0)
        return None

    def extract_date():
        match = re.search(r"\d{2}/\d{2}/\d{4}", text)
        if match:
            try:
                return datetime.strptime(match.group(0), "%d/%m/%Y")
            except ValueError:
                return None
        return None

    def extract_vats():
        matches = re.findall(r"(?:EL)?(\d{9})", text)
        if len(matches) >= 2:
            return matches[0], matches[1]
        elif len(matches) == 1:
            return matches[0], None
        return None, None

    def extract_amount(label):
        pattern = rf"(?:{label}).*?([\d]+[.,]\d+)"
        match = re.search(pattern, text, re.IGNORECASE)
    
        if not match:
            return None
    
        number_str = match.group(1)
    
        if not number_str:
            return None
    
        number_str = number_str.replace(",", ".")
    
        try:
            return float(number_str)
        except ValueError:
            return None

    issuer_vat, client_vat = extract_vats()

    return {
            "invoice_number": extract_invoice_number(),
            "invoice_date": extract_date(),
            "issuer_vat": issuer_vat,
            "client_vat": client_vat,
            "net_amount": extract_amount("ΚΑΘΑΡΗ ΑΞΙΑ"),
            "vat_amount": extract_amount("ΑΞΙΑ ΦΠΑ"),
            "total_amount": extract_amount("ΣΥΝΟΛΙΚΗ ΑΞΙΑ"),
        }