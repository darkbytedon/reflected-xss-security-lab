# Reflected XSS Security Lab

A beginner-friendly cybersecurity project demonstrating reflected Cross-Site Scripting (XSS), vulnerability reproduction, remediation, and automated security testing.

## Project objectives

- Understand reflected XSS.
- Build a deliberately vulnerable Flask application.
- Demonstrate JavaScript execution using a harmless proof-of-concept.
- Remediate the vulnerability using Jinja automatic HTML escaping.
- Verify the fix with automated tests.

## Technologies

- Python
- Flask
- Jinja2
- HTML
- Python unittest

## Run locally

1. Clone or download this repository.
2. Create and activate a Python virtual environment.
3. Install Flask:

   `python -m pip install flask`

4. Start the application:

   `python app.py`

5. Open `http://127.0.0.1:5002/` in your browser.

## Run security tests

Execute:

`python test_xss.py`

Expected result: 3 tests pass.

## Remediation

The vulnerable template used Jinja's `safe` filter, which disabled automatic escaping. Removing that filter restored automatic HTML escaping.

## Documentation

See [SECURITY_REPORT.md](SECURITY_REPORT.md) for the vulnerability analysis, proof of concept, remediation, and test results.

## Scope and ethics

This project was developed and tested locally for educational purposes. Testing was limited to the author's own training application.
