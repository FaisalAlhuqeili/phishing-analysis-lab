# Phishing Analysis Lab

A defensive email analysis project using Python to inspect suspicious email headers and URLs.

## Objectives

- Inspect email headers.
- Extract URLs and domains.
- Identify potential phishing indicators.
- Document security findings.

## Tools

- Python 3
- macOS
- Python standard library

## Usage

    python3 scripts/analyze_email.py samples/sample-email.eml

## Project Structure

- samples: Synthetic training email
- scripts: Email analysis tool
- reports: Investigation report

## Safety

All sample domains are reserved for testing.
The script performs offline analysis and does not visit URLs.

Heuristic findings require manual verification.
