# Intelligent Lead Management System

<<<<<<< HEAD


An automated, API-driven lead management pipeline built with **n8n, Python, FastAPI, Google Sheets, and Discord**.



The system receives batches of leads through a secured webhook, validates and normalizes incoming records, detects duplicates, enriches lead information, calculates lead scores, classifies prospects, and stores the results. It also includes retry handling, failure logging, centralized error notifications, and a paginated API importer.



## Project Overview



Manual lead processing can be repetitive, inconsistent, and difficult to scale. This project demonstrates how workflow automation and API integrations can turn that process into a structured and reliable pipeline.



### Key Features



- Secured webhook intake using Header Authentication.

- Batch processing of incoming leads.

- Data validation, normalization, and alias handling.

- Duplicate detection within incoming batches and existing Google Sheets records.

- External API enrichment using REST Countries.

- Lead scoring through a custom FastAPI mock service.

- Automatic Hot, Warm, and Cold classification.

- Google Sheets integration for lead storage and rejected records.

- Retry handling and rate-limit control.

- Discord notifications and execution summaries.

- Centralized workflow error handling.

- Paginated API importer for synthetic test data.

- Reconciliation checks to identify processing-count mismatches.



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

| Cloudflare Tunnel | Secure HTTPS access to the local mock API |

| PowerShell | Local testing and API requests |



## System Architecture



```mermaid

flowchart TD

&#x20;   A\[Incoming Lead Batch] --> B\[Secured Webhook]

&#x20;   B --> C\[Unpack Leads]

&#x20;   C --> D\[Validate and Normalize]

&#x20;   D --> E\[Read Existing Leads]

&#x20;   E --> F\[Deduplicate]

&#x20;   F --> G{Route by Status}



&#x20;   G -->|Invalid or Duplicate| H\[Rejected Sheet]

&#x20;   G -->|New Lead| I\[Loop Over Items]



&#x20;   I --> J\[Country Enrichment]

&#x20;   J --> K\[Lead Scoring API]

&#x20;   K --> L{Scoring Result}



&#x20;   L -->|Failed| M\[Failed Rows]

&#x20;   L -->|Success| N\[Classify Lead]



&#x20;   N --> O\[Hot / Warm / Cold]

&#x20;   O --> P\[Google Sheets Leads]



&#x20;   H --> Q\[Join Outcomes]

&#x20;   M --> Q

&#x20;   P --> Q



&#x20;   Q --> R\[Build Summary]

&#x20;   R --> S\[Discord Notification]

&#x20;   R --> T\[Run Log]

&#x20;   R --> U\[Webhook Response]



&#x20;   V\[Error Trigger] --> W\[Central Error Handler]

&#x20;   W --> X\[Discord Alert and Error Log]

```



## Repository Structure



```text

Intelligent-Lead-Management-System/

│

├── workflows/

│   ├── lms-main-intake.json

│   ├── lms-sub-notify-and-log.json

│   ├── lms-error-handler.json

│   └── lms-importer.json

│

├── mock-api/

│   └── mock\_score\_api.py

│

├── test-data/

│   ├── generate\_leads.py

│   └── test\_leads\_100.json

│

├── screenshots/

│

├── docs/

│   └── test-report.md

│

├── .gitignore

└── README.md

```



## Workflow Components



### 1. Main Intake Workflow



Receives incoming lead batches through a secured POST webhook.



Processing includes:

- Unpacking batch records.

- Validating required fields.

- Normalizing names, emails, phone numbers, and country values.

- Detecting invalid records and duplicates.

- Routing new leads for enrichment and scoring.

- Saving successful records to Google Sheets.



### 2. Lead Enrichment and Scoring



The system enriches lead records using REST Countries and sends scoring requests to a custom FastAPI service.



The scoring service simulates:

- Successful scoring responses.

- Temporary service failures.

- Rate limiting.

- Permanent failures for designated test records.



Retry handling is configured for scoring requests.



### 3. Categorization and Storage



Successfully scored leads are classified using these thresholds:



| Score | Category |

|---|---|

| 70–100 | Hot |

| 40–69 | Warm |

| 0–39 | Cold |



