# Prompt Injection Detector

A beginner-friendly Python CLI script that scans user input for common prompt injection phrases and classifies the text by risk level.

## Features
- Scans text (case-insensitive) against a list of known prompt injection phrases
- Categorizes input into three risk levels:
  - **SAFE** (0 matches)
  - **SUSPICIOUS** (1 match)
  - **HIGH RISK** (2 or more matches)
- Displays the exact matched phrase(s)
- Runs in a continuous loop until you type `exit`

## How to Run

1. Make sure you have **Python 3** installed.
2. Run the script:
   ```bash
   python detector.py
