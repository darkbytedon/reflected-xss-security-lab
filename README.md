# Reflected XSS Security Assessment Lab

A practical application-security project demonstrating reflected Cross-Site Scripting (XSS), vulnerable input reflection, output encoding remediation and automated security testing using Python, Flask and Jinja2.

## Project Overview

This repository contains two Flask applications demonstrating reflected XSS and its remediation.

The vulnerable demonstration uses Jinja's `safe` filter, which disables automatic HTML escaping for user-controlled search input.

The corrected application uses Jinja's automatic HTML escaping to ensure that HTML-sensitive characters are encoded before being returned in the response.

Both applications are intended for local educational testing.

## Project Highlights

- Created a controlled reflected XSS demonstration.
- Examined unsafe reflection of user-controlled input.
- Compared raw HTML reflection with escaped output.
- Verified Jinja automatic HTML escaping.
- Developed automated before-and-after security tests.
- Preserved original regression tests.
- Documented findings, remediation and limitations.
- Saved automated test evidence.

## Project Structure

| File or directory | Purpose |
|---|---|
| `app.py` | Corrected Flask application |
| `vulnerable-demo/app.py` | Intentionally vulnerable demonstration |
| `test_xss.py` | Original regression tests |
| `test_xss_assessment.py` | Before-and-after assessment tests |
| `SECURITY_REPORT.md` | Professional XSS security assessment |
| `evidence/` | Captured automated test results |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excluded local and generated files |

## Technologies

- Python
- Flask
- Jinja2
- HTML
- Python unittest
- Git and GitHub
- GitHub Actions

## Vulnerability Demonstration

The vulnerable implementation uses Jinja's `safe` filter when reflecting the search parameter.

A harmless training payload was used:

`<script>alert('XSS demonstrated')</script>`

The vulnerable application returned the script markup as raw HTML.

The corrected application returned escaped HTML, including:

- `<` as `&lt;`
- `>` as `&gt;`
- Apostrophes as `&#39;`

This demonstrates the importance of context-appropriate output encoding when handling untrusted input.

## Applications

### Vulnerable demonstration

Start it with:

`python vulnerable-demo/app.py`

Local address:

`http://127.0.0.1:5003`

### Corrected application

Start it in another terminal with:

`python app.py`

Local address:

`http://127.0.0.1:5004`

The applications use separate local ports so their response behaviour can be compared.

## Installation

Clone the repository:

`git clone https://github.com/darkbytedon/reflected-xss-security-lab.git`

Enter the project directory:

`cd reflected-xss-security-lab`

Create a virtual environment:

`python3 -m venv .venv`

Activate it on Ubuntu:

`source .venv/bin/activate`

Install dependencies:

`python -m pip install -r requirements.txt`

## Automated Security Testing

The repository contains two test suites.

### Original regression tests

Run:

`python -m unittest -v test_xss.py`

Recorded local result: **3/3 tests passed.**

These tests cover:
- Homepage availability.
- Normal search functionality.
- Script escaping in the corrected application.

### Before-and-after assessment tests

Run:

`python -m unittest -v test_xss_assessment.py`

Recorded local result: **6/6 tests passed.**

These tests cover:
- Vulnerable homepage availability.
- Raw script reflection in the vulnerable HTTP response.
- Normal search in the vulnerable application.
- Corrected homepage availability.
- Script escaping in the corrected HTTP response.
- Normal search in the corrected application.

**Combined recorded local result: 9/9 tests passed.**

The tests inspect HTTP response content. They do not execute JavaScript in a browser.

## Evidence and Security Report

The `evidence/` directory contains:

- `xss-original-tests.txt`
- `xss-assessment-tests.txt`

See [SECURITY_REPORT.md](SECURITY_REPORT.md) for the complete assessment, including the vulnerability description, reproduction, root cause, remediation, testing results, historical context and limitations.

## Historical Context

The original Git history contains one recorded application commit.

The intentionally vulnerable implementation in `vulnerable-demo/app.py` was created separately for controlled educational testing.

The existing corrected implementation is preserved in `app.py`.

The historical browser-alert observation documented in the original report is distinguished from the current automated HTTP-response evidence.

## Security Limitations

- Testing focused on one reflected search parameter.
- Automated tests inspect HTTP response content rather than executing JavaScript in a browser.
- The assessment does not cover every possible XSS context or application endpoint.
- Passing the tests does not prove the absence of all possible XSS vulnerabilities.
- No production application or real user information was assessed.

## Security Notice

The vulnerable demonstration must remain restricted to localhost and must never be deployed publicly.

Test only systems you own or have explicit permission to assess.

## Disclaimer

This is an educational cybersecurity portfolio project, not a client engagement or production penetration test.

---

**Programme:** 60 Days of Cybersecurity Learning
**Project:** Reflected XSS Security Assessment
