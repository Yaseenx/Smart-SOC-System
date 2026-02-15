# SOC-Lite

SOC-Lite is a lightweight, modular cybersecurity project that simulates core *Security Operations Center (SOC)* functionality. It ingests server logs, detects malicious behavior, generates alerts, and stores forensic data using Python and MySQL.
This project was built as a hands-on exploration of log analysis, intrusion detection, and SOC-style system design.

---

## Features

- Apache-style log ingestion and parsing
- Rule-based brute-force login detection
- Alert severity classification
- Persistent storage of logs and alerts (MySQL)
- Modular, SOC-inspired architecture
- Clean separation of parsing, detection, alerting, and storage

---

## Architecture
Log File
↓
log_parser.py
↓
detectors.py
↓
alert_engine.py
↓
database.py
Each of these components can be individually tested and is loosely coupled.

---
## Tech Stack
- Python 3.12
- MySQL
- Regex-based log parsing
- Rule-based intrusion detection
- Windows 11 + VS Code

---
## Project structure
soc-lite/
├── src/
├── tests/
├── data/
├── schema.sql
├── requirements.txt
└── README.md

---
## How to run
1. Create the database schema:
```sql
source schema.sql;
2. pip install -r requirements.txt
3. cd src
python main.py

---
done by yaseen

