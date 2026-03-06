# Python Log Analyzer

A Python-based log analysis tool that scans server log files to detect errors, warnings, and critical events.  
The tool uses regular expressions to identify important log entries and generates a summarized report to assist with debugging and system monitoring.

## Features

- Analyze server log files automatically
- Detect ERROR, WARNING, and CRITICAL log events
- Regex-based log pattern matching
- Generate summarized analysis report
- Helps identify system issues quickly

## Technologies Used

- Python
- Regular Expressions (re module)
- File Processing

## Project Structure

python-log-analyzer
│
├── log_analyzer.py
├── sample.log
├── report.txt
└── README.md

## Installation

1. Clone the repository

git clone https://github.com/yourusername/python-log-analyzer.git

2. Navigate to the project folder

cd python-log-analyzer

3. Run the program

python log_analyzer.py

## Example Log File

2026-03-06 10:00:12 INFO Server started  
2026-03-06 10:02:45 WARNING Disk space low  
2026-03-06 10:05:30 ERROR Database connection failed  
2026-03-06 10:12:55 CRITICAL System crash detected  

## Output

The script generates a report file containing:

- Total number of errors
- Total warnings detected
- Critical system events
- Detailed log entries for troubleshooting

## Use Case

This tool helps system administrators and security analysts quickly identify important events in large log files and assists with debugging and monitoring system health.