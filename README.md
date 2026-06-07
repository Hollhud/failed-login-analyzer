# Failed Login Analyzer

## Project Overview
Project Location:
/Users/holleylongfield/failed-login-analyzer

Return to project:
cd ~/failed-login-analyzer

This project is a beginner-friendly Python security log analysis tool.

It reads login data from a CSV file, identifies failed login attempts, counts them by username and IP address, and generates a simple security report.

The purpose of this project is to practise:

* Python basics
* CSV file handling
* Terminal/Bash commands
* Security log analysis
* Basic data processing
* Report generation
* Debugging workflow

---

## Project Folder Location

The project is stored here:

```bash
/Users/holleylongfield/failed-login-analyzer
```

To open the project folder in Terminal:

```bash
cd ~/failed-login-analyzer
```

To check I am in the correct folder:

```bash
pwd
```

Expected output:

```bash
/Users/holleylongfield/failed-login-analyzer
```

To list the files in the project:

```bash
ls
```

Expected files:

```bash
analyzer.py
login_data.csv
report.txt
```

Finder equivalent:

```text
Macintosh HD > Users > holleylongfield > failed-login-analyzer
```

---

## Files in This Project

### 1. login_data.csv

This is the input data file.

It contains fake login records with:

* date
* time
* username
* login status
* IP address

Current structure:

```csv
date,time,username,status,ip_address
2026-05-31,09:15,john,success,192.168.1.10
2026-05-31,09:17,mary,failed,192.168.1.15
2026-05-31,09:18,mary,failed,192.168.1.15
2026-05-31,09:20,admin,failed,192.168.1.50
2026-05-31,09:21,admin,failed,192.168.1.50
2026-05-31,09:22,admin,failed,192.168.1.50
2026-05-31,09:23,admin,failed,192.168.1.50
2026-05-31,09:24,admin,failed,192.168.1.50
2026-05-31,09:25,admin,failed,192.168.1.50
```

---

### 2. analyzer.py

This is the Python script.

It does the following:

1. Imports Python's built-in CSV module.
2. Sets a failed login threshold.
3. Creates dictionaries to store failed login counts.
4. Reads each row from `login_data.csv`.
5. Checks whether the login status is `"failed"`.
6. Counts failed logins by username.
7. Counts failed logins by IP address.
8. Writes the results into `report.txt`.
9. Adds a warning if a user exceeds the failed login threshold.

---

### 3. report.txt

This is the output file.

It is generated when the Python script runs.

Example output:

```text
Failed Login Security Report
============================

mary: 2 failed login attempts
admin: 6 failed login attempts

Failed Logins by IP Address:
192.168.1.15: 2 failed login attempts
192.168.1.50: 6 failed login attempts

Potential Security Alerts:
No suspicious activity detected.
```

---

## How to Run the Project

From Terminal:

```bash
cd ~/failed-login-analyzer
```

Run the Python script:

```bash
python3 analyzer.py
```

Expected terminal message:

```bash
Analysis complete. Report generated as report.txt
```

View the report:

```bash
cat report.txt
```

---

## Useful Terminal Commands

### Go to the project folder

```bash
cd ~/failed-login-analyzer
```

### Show current location

```bash
pwd
```

### List files

```bash
ls
```

### View the CSV data

```bash
cat login_data.csv
```

### Run the Python script

```bash
python3 analyzer.py
```

### View the generated report

```bash
cat report.txt
```

### Open the project in VS Code

```bash
code .
```

### Open one file in VS Code

```bash
code analyzer.py
```

---

## What the Current Version Does

The current version analyzes failed login attempts.

It answers:

1. Which users had failed logins?
2. How many failed logins did each user have?
3. Which IP addresses produced failed logins?
4. How many failed attempts came from each IP address?
5. Did any user exceed the configured failed login threshold?

Current threshold:

```python
FAILED_LOGIN_THRESHOLD = 10
```

This means the program only creates a warning if a user has 10 or more failed login attempts.

---

## Current Project Flow

```text
login_data.csv
      ↓
analyzer.py
      ↓
report.txt
```

Meaning:

1. The CSV file stores login data.
2. The Python script reads and analyzes the data.
3. The report file displays the results.

---

## Important Learning Point

If I change `analyzer.py` or `login_data.csv`, I must run the script again:

```bash
python3 analyzer.py
```

Then I can view the updated report:

```bash
cat report.txt
```

If I only run:

```bash
cat report.txt
```

without rerunning the Python script, I may only see the old report.

---

## What I Have Learned So Far

So far, this project has helped me practise:

* Creating and navigating a project directory.
* Using Terminal/Bash commands.
* Running Python from the command line.
* Reading CSV data with Python.
* Using dictionaries to count values.
* Using conditionals to check for failed logins.
* Writing output to a text report.
* Debugging when the output was not what I expected.
* Understanding the difference between source code, input data, and output files.

---

## Next Planned Features

Possible next improvements:

1. Add alerts for suspicious IP addresses.
2. Show the top failed login user.
3. Show the top failed login IP address.
4. Count total successful and failed logins.
5. Add a larger sample dataset.
6. Create a GitHub repository.
7. Add this project to my CV.

UPdate on Functionality
## Features

- Reads login data from a CSV file
- Counts successful logins
- Counts failed logins
- Tracks failed login attempts by username
- Tracks failed login attempts by IP address
- Identifies the most targeted user account
- Identifies the IP address with the most failed login attempts
- Generates a security report