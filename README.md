
# System Health Monitor

A Python-based system monitoring tool that checks disk space, folder size, large files and website availability. It also generates reports and sends email alerts when a website is down.

## Features

- Disk space monitoring
- Folder size monitoring
- Top 5 largest files detection
- Human-readable file sizes
- File extension summary
- OK, WARN and FAIL status
- Website uptime monitoring
- Website response time measurement
- Website status code detection
- Automatic email alerts
- CSV uptime reports
- JSON history tracking
- Failure summary
- Average response time and uptime percentage
- Configuration using JSON

## Technologies Used

- Python
- OOP (Object-Oriented Programming)
- JSON
- CSV
- Requests
- SMTP (Email Notifications)

## Project Structure

```text
system-health-monitor/
│
├── main.py
├── monitor.py
├── checks.py
├── config.py
├── config.json
├── website_check.py
├── email_alert.py
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/snehavinodmali/system-health-monitor.git
```

2. Open the project folder:

```bash
cd system-health-monitor
```

3. Install dependencies:

```bash
pip install requests
```

## Run the Project

```bash
python main.py
```

Run failure summary:

```bash
python main.py --summary
```

Run website uptime summary:

```bash
python main.py --uptime
```

## Email Configuration

Set the following environment variables before running the project:

- SENDER_EMAIL
- RECEIVER_EMAIL
- EMAIL_APP_PASSWORD

Never share or upload your Gmail App Password.

## Reports

The project generates:

- `history.json` – Stores monitoring history.
- `uptime.csv` – Stores website uptime records.
- `health_log.txt` – Stores system health summaries.

## Author

Sneha Mali

## Project Goal

To build a simple and useful Python-based monitoring tool that helps track system health and website availability automatically.