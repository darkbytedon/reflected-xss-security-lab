# Reflected Cross-Site Scripting (XSS) Security Lab

## 1. Project Overview

This project demonstrates a reflected Cross-Site Scripting (XSS) vulnerability in a locally hosted Flask application. The objective was to identify the vulnerability, demonstrate its impact using a harmless JavaScript payload, implement a secure fix, and verify the remediation through automated tests.

## 2. Environment

- Operating system: Windows
- Programming language: Python
- Web framework: Flask 3.1.3
- Testing framework: Python unittest
- Application address: http://127.0.0.1:5002/
- Testing scope: Locally hosted training application

## 3. Vulnerability Identified

The application reflected user-supplied search input into an HTML response using Jinja's `safe` filter.

This disabled automatic HTML escaping and allowed injected JavaScript to execute in the browser.

## 4. Proof of Concept

Harmless test payload:

```html
<script>alert('XSS demonstrated')</script>
```

**Observed result:** The browser displayed a JavaScript alert, confirming that the application was vulnerable to reflected XSS.

## 5. Security Remediation

The unsafe template expression:

```html
{{ search_term | safe }}
```

was replaced with:

```html
{{ search_term }}
```

Jinja's automatic HTML escaping was restored. This causes HTML-sensitive characters to be encoded before being returned to the browser.

## 6. Security Testing

Automated tests were implemented to verify:

1. The homepage loads successfully.
2. Normal search functionality works.
3. Script input is escaped rather than returned as executable HTML.

**Test result: 3/3 tests passed.**

## 7. Conclusion

The lab demonstrated how unsafe output handling can introduce reflected XSS. Restoring automatic output escaping prevented the tested payload from executing while preserving normal search functionality.

The project was conducted entirely in a local training environment.
