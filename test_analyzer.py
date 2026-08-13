"""
Tests for analyzer.py — run WITHOUT modifying the original script.

How this works:
Since analyzer.py is one flat script (not broken into functions),
we can't import and test pieces of it directly. Instead, this test:
  1. Writes a small, known CSV file as input
  2. Runs analyzer.py as a real subprocess, exactly as a user would
  3. Reads the report.txt it produces
  4. Checks the report contains the values we expect, given that input

This is called an "integration test" or "end-to-end test" — it tests
the whole program from the outside, the same way you'd test it by
running it yourself and reading the output, just automated.

Run with: python3 test_analyzer.py
"""

import csv
import subprocess
import sys
import os

TEST_CSV = "login_data.csv"   # analyzer.py expects this exact filename
REPORT_FILE = "report.txt"    # analyzer.py always writes to this exact filename


def write_known_test_data():
    """Create a small CSV with a known, hand-calculated expected outcome."""
    rows = [
        {"date": "2026-01-01", "time": "09:00", "username": "alice",
         "status": "success", "ip_address": "10.0.0.1"},
        {"date": "2026-01-01", "time": "09:01", "username": "bob",
         "status": "failed", "ip_address": "10.0.0.2"},
        {"date": "2026-01-01", "time": "09:02", "username": "bob",
         "status": "failed", "ip_address": "10.0.0.2"},
        {"date": "2026-01-01", "time": "09:03", "username": "bob",
         "status": "failed", "ip_address": "10.0.0.2"},
    ]
    with open(TEST_CSV, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["date", "time", "username", "status", "ip_address"]
        )
        writer.writeheader()
        writer.writerows(rows)


def run_analyzer():
    """Run analyzer.py exactly as a user would from the command line."""
    result = subprocess.run(
        [sys.executable, "analyzer.py"],
        capture_output=True,
        text=True,
    )
    return result


def read_report():
    with open(REPORT_FILE, "r") as f:
        return f.read()


def test_script_runs_without_error():
    result = run_analyzer()
    assert result.returncode == 0, f"Script exited with an error:\n{result.stderr}"
    assert "Analysis complete" in result.stdout
    print("PASS: script runs without crashing and prints completion message")


def test_report_file_created():
    assert os.path.exists(REPORT_FILE), "report.txt was not created"
    print("PASS: report.txt is created")


def test_counts_are_correct():
    report = read_report()
    assert "Total successful logins: 1" in report, "Expected 1 successful login"
    assert "Total failed logins: 3" in report, "Expected 3 failed logins"
    print("PASS: success/failure totals match hand-calculated expectation")


def test_correct_user_flagged():
    report = read_report()
    assert "bob: 3 failed login attempts" in report, "Expected bob with 3 failed attempts"
    assert "Top Failed User: bob (3 attempts)" in report, "Expected bob as top offender"
    print("PASS: correct user identified with correct count")


def test_correct_ip_flagged():
    report = read_report()
    assert "10.0.0.2: 3 failed login attempts" in report
    assert "Top Failed IP: 10.0.0.2 (3 attempts)" in report
    print("PASS: correct IP identified with correct count")


def test_no_false_alarms_below_threshold():
    # bob has 3 failed attempts; threshold is 10 — should NOT trigger a warning
    report = read_report()
    assert "No suspicious activity detected." in report, \
        "Expected no warnings since 3 attempts is below the threshold of 10"
    print("PASS: no false alarm when activity is below threshold")


if __name__ == "__main__":
    write_known_test_data()
    test_script_runs_without_error()
    test_report_file_created()
    test_counts_are_correct()
    test_correct_user_flagged()
    test_correct_ip_flagged()
    test_no_false_alarms_below_threshold()
    print("\nAll tests passed.")