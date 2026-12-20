# Intelligent Lead Management System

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


## Author

Darius Mark Roy Caparro
