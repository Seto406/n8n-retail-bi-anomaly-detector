# Retail BI & POS Anomaly Detection Pipeline

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![n8n](https://img.shields.io/badge/n8n-Workflow_Automation-EA4B71?logo=n8n&logoColor=white)](https://n8n.io/)

A local-first business intelligence automation pipeline that evaluates retail Point-of-Sale (POS) performance via a **Python FastAPI** analytics service and orchestrates conditional anomaly alerting in **n8n**.

---

## Business Problem & Solution

Retail store operators often discover margin compression, abnormal transaction spikes, or category-level shrinkage only during manual end-of-month spreadsheet reconciliations. 

This pipeline automates daily POS health audits:
1. **Analytics Engine (`app.py`):** Computes category-level revenue, Cost of Goods Sold (COGS), transaction counts, and net margin percentages, flagging statistical outliers.
2. **Orchestration Layer (`My workflow.json`):** Polls the `/analyze` endpoint in **n8n**, routes the payload through conditional branching (`IF` node), and formats a structured, human-readable alert ready for Slack, Discord, or email delivery.

---

## Architecture & Workflow

```text
┌────────────────────────────────────┐
│  When clicking ‘Execute workflow’  │  (Manual / Schedule Trigger)
└─────────────────┬──────────────────┘
                  ▼
┌────────────────────────────────────┐
│            HTTP Request            │  GET [http://127.0.0.1:8000/analyze](http://127.0.0.1:8000/analyze)
└─────────────────┬──────────────────┘
                  ▼
┌────────────────────────────────────┐
│                 If                 │  Condition: {{ $json.anomaly_count }} > 0
└────────┬──────────────────┬────────┘
      (true)             (false)
         ▼                  ▼
┌──────────────────┐   [No Alert Needed]
│   Edit Fields    │
└──────────────────┘
  • alert_title
  • anomaly_count
  • alert_summary
