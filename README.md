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

## Author

Darius Mark Roy Caparro
