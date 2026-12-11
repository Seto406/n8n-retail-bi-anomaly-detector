## 🎥 Project Walkthrough & Live Demo

[![Automated Retail POS Anomaly Detection with n8n & Python FastAPI](https://img.youtube.com/vi/Z1QkWYoiZVE/maxresdefault.jpg)](https://youtu.be/Z1QkWYoiZVE)

> *Click the thumbnail above to watch the 2-minute walkthrough on YouTube (`https://youtu.be/Z1QkWYoiZVE`).*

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

### Node Breakdown

* **Manual Trigger (`When clicking ‘Execute workflow’`):** Initiates on-demand POS audits (swappable with a `Schedule Trigger` for automated daily runs).
* **HTTP Request (`HTTP Request`):** Sends a `GET` request to `http://127.0.0.1:8000/analyze` and ingests the structured JSON audit response.
* **Conditional Branching (`If`):** Evaluates `{{ $json.anomaly_count }} > 0` using strict numeric comparison so downstream notifications fire only when anomalies exist.
* **Payload Formatter (`Edit Fields`):** Maps dynamic expressions into clean alert fields (`alert_title`, `anomaly_count`, and `alert_summary`) for downstream messaging integrations.

---

## Verified Test Results

In local sandbox testing against retail POS records (`latest_date: 2026-11-29`, `total_revenue: 47,297.06`, `avg_margin_pct: 24.36%`), the pipeline detected **8 anomalies**, including an **18.36-percentage-point margin drop** in **Snacks & Dry Goods**:

| Date | Category | Transactions | Gross Revenue | COGS | Net Margin |
| --- | --- | --- | --- | --- | --- |
| `2026-11-28` | **Snacks & Dry Goods** | 95 | 16,874.94 | 15,862.45 | **6.00%** *(Outlier)* |
| `2026-11-17` | Frozen & Dairy | 29 | 5,246.96 | 4,125.73 | 21.37% |
| `2026-11-05` | Snacks & Dry Goods | 120 | 17,271.72 | 13,579.07 | 21.38% |
| `2026-11-27` | Beverages | 98 | 3,100.00 | 2,334.58 | 24.69% |

### Sample Formatted Output (`Edit Fields` Node)

```json
{
  "alert_title": "Retail BI Anomaly Alert",
  "anomaly_count": 8,
  "alert_summary": "Detected 8 anomalies on 2026-11-29 (revenue: 47297.06, avg margin: 24.36%)."
}

```

---

## Repository Structure

```text
n8n-retail-bi-anomaly-detector/
├── app.py                # FastAPI analytics service exposing GET /analyze
├── My workflow.json      # Exported n8n 4-node workflow blueprint
├── requirements.txt      # Python dependencies
├── .gitignore            # Excludes local venv, cache, and database files
└── README.md             # Project documentation

```

---

## Quick Start (Windows PowerShell)

### 1. Start the FastAPI Analytics Backend

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app:app --reload --port 8000

```

Verify the API is live at `http://127.0.0.1:8000/docs`.

### 2. Import & Run the n8n Workflow

1. Start n8n locally (`n8n start`) and open `http://localhost:5678`.
2. Create a new workflow, open the top-right **⋯** menu, and select **Import from File...** → choose `My workflow.json`.
3. Click **Execute workflow** to run the end-to-end anomaly check.

---

## Roadmap

* [ ] Add `assets/` screenshots of the green n8n execution canvas and `Edit Fields` output panel
* [ ] Connect a downstream notification node (Discord / Slack / Gmail) to the `Edit Fields` output
* [ ] Swap the manual trigger for a daily `Schedule Trigger`
* [ ] Containerize FastAPI and n8n with Docker Compose for cloud deployment

---

Built by **Seth Alvarez** • [GitHub](https://www.google.com/search?q=https://github.com/Seto406) • [Portfolio](https://www.behance.net/sethnisingh)

```

---

### 2. Create & Push `README.md` from PowerShell

Save the Markdown above as `README.md` in `C:\Users\sethn\retail-bi-agent` (or create it in VS Code / Notepad), then push it straight to GitHub:

```powershell
cd C:\Users\sethn\retail-bi-agent
git add README.md
git commit -m "Add project README with architecture, sample output, and setup guide"
git push

```

Once you push, refresh `[https://github.com/Seto406/n8n-retail-bi-anomaly-detector](https://github.com/Seto406/n8n-retail-bi-anomaly-detector)` and your repo front page will immediately look like a finished engineering case study. Do you want to add screenshots to an `assets/` folder next, or move on to building your next real-world workflow?
