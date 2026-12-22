# Intelligent Lead Management System

An automated, API-driven lead management pipeline built with **n8n, Python, FastAPI, Google Sheets, and Discord**.

The system receives batches of leads through a secured webhook, validates and normalizes them, detects duplicates, enriches and scores each lead, classifies prospects, and stores the results. It also includes retry handling, failure logging, centralized error notifications, and a paginated API importer.

## Table of Contents

- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Repository Structure](#repository-structure)
- [Workflow Components](#workflow-components)
- [Setup and Configuration](#setup-and-configuration)
- [Testing](#testing)
- [Engineering Design Decisions](#engineering-design-decisions)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Project Status](#project-status)
- [Author](#author)

## Key Features

- Secured webhook intake using Header Authentication
- Batch processing of incoming leads
- Data validation, normalization, and alias handling
- Duplicate detection within a batch and against existing Google Sheets records
- External enrichment using REST Countries
- Lead scoring through a custom FastAPI mock service
- Automatic Hot, Warm, and Cold classification
- Google Sheets storage for leads and rejected records
- Retry handling and rate-limit control
- Discord notifications and execution summaries
- Centralized workflow error handling
- Paginated importer for synthetic test data
- Reconciliation checks to catch processing-count mismatches

## Technology Stack

| Technology | Purpose |
|---|---|
| n8n Cloud | Workflow orchestration and automation |
| Python | Mock API and test data generation |
| FastAPI | Lead scoring API |
| Google Sheets | Lead database and failure logs |
| Discord | Notifications and monitoring |
| REST Countries API | Country and regional enrichment |
| Random User API | Synthetic lead generation |
| Cloudflare Tunnel | HTTPS access to the local mock API |
| PowerShell | Local testing and API requests |

## System Architecture

```mermaid
flowchart TD
    A[Incoming Lead Batch] --> B[Secured Webhook]
    B --> C[Unpack Leads]
    C --> D[Validate and Normalize]
    D --> E[Read Existing Leads]
    E --> F[Deduplicate]
    F --> G{Route by Status}

    G -->|Invalid or Duplicate| H[Rejected Sheet]
    G -->|New Lead| I[Loop Over Items]

    I --> J[Country Enrichment]
    J --> K[Lead Scoring API]
    K --> L{Scoring Result}

    L -->|Failed| M[Failed Rows]
    L -->|Success| N[Classify Lead]

    N --> O[Hot / Warm / Cold]
    O --> P[Google Sheets Leads]

    H --> Q[Join Outcomes]
    M --> Q
    P --> Q

    Q --> R[Build Summary]
    R --> S[Discord Notification]
    R --> T[Run Log]
    R --> U[Webhook Response]

    V[Error Trigger] --> W[Central Error Handler]
    W --> X[Discord Alert and Error Log]
```

## Repository Structure

```text
Intelligent-Lead-Management-System/
├── workflows/
│   ├── lms-main-intake.json
│   ├── lms-sub-notify-and-log.json
│   ├── lms-error-handler.json
│   └── lms-importer.json
├── mock-api/
│   └── mock_score_api.py
├── test-data/
│   ├── generate_leads.py
│   └── test_leads_100.json
├── screenshots/
├── docs/
│   └── test-report.md
├── .gitignore
└── README.md
```

## Workflow Components

### 1. Main Intake

Receives lead batches through a secured POST webhook, then:

- Unpacks batch records
- Validates required fields
- Normalizes names, emails, phone numbers, and countries
- Detects invalid records and duplicates
- Routes new leads to enrichment and scoring
- Saves successful records to Google Sheets

### 2. Enrichment and Scoring

Lead records are enriched using REST Countries and scored by a custom FastAPI service. The service simulates:

- Successful scoring responses
- Temporary service failures
- Rate limiting
- Permanent failures for designated test records

Retry handling is configured for scoring requests.

### 3. Categorization and Storage

| Score | Category |
|---|---|
| 70–100 | Hot |
| 40–69 | Warm |
| 0–39 | Cold |

Successful records are stored in the `Leads` sheet. Invalid, duplicate, and scoring-failed records go to `Rejected`.

### 4. Notification and Logging

The reusable `SUB - Notify and Log` workflow is called by the main workflow for run summaries and by the error handler for unexpected failures.

### 5. Central Error Handler

`LMS - Error Handler` captures unexpected failures from workflows configured to use it, sends a Discord alert, and logs the details to Google Sheets.

### 6. Pagination Importer

Retrieves synthetic records from the Random User API page by page, maps them to the lead schema, and submits them to the main intake webhook.

## Setup and Configuration

### Prerequisites

- n8n Cloud account
- Python 3.10 or later
- Git and GitHub
- Google Sheets account
- Discord webhook
- Cloudflare Tunnel

### 1. Clone the Repository

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
cd Intelligent-Lead-Management-System
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install fastapi uvicorn requests
```

### 4. Start the Mock Scoring API

```powershell
$env:LMS_SCORE_API_KEY = "YOUR_NEW_SECRET_KEY"
cd mock-api
python -m uvicorn mock_score_api:app --host 127.0.0.1 --port 8001
```

### 5. Expose the Local API

In a separate terminal:

```powershell
cloudflared tunnel --url http://127.0.0.1:8001
```

Use the generated HTTPS URL, followed by `/score`, in the n8n `Score Lead` node.

### 6. Configure n8n

Import the JSON files from `workflows/`, then configure your own:

- Header Auth credentials
- Google Sheets OAuth connection
- Discord webhook connection
- Scoring API URL and key
- Spreadsheet document and sheet names
- Error workflow assignments

> **Security:** Never commit API keys, webhook URLs, OAuth credentials, or other secrets.

## Testing

The project includes a 100-record synthetic dataset covering:

- Valid records
- Missing and malformed email addresses
- Missing company information
- Duplicate records
- Alternate field names
- Temporary scoring API failures
- Rate-limit responses
- Permanent scoring failures

### Expected Results

| Run | Saved | Duplicates | Invalid | Failed | Total |
|---|---:|---:|---:|---:|---:|
| Run 1 (fresh database) | 78 | 10 | 10 | 2 | 100 |
| Run 2 (same dataset) | 0 | 88 | 10 | 2 | 100 |

Run 2 is an idempotency test: processing the same dataset again must not create duplicate saved records.

These results assume that:

- Run 1 starts with an empty Google Sheets database.
- Duplicates are checked within the batch and against saved records.
- Temporary 503 and 429 responses succeed on retry.
- Permanent failures from `always-fail.test` are logged.
- Invalid records are rejected before scoring.

**Actual results:** Pending full test. See `docs/test-report.md` for execution evidence.

## Engineering Design Decisions

1. **Failures stay inside the loop.** Failed scoring responses are handled as data, so later leads still get processed.
2. **Duplicates are marked, not silently deleted.** This keeps a record of why each lead was rejected.
3. **Reconciliation protects data integrity.** Every received record must be counted as saved, duplicate, invalid, or failed.
4. **Retries apply only to scoring.** Country enrichment is optional and should not block processing.
5. **Notifications are reusable.** One sub-workflow handles both run summaries and error alerts.
6. **Secrets stay out of exported workflows.** Credentials are configured separately after import.

## Limitations

- The scoring API is a mock for reliability testing, not a production model.
- Random User API records are synthetic, not real prospects.
- Google Sheets may not suit high-volume production workloads.
- Cloudflare Quick Tunnels are temporary. Production needs a persistent, secured deployment.
- Lead scores are simulated and are not validated business predictions.

## Future Improvements

- Exponential backoff using `Retry-After`
- Replay of failed scoring requests (dead-letter queue)
- Fuzzy duplicate detection
- Idempotent database writes
- PostgreSQL or Supabase integration
- Scheduled lead digest
- Analytics dashboard for lead categories and sources
- Production deployment of the scoring API

## Project Status

The core workflow, API integration, failure logging, Discord notifications, and error handling have been implemented and individually tested. The 100-record end-to-end test and reconciliation evidence are still pending.

## Author

**Darius Mark Roy Caparro**

AI Workflow Automation Engineer | AI Engineering | Python | FastAPI | n8n | API Integrations | AI Agents
