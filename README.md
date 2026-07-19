# HireFlow Lite

**Live API**: https://hireflow-lite-production-7069.up.railway.app/docs

A recruitment and applicant tracking API — manages job postings, candidates, and the full hiring pipeline from application to offer, with background email notifications at each stage.

## What This Solves

Every company that hires needs to track: which jobs are open, who applied, and where each candidate is in the pipeline (applied → shortlisted → interview → hired/rejected). This project implements that workflow as a clean, reusable API — the kind of system that sits behind internal hiring tools or careers pages.

## Features

- Job Management — create, update, close job postings; filter by status
- Candidate Management — candidate profiles with resume links, duplicate-email prevention
- Application Workflow — candidates apply to jobs, status moves through a defined pipeline (applied → shortlisted → interview → hired/rejected)
- Background Notifications — every new application and every status change triggers a background task (simulated email) without blocking the API response
- Job Stats — job detail endpoint returns live application count
- Data Integrity — prevents duplicate applications (same candidate applying twice to the same job)
- Tested — Pytest suite covering job CRUD, candidate creation, and the full application workflow

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Database | PostgreSQL + SQLAlchemy 2.0 |
| Background Tasks | FastAPI BackgroundTasks |
| Testing | Pytest + SQLite in-memory DB |

## Setup Instructions

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env
    uvicorn app.main:app --reload

API live at http://localhost:8000, docs at http://localhost:8000/docs.

A Dockerfile is also included for containerized deployment.

## Running Tests

    pytest -v

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/v1/jobs | Create a job posting |
| GET | /api/v1/jobs | List jobs (filterable by status) |
| GET | /api/v1/jobs/{id} | Get job details + application count |
| PATCH | /api/v1/jobs/{id} | Update a job |
| DELETE | /api/v1/jobs/{id} | Delete a job |
| POST | /api/v1/candidates | Register a candidate |
| GET | /api/v1/candidates | List candidates |
| GET | /api/v1/candidates/{id} | Get candidate details |
| POST | /api/v1/applications | Apply a candidate to a job |
| GET | /api/v1/applications/{id} | Get application + candidate details |
| GET | /api/v1/applications/by-job/{job_id} | List all applications for a job |
| PATCH | /api/v1/applications/{id}/status | Move application through the pipeline |

Full interactive docs at /docs.

## Design Notes

- Background tasks keep the API fast — sending a notification doesn't delay the response to the client; it's queued and processed after the response is sent.
- Duplicate application prevention happens at the business-logic layer, so the error message is meaningful to the API consumer.
- Job stats are computed on read, not stored redundantly, so they're always accurate.

## Possible Extensions

- Resume file upload (instead of just a link)
- Interview scheduling with calendar integration
- Recruiter authentication and role-based access (same pattern as the SecureAuth API project)
- Email templates via a real provider (SendGrid/SES) instead of simulated logging