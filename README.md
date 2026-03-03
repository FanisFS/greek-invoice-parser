# Greek Invoice Parser

## Overview

Greek Invoice Parser is a production-oriented, fully dockerized,
asynchronous invoice processing system designed to extract structured
data from Greek invoices (PDF and image formats).

The system demonstrates clean architecture, async processing, service
separation, persistence, and external integration readiness.

It is built using:

-   FastAPI (API layer)
-   Celery (asynchronous processing)
-   PostgreSQL (persistence layer)
-   Redis (message broker)
-   MinIO (S3-compatible object storage)
-   Docker Compose (orchestration)

------------------------------------------------------------------------

# System Architecture

Client\
↓\
FastAPI (API Service)\
↓\
PostgreSQL (Invoice record created - status: pending)\
↓\
Redis (Task queue)\
↓\
Celery Worker\
↓\
OCR + Parsing Layer\
↓\
PostgreSQL (Update extracted fields & status)

------------------------------------------------------------------------

# Core Features

-   Upload invoice (PDF, JPEG, PNG, TIFF)
-   Automatic image-to-PDF conversion
-   Asynchronous background parsing
-   OCR-based text extraction
-   Structured field extraction
-   Invoice status tracking
-   Persistent storage of files and metadata
-   Designed for external integrations (AADE, OCR providers, LLMs)
-   Fully containerized
-   Automated test suite

------------------------------------------------------------------------

# Running the Project

## Build & Start

``` bash
docker compose up --build
```

Services exposed:

-   API: http://localhost:8000
-   MinIO Console: http://localhost:9001
-   PostgreSQL
-   Redis
-   Celery Worker

------------------------------------------------------------------------

# API Usage (cURL Examples)

## 1. Upload Invoice

``` bash
curl -X POST "http://localhost:8000/invoices"   -H "X-User-Email: test@example.com"   -F "file=@invoice.pdf"
```

Response:

``` json
{
  "message": "Invoice uploaded and processing started.",
  "invoice_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

------------------------------------------------------------------------

## 2. Check Invoice Status / Get Extracted Data

``` bash
curl -X GET "http://localhost:8000/invoices/{invoice_id}"
```

Example:

``` bash
curl -X GET "http://localhost:8000/invoices/123e4567-e89b-12d3-a456-426614174000"
```

Example Response:

``` json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "status": "completed",
  "invoice_number": "ΤΠΥ-Ε002-024140",
  "invoice_date": "07/02/2023",
  "issuer_vat": "800863970",
  "client_vat": "801332412",
  "net_amount": 2.42,
  "vat_amount": 0.58,
  "total_amount": 3.00,
}
```

Possible status values:

-   pending
-   processing
-   completed
-   failed

------------------------------------------------------------------------

# Persistence Strategy

## Database (PostgreSQL)

Stores:

-   Invoice metadata
-   Extracted structured fields
-   Uploading user identifier
-   Processing status
-   Timestamps

## Object Storage (MinIO)

Stores:

-   Original invoice documents
-   S3-compatible storage
-   Scalable and production-ready design

------------------------------------------------------------------------

# Asynchronous Processing Design

Invoice parsing is intentionally offloaded to a Celery worker in order
to:

-   Prevent API blocking
-   Allow heavy OCR operations
-   Enable retries and fault tolerance
-   Support horizontal scaling
-   Improve responsiveness and reliability

------------------------------------------------------------------------

# External Integration Design

The architecture allows easy integration with:

-   AADE VAT validation services
-   Third-party OCR APIs
-   LLM-based smart extraction
-   External document validation providers

The system separates parsing, storage, and business logic to enable
clean integrations.

------------------------------------------------------------------------

# Testing

Run tests in Docker:

``` bash
docker compose -f docker-compose.test.yml run --rm test
```

Test coverage includes:

-   API endpoint validation
-   Parsing logic
-   Database integration
-   Celery task mocking

------------------------------------------------------------------------

# Design Principles

-   Separation of concerns
-   Dependency injection for testability
-   Environment-based configuration
-   Containerized reproducibility
-   Async-first architecture
-   Production-oriented storage design

------------------------------------------------------------------------

# Author

Greek Invoice Parser\
FanisFS