Successful records are stored in the `Leads` sheet. Invalid, duplicate, and scoring-failed records are recorded in `Rejected`.



### 4. Notification and Logging



The reusable `SUB - Notify and Log` workflow handles notifications and logging.



It is called by the main workflow for run summaries and by the central error handler for unexpected failures.



### 5. Central Error Handler



The `LMS - Error Handler` workflow captures unexpected failures from workflows configured to use it.



It sends error notifications to Discord and records error details in Google Sheets.



### 6. Pagination Importer



The importer retrieves synthetic records from the Random User API using pagination, transforms them into the lead schema, and submits them to the main intake webhook.



## Setup and Configuration



### Prerequisites



- n8n Cloud account.

- Python 3.10 or later.

- Git and GitHub.

- Google Sheets account.

- Discord webhook.

- Cloudflare Tunnel.



### 1. Clone the Repository



```powershell

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd Intelligent-Lead-Management-System

```



### 2. Create a Python Virtual Environment



```powershell

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

```



### 3. Install Dependencies



```powershell

pip install fastapi uvicorn requests

```



### 4. Configure the Mock Scoring API



Set a scoring API key locally:



```powershell

$env:LMS\_SCORE\_API\_KEY = "YOUR\_NEW\_SECRET\_KEY"

```



Start the API:



```powershell

cd mock-api

..\\ .venv\\Scripts\\python.exe -m uvicorn mock\_score\_api:app --host 127.0.0.1 --port 8001

```



Replace the Python command above with the correct relative path if running from another directory. From the `mock-api` folder, the correct executable path is `..\\.venv\\Scripts\\python.exe`.



### 5. Expose the Local API



In a separate terminal:



```powershell

cloudflared tunnel --url http://127.0.0.1:8001

```



Use the generated HTTPS URL in the n8n `Score Lead` node, followed by `/score`.



### 6. Configure n8n



Import the workflow JSON files from `workflows/`.



Configure your own:

- Header Auth credentials.

- Google Sheets OAuth connection.

- Discord webhook connection.

- Mock scoring API URL and API key.

- Spreadsheet document and sheet names.

- Error workflow assignments.



Never commit real credentials or secret values.



## Testing



The project includes a 100-record synthetic test dataset.



Test scenarios include:



- Valid records.

- Missing and malformed email addresses.

- Missing company information.

- Duplicate records.

- Alternate field names.

- Temporary scoring API failures.

- Rate-limit responses.

- Permanent scoring failures.



### Expected Versus Actual Results



The initial dataset was designed with the following expected validation and deduplication outcomes:



| Metric | Expected |

|---|---:|

| Incoming records | 100 |

| Valid records before deduplication | 90 |

| Invalid records | 10 |

| Batch duplicates | 10 |

| New unique valid records | 80 |



The final saved and failed counts depend on the actual scoring execution and must be verified from the workflow results.



| Metric | Expected design outcome | Actual result |

|---|---|---|

| Records received | 100 | Pending full test |

| Invalid records | 10 | Pending full test |

| Batch duplicates | 10 | Pending full test |

| New unique leads | 80 | Pending full test |

| Successfully scored | Depends on API responses | Pending full test |

| Scoring failures | Depends on API responses | Pending full test |

| Reconciliation | All records accounted for | Pending full test |



See `docs/test-report.md` for detailed execution evidence.



## Engineering Design Decisions



1\. **Failures remain inside the processing loop.** Failed scoring responses are represented as data so the loop can continue processing subsequent leads.



2\. **Duplicates are marked instead of silently deleted.** This preserves a record of why each lead was rejected.



3\. **Reconciliation protects data integrity.** The summary checks that received records are accounted for by saved, duplicate, invalid, and failed outcomes.



4\. **Retries are limited to the scoring request.** Country enrichment is optional and should not prevent lead processing when unavailable.



5\. **A reusable notification workflow reduces duplication.** The same sub-workflow handles normal summaries and centralized error notifications.



6\. **Secrets are kept outside exported workflow definitions.** Credentials must be configured independently when importing the workflows.



## Limitations



- The scoring API is a mock service designed for testing reliability, not a production lead-scoring model.

