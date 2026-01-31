# 📊 Ads Diagnostic API

A lightweight, production-style Ads Diagnostics Service that analyzes Google-Ads–like campaign metrics and returns actionable insights and recommendations via a REST API.

Built to simulate how large-scale ad platforms (e.g. Google gTech) diagnose campaign performance and guide advertisers toward better ROI.

## 🚀 Features

- Diagnose ad campaign issues using key metrics (CTR, CPC, Conversion Rate)

- Assign severity levels to detected issues

- Generate actionable recommendations

- RESTful API built with FastAPI

- Interactive API documentation via Swagger UI

- Schema validation using Pydantic

- Clean, modular codebase

## 🧠 Problem This Solves

Advertisers often struggle to understand why campaigns underperform.

This service:

- Automatically identifies common performance bottlenecks

- Explains issues in structured form

- Suggests best-practice optimizations

It mirrors how diagnostic tooling works inside real ad-tech platforms.

🏗️ Architecture Overview
```mermaid
flowchart TD
    A[Client / Swagger UI / API Consumer] -->|POST /diagnose| B[FastAPI Application]

    B --> C[Pydantic Input Validation]
    C --> D[Diagnostics Engine]

    D --> E[Rule-based Issue Detection]
    E --> F[Severity Classification]

    F --> G[Recommendation Engine]
    G --> H[Structured JSON Response]

    B --> I[Health Check Endpoint]
```

## 🧩 Core Components
### 1. API Layer (api.py)

- Exposes /diagnose POST endpoint

- Handles request/response lifecycle

- Ensures schema validation and error handling

### 2. Diagnostics Engine (diagnostics.py)

- Evaluates campaign metrics

- Detects issues such as:

    - Low CTR

    - High CPC

    - Low Conversion Rate

- Assigns severity levels (Low / Medium / High)

### 3. Recommendation Engine (recommendations.py)

- Maps detected issues to optimization suggestions

- Produces actionable, human-readable guidance

### 4. Data Loader (load_data.py)

- Supports CSV-based batch diagnostics

- Enables offline analysis and testing
📥 Example Request
```bash
{
  "campaign_id": 101,
  "ctr": 0.8,
  "cpc": 60,
  "conversion_rate": 1.5
}
```
📤 Example Response
```bash
{
  "campaign_id": 101,
  "issues": [
    { "issue": "Low CTR", "severity": "Medium" },
    { "issue": "High CPC", "severity": "Medium" }
  ],
  "recommendations": [
    "Improve ad creatives and headlines",
    "Refine keyword targeting or bidding strategy"
  ]
}
```
## 🛠️ Tech Stack

- Python 3.10+

- FastAPI

- Pydantic

- Uvicorn

- Pandas

- Swagger / OpenAPI

## ▶️ How to Run Locally
### 1. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate
   # Windows: 
   venv\Scripts\activate
```
### 2. Install dependencies
```bash
pip install -r requirements.txt
```
### 3. Start API server
```bash
uvicorn src.api:app --reload
```

### 4. Open Swagger UI
```bash
http://127.0.0.1:8000/docs
```

## 📈 Future Enhancements

- Batch campaign diagnostics

- Confidence scores per issue

- Rule-based + ML-based hybrid diagnostics

- Campaign-level explainability

- Simple frontend dashboard

## 🎯 Why This Project Matters

This project demonstrates:

- Ads domain understanding (CTR, CPC, CVR)

- API design & schema validation

- Diagnostic thinking & system design

- Production-style engineering practices

It closely aligns with Google gTech / Ads Solutions engineering workflows.

## 👤 Author

Syed Daanyal Pasha
B.Tech Computer Science Engineering (2026)
🔗 GitHub: https://github.com/daanyal-23