
# System Health Monitor

A Python-based project that monitors disk space, folder size, and large files.

## Features

- Disk space monitoring
- Folder size calculation
- Find 5 largest files
- OK, WARN and FAIL status
- Coloured terminal output
- Save results in history.json
- Keep only the last 50 runs
- Failure summary using --summary

## Technologies Used

- Python
- OS Module
- Shutil Module
- JSON

## Project Structure

```text
System-Health-Monitor/
│
├── main.py
├── monitor.py
├── checks.py
├── config.py
├── config.json
├── history.json
└── README.md
```

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Run:

```bash
python3 main.py
```

## View Failure Summary

```bash
python3 main.py --summary
```

## Output

The project displays disk space, folder size, large files, and their health status.

## Author

Sneha Mali
