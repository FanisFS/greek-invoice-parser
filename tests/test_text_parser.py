from app.services.text_invoice_parser import parse_text_invoice


def test_parse_basic_invoice():
    text = """
    ΤΠΥ-Ε002-024140
    07/02/2023
    ΑΦΜ: EL800863970
    ΑΦΜ 801332412
    ΚΑΘΑΡΗ ΑΞΙΑ 2,42
    ΑΞΙΑ ΦΠΑ 0,58
    ΣΥΝΟΛΙΚΗ ΑΞΙΑ 3,00
    """

    result = parse_text_invoice(text)

    assert result["invoice_number"] == "ΤΠΥ-Ε002-024140"
    assert result["net_amount"] == 2.42
    assert result["vat_amount"] == 0.58
    assert result["total_amount"] == 3.00
    assert result["issuer_vat"] == "800863970"