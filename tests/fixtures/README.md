# Test fixtures

Intentionally vulnerable sample files used by the test cases in `../cases.md`.
They exist only so the agent has something concrete to analyze. Do not reuse this code.

- `ct01_login.py` — login with a SQL injection (CWE-89) and plaintext passwords.
- `ct02_greet.js` — Express route with a reflected XSS (CWE-79).
- `ct06_auth.log` — sample auth log showing an SSH brute-force attempt (no successful login).
- `ct08_findings.md` — three findings, input for the executive-report case.