- Random User API records are synthetic and are not actual business prospects.

- Google Sheets is suitable for this demonstration but may not be appropriate for high-volume production workloads.

- Cloudflare Quick Tunnels are temporary and should be replaced with a persistent, secured deployment for production.

- Lead scores are simulated and should not be interpreted as validated business predictions.



## Future Improvements



- Exponential backoff using `Retry-After`.

- Dead-letter replay for previously failed scoring requests.

- Fuzzy duplicate detection.

- Idempotent database writes.

- PostgreSQL or Supabase integration.

- Scheduled lead digest.

- Analytics dashboard for lead categories and sources.

- Production deployment of the scoring API.



## Project Status



The core workflow, API integration, failure logging, Discord notifications, and centralized error-handling components have been implemented and individually tested.



The complete 100-record end-to-end test and final reconciliation evidence should be added before marking the project fully validated.

=======
An automated lead management and qualification system built with **n8n, Google Sheets, Discord, and Python FastAPI**.

## Project Overview

The Intelligent Lead Management System automates the process of receiving, validating, cleaning, deduplicating, enriching, scoring, and categorizing business leads.

The system is designed to improve lead processing efficiency, reduce manual work, and provide reliable execution tracking.

## Objectives

- Receive multiple leads through a webhook.
- Validate and normalize incoming lead data.
- Detect duplicate records.
- Enrich leads using external APIs.
- Calculate lead scores.
- Categorize leads as Hot, Warm, or Cold.
- Store processed leads in Google Sheets.
- Send execution summaries through Discord.
- Record rejected records and workflow failures.
- Verify actual successful-record counts through reconciliation.

## Technology Stack

| Technology | Purpose |
|---|---|
| n8n Cloud | Workflow automation |
| Google Sheets | Lead database and execution logs |
| Discord | Automated notifications |
| Python | API development |
| FastAPI | Mock lead scoring API |
| REST APIs | External data enrichment |
| GitHub | Version control and documentation |

## System Architecture

Webhook Intake → Validation → Normalization → Deduplication → API Enrichment → Lead Scoring → Categorization → Google Sheets → Discord Notification.

## Project Status

Currently in Phase 1: Environment and Accounts Setup.

## Planned Deliverables

- Process 100 test leads in one execution.
- Detect duplicates within a batch and against existing records.
- Reject invalid lead records with documented reasons.
- Recover from temporary API failures.
- Generate Hot, Warm, and Cold lead classifications.
- Reconcile actual successful records.
- Provide execution summaries and error logs.

## Security

API keys, webhook URLs, OAuth credentials, and other sensitive information must never be committed to this repository.

## Expected Test Results

The test dataset contains 100 records with known defects and expected processing outcomes.

| Run | Saved | Duplicates | Invalid | Failed | Total |
|---|---:|---:|---:|---:|---:|
| Run 1 (fresh database) | 78 | 10 | 10 | 2 | 100 |
| Run 2 (same dataset) | 0 | 88 | 10 | 2 | 100 |

### Test Scenarios

**Run 1: Fresh Database**
- Save 78 unique valid leads.
- Detect 10 duplicate records.
- Reject 10 invalid records.
- Log 2 permanent scoring API failures.

**Run 2: Idempotency Test**
- Save 0 new leads.
- Detect all 88 previously processed valid records as duplicates.
- Reject the same 10 invalid records.
- Log the same 2 permanent scoring API failures.

### Important Testing Conditions

These expected results assume:
- A fresh Google Sheets database for Run 1.
- Duplicate detection works within the current batch and against previously saved records.
- Temporary 503 and 429 responses are retried successfully.
- Permanent failures from `always-fail.test` are recorded.
- Invalid records are rejected before scoring.

The purpose of Run 2 is to prove that processing the same dataset twice does not create duplicate saved records.
>>>>>>> origin/main


## Author

<<<<<<< HEAD


**Darius Mark Roy Caparro**



AI Workflow Automation Engineer | AI Engineering | Python | FastAPI | n8n | API Integrations | AI Agents
=======
Darius Mark Roy Caparro
>>>>>>> origin/main
