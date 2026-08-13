# Failed Login Analyzer

A Python security log analysis tool that parses login data, detects suspicious authentication activity, and generates a summary report.

## What it does

- Reads login records from a CSV file (date, time, username, status, IP address)
- Counts total successful and failed login attempts
- Tracks failed login attempts by username and by IP address
- Identifies the most-targeted user account and the most active offending IP address
- Flags accounts or IP addresses that exceed a configurable failed-login threshold
- Writes a summary security report to `report.txt`

## How it works

```
login_data.csv  →  analyzer.py  →  report.txt
```

The script reads each row of the CSV, tallies failed attempts by user and by IP, and writes a plain-text report with per-user and per-IP breakdowns, the top offender in each category, and any threshold warnings.

## Usage

```bash
python3 analyzer.py
```

This reads `login_data.csv` in the same directory and produces `report.txt`.

## Example output

```
Total successful logins: 5
Total failed logins: 20

Failed Login Security Report
============================

admin: 11 failed login attempts
guest: 5 failed login attempts
mary: 2 failed login attempts

Failed Logins by IP Address:
192.168.1.50: 11 failed login attempts
192.168.1.77: 5 failed login attempts

Top Failed User: admin (11 attempts)
Top Failed IP: 192.168.1.50 (11 attempts)

Potential Security Alerts:
WARNING: admin exceeded the failed login threshold with 11 attempts.
WARNING: IP 192.168.1.50 exceeded the failed login threshold with 5 attempts.
```

## Configuration

Thresholds are set as constants at the top of `analyzer.py`:

```python
FAILED_LOGIN_THRESHOLD = 10
FAILED_IP_THRESHOLD = 5
```

## Notes

- `login_data.csv` in this repository contains synthetic, fabricated data for demonstration purposes only — no real user or system data is included.
- Built as a self-directed project to practice log parsing, pattern detection, and security-relevant data analysis, using AI-assisted development alongside manual testing.

