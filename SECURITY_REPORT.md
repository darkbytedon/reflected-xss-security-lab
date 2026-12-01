# Reflected Cross-Site Scripting (XSS) Security Assessment

**Project:** Reflected XSS Security Lab
**Assessment date:** 30 November 2026
**Technology:** Python, Flask and Jinja2
**Environment:** Ubuntu local laboratory
**Finding:** Reflected Cross-Site Scripting
**Classification:** Educational portfolio assessment

## 1. Executive Summary

This assessment investigates reflected Cross-Site Scripting (XSS) in a locally hosted Flask application.

A separate intentionally vulnerable demonstration was created using Jinja's `safe` filter, which disables automatic HTML escaping for the supplied value.

A corrected application uses Jinja's default automatic HTML escaping.

Testing demonstrated that the vulnerable implementation returned raw script markup in its HTML response, while the corrected implementation returned escaped markup.

Two automated test suites were executed successfully, covering the vulnerable and corrected implementations.

## 2. Assessment Objectives

- Understand reflected Cross-Site Scripting.
- Reproduce unsafe reflection of user-controlled input.
- Identify the cause of the vulnerability.
- Demonstrate the effect of disabling automatic HTML escaping.
- Verify output-encoding remediation.
- Perform automated regression testing.
- Document the findings and assessment limitations.

## 3. Scope and Environment

Two Flask applications were assessed.

| Application | File | Local port |
|---|---|---:|
| Vulnerable demonstration | vulnerable-demo/app.py | 5003 |
| Corrected application | app.py | 5004 |

Both applications use fictional search input and run on the local loopback interface.

The testing focused on the search parameter named `q`.

No third-party websites, production services or real user accounts were accessed.

## 4. Vulnerability Description

Reflected XSS occurs when an application returns user-controlled input in an HTML response without appropriate output encoding.

The vulnerable demonstration uses Jinja's `safe` filter on the reflected search term.

This bypasses Jinja's automatic HTML escaping and allows HTML markup supplied through the search parameter to be returned as raw markup.

The corrected application removes this filter and restores automatic escaping.

## 5. Controlled Vulnerability Reproduction

A harmless JavaScript proof-of-concept was used:

`<script>alert('XSS demonstrated')</script>`

The input was supplied through the search parameter.

### Observed HTTP response results

The vulnerable application returned the script element as raw HTML.

The corrected application returned HTML-escaped characters, including:

- `<` as `&lt;`
- `>` as `&gt;`
- Apostrophes as `&#39;`

This confirms the difference in output handling between the two implementations.

The HTTP response tests inspect returned HTML. They do not execute JavaScript in a browser, so browser execution is not claimed as a result of these automated tests.

## 6. Root Cause Analysis

The root cause was disabling automatic HTML escaping for untrusted search input.

The vulnerable implementation used the Jinja `safe` filter instead of allowing the template engine to escape the supplied value.

As a result, HTML-sensitive characters were returned without the required encoding.


## 7. Security Remediation

The corrected application uses the following Jinja template expression:

`{{ search_term }}`

The unsafe `safe` filter was removed.

Jinja's automatic HTML escaping converts HTML-sensitive characters into encoded representations before returning the response.

This prevents the tested script markup from being interpreted as an HTML script element.

### Remediation benefits

- Restores automatic HTML escaping.
- Prevents the tested payload from being returned as raw script markup.
- Preserves normal search functionality.
- Reduces the risk of reflected HTML injection in this template context.

## 8. Retesting Results

The same harmless proof-of-concept input was tested against both applications.

| Observation | Vulnerable application | Corrected application |
|---|---|---|
| Script markup in HTTP response | Raw script element | HTML-escaped text |
| `<script>` representation | Unescaped | `&lt;script&gt;` |
| `</script>` representation | Unescaped | `&lt;/script&gt;` |
| Normal search | Functional | Functional |

The HTTP response comparison confirms that the corrected application escapes the tested input.

The automated tests inspect HTTP response content. They do not execute JavaScript in a browser. Browser execution is therefore not claimed as an independently verified result of this assessment update.

## 9. Automated Security Testing

Two automated test suites were executed.

### Original regression tests

Command: `python -m unittest -v test_xss.py`

Result: **3/3 tests passed.**

The tests covered:
- Homepage availability.
- Normal search functionality.
- Escaping of script input in the corrected application.

Captured output:

`evidence/xss-original-tests.txt`

### Before-and-after assessment tests

Command: `python -m unittest -v test_xss_assessment.py`

Result: **6/6 tests passed.**

The tests covered:
- Vulnerable homepage availability.
- Raw script reflection in the vulnerable response.
- Normal search in the vulnerable application.
- Corrected homepage availability.
- Script escaping in the corrected response.
- Normal search in the corrected application.

Captured output:

`evidence/xss-assessment-tests.txt`

**Combined result: 9/9 automated tests passed.**

These tests verify the specific response-handling behaviour exercised. They do not constitute a complete security audit or prove that every possible XSS vulnerability has been eliminated.

## 10. Historical Context and Evidence Integrity

The original Git history contains one recorded application commit:

`89b216c` — Build reflected XSS lab with remediation and tests.

The available Git history does not contain an earlier vulnerable version of `app.py`.

The vulnerable implementation in `vulnerable-demo/app.py` was created separately on 30 November 2026 to reproduce unsafe reflected input handling in a controlled educational environment.

The corrected implementation remains in `app.py`.

The original security report records an earlier browser alert observation. However, the current automated evidence in this assessment update verifies HTTP response content rather than browser JavaScript execution.

The report therefore distinguishes the historical documentation from the newly reproducible before-and-after HTTP response tests.

## 11. Assessment Limitations and Recommendations

This assessment was limited to a small Flask application and one reflected search parameter.

It was not a complete penetration test or production security audit.

Recommendations:
1. Preserve automatic template escaping for untrusted input.
2. Avoid using unsafe template filters on user-controlled values.
3. Apply context-appropriate output encoding.
4. Review HTML, JavaScript, URL and attribute output contexts separately.
5. Consider Content Security Policy as an additional defence-in-depth control.
6. Test all locations where user-controlled input is reflected.

No production severity rating is assigned because no production application or real user data was assessed.

## 12. Conclusion

This project demonstrates reflected XSS through unsafe handling of user-controlled search input.

A separate vulnerable Flask application returned raw script markup, while the corrected application returned HTML-escaped content.

The original regression suite passed three tests, and the new before-and-after assessment suite passed six tests.

The combined result was nine passing automated tests.

The project demonstrates practical experience with Flask, Jinja2, reflected input handling, output encoding, automated testing and security documentation.

## Disclaimer

This is an educational cybersecurity assessment using fictional input and locally controlled applications.

The intentionally vulnerable demonstration must remain restricted to localhost and must never be deployed publicly.

This report is not a client engagement or a production penetration-testing report.

---

**Programme:** 60 Days of Cybersecurity Learning
**Project:** Reflected XSS Security Assessment
**Assessment date:** 30 November 2026
