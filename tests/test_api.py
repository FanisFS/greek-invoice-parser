import io
from unittest.mock import patch

# Patch both Celery task and S3 upload
@patch("app.main.upload_file")  # mock S3
@patch("app.main.process_invoice.delay")  # mock Celery
def test_upload_invoice(mock_delay, mock_upload, client):
    # Create a fake PDF file in memory
    fake_pdf = io.BytesIO(b"%PDF-1.4 fake pdf content")

    response = client.post(
        "/invoices",
        files={"file": ("test.pdf", fake_pdf, "application/pdf")},
        headers={"uploaded-by": "test@example.com"}  # simulate user header
    )

    # Make sure the endpoint returned 200 OK
    assert response.status_code == 200

    # Ensure the Celery task was triggered
    mock_delay.assert_called_once()

    # Ensure the S3 upload was called
    mock_upload.assert_called_once()

    # Check response content
    data = response.json()
    assert "invoice_id" in data
    assert data["message"] == "Invoice uploaded and processing started."