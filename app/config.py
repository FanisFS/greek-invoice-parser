FIELD_MAP = {
    "invoice_number": {"keys": ["ΜΑΡΚ", "Α/Α", "Αριθμός παραστατικού"], "type": "str"},
    "invoice_date": {"keys": ["Ημερομηνία Έκδοσης", "Ημερομηνία, ώρα"], "type": "date"},
    "issuer_vat": {"keys": ["ΑΦΜ εκδότη"], "type": "str"},
    "issuer_name": {"keys": ["Επωνυμία εκδότη", "Επωνυμία"], "type": "str"},
    "client_vat": {"keys": ["ΑΦΜ πελάτη", "ΑΦΜ λήπτη (σε τιμολόγιο)"], "type": "str"},
    "client_name": {"keys": ["Επωνυμία πελάτη"], "type": "str"},
    "total_amount": {"keys": ["Συνολική αξία", "Συνολικού ποσού"], "type": "float"},
    "net_amount": {"keys": ["Καθαρή αξία", "Καθαρή αξία Γ"], "type": "float"},
    "vat_amount": {"keys": ["ΦΠΑ", "ΦΠΑ Γ"], "type": "float"}
}