# 🧠 AI Security Log Normalizer (SIEM‑Ready)

A modular Python system for normalizing heterogeneous security logs into a unified schema compatible with **Elastic Common Schema (ECS)** and **Open Cybersecurity Schema Framework (OCSF)**.  
This project demonstrates secure log ingestion, schema mapping, and normalization for enterprise‑grade AI Security pipelines.

---

## 🚀 Overview
Modern security environments generate logs from multiple sources — CloudTrail, Syslog, NetFlow, Windows Event Logs, and custom JSON feeds.  
This project unifies those formats into a single normalized schema, enabling consistent analysis, anomaly detection, and SIEM ingestion.

---

## 🔍 Features
- Multi‑source log ingestion (CloudTrail, Syslog, NetFlow, Windows Event Logs, Custom JSON)
- ECS/OCSF‑based normalization layer
- Modular parser architecture
- JSON output for downstream AI Security pipelines
- Extensible design for new log types
- Lightweight, dependency‑free core

---

## 🧩 Architecture Overview

```text
+-----------------------+
|   Raw Log Sources     |
|-----------------------|
| CloudTrail            |
| Syslog                |
| NetFlow               |
| Windows Event Logs    |
| Custom JSON Logs      |
+-----------+-----------+
            |
            v
+-----------------------+
|   Source Parsers      |
| cloudtrail_parser.py  |
| syslog_parser.py      |
| netflow_parser.py     |
| windows_parser.py     |
| custom_parser.py      |
+-----------+-----------+
            |
            v
+-----------------------+
|   Normalization Layer |
| normalizer.py         |
| ECS / OCSF mapping    |
+-----------+-----------+
            |
            v
+-----------------------+
|   Unified Schema      |
| normalized_output.json|
+-----------+-----------+
            |
            v
+-----------------------+
|   Output Pipelines    |
| save to file / API    |
| forward to SIEM       |
+-----------------------+

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/Mike-Lou/ai-log-normalizer.git
cd ai-log-normalizer
2. Create a virtual environment
bash
python -m venv .venv
.\.venv\Scripts\activate
3. Install dependencies
bash
pip install -r requirements.txt
🧠 Example Usage
Run the pipeline
bash
python pipeline.py
Output
Code
Normalization complete.
Example code
python
from parsers.cloudtrail_parser import parse_cloudtrail
from normalizer import normalize_event
import json

def run_pipeline():
    raw_events = parse_cloudtrail("sample_logs/cloudtrail.json")
    normalized = [normalize_event(e) for e in raw_events]

    with open("normalized_output.json", "w") as f:
        json.dump(normalized, f, indent=2)

    print("Normalization complete.")
📁 Project Structure
Code
ai-log-normalizer/
│
├── parsers/
│   ├── __init__.py
│   ├── cloudtrail_parser.py
│   ├── syslog_parser.py
│   ├── netflow_parser.py
│   ├── windows_parser.py
│   └── custom_parser.py
│
├── schemas/
│   ├── ecs_schema.json
│   └── ocsf_schema.json
│
├── normalizer.py
├── pipeline.py
├── main.py
│
├── sample_logs/
│   ├── cloudtrail.json
│   ├── syslog.txt
│   ├── netflow.csv
│   ├── windows.json
│   └── custom.json
│
├── normalized_output.json
│
├── requirements.txt
└── README.md
🧩 Extending the System
To add a new log source:

Create newsource_parser.py in the parsers/ folder.

Implement a parse_newsource(path) function returning a list of event dictionaries.

Add mapping rules in normalizer.py.

Update pipeline.py to include the new parser.

Test normalization with sample logs.

🧭 Roadmap
Add ECS/OCSF schema validation

Add FastAPI microservice for real‑time normalization

Integrate with AI Threat Detection Pipeline (Project 1)

Add Kafka ingestion for streaming logs

Add dashboard visualization (Streamlit)

👤 Author
Mikhail Loutsenko  
Principal Software Engineer — AI Security & Risk Analytics
Glen Cove, NY
Repository: github.com/Mike-Lou/ai-log-normalizer


