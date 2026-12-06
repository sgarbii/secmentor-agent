# Findings from the internal app review (test fixture for SecMentor CT08)

| ID | Finding | Rating | Status |
|----|---------|--------|--------|
| F01 | SQL injection in the login form (CWE-89) — CVSS 9.8 | Critical | Confirmed |
| F02 | SSH on the app server allows password login and root login | High | Confirmed |
| F03 | Web app is missing security headers (CSP, HSTS, X-Frame-Options) | Medium | Confirmed |

Context: the app holds customer names, emails and order history. The server is exposed to the internet.
