# OWASP Top 10:2025 and common CWEs

OWASP Top 10 = the most critical web application risk categories (updated about every 4 years).
CWE (Common Weakness Enumeration) = the catalog of weakness types; each category groups many CWEs.
Full list: https://owasp.org/Top10/2025/

| ID | Category | Typical flaws | Common CWEs |
|----|----------|---------------|-------------|
| A01:2025 | Broken Access Control | IDOR, missing auth on routes, privilege escalation, CORS misuse, path traversal, SSRF | 284, 285, 639, 862, 863, 22, 918 |
| A02:2025 | Security Misconfiguration | default creds, debug on, verbose errors, open buckets, missing security headers, XXE | 16, 611, 1004 |
| A03:2025 | Software Supply Chain Failures | outdated or vulnerable dependencies, unpinned versions, compromised packages or CI | 1104, 1395, 829 |
| A04:2025 | Cryptographic Failures | plain HTTP, weak hash (MD5/SHA1) for passwords, hard-coded keys, weak random | 327, 328, 916, 321, 330 |
| A05:2025 | Injection | SQL, NoSQL, OS command, LDAP injection; XSS | 89, 78, 79, 943, 90 |
| A06:2025 | Insecure Design | no rate limit on business flows, missing threat model, trust in client values | 840, 841, 602 |
| A07:2025 | Authentication Failures | no brute-force protection, weak passwords allowed, session fixation, no MFA | 287, 307, 384, 521, 798 |
| A08:2025 | Software or Data Integrity Failures | insecure deserialization, unsigned updates, trusting unsigned data | 502, 345, 494 |
| A09:2025 | Security Logging & Alerting Failures | no logs of logins and failures, no alerts, logs with secrets | 778, 117, 532 |
| A10:2025 | Mishandling of Exceptional Conditions | fail-open on errors, unhandled exceptions leaking data, inconsistent states | 636, 755, 209 |

## Fix patterns

| Flaw | Fix |
|------|-----|
| SQL injection (CWE-89) | Parameterized queries / prepared statements; ORM without raw string building; least-privilege DB user |
| XSS (CWE-79) | Context-aware output encoding; template auto-escaping; CSP; never `innerHTML` with user data |
| OS command injection (CWE-78) | Avoid the shell; call with argument arrays; allow-list input |
| Path traversal (CWE-22) | Resolve the canonical path and check it stays inside the base dir |
| IDOR (CWE-639) | Check ownership on the server for every object access |
| SSRF (CWE-918) | Allow-list destinations; block internal ranges and metadata IPs (169.254.169.254) |
| Hard-coded secret (CWE-798) | Move to env/secret manager; rotate the exposed secret; scan history |
| Weak password hash (CWE-916) | Argon2id, bcrypt or scrypt (PBKDF2 with high iterations if required) |
| Insecure deserialization (CWE-502) | Don't deserialize untrusted data; use JSON with schema validation |
| No brute-force protection (CWE-307) | Rate limit, lockout/backoff, MFA, alerting |

## Beyond web

- **APIs:** OWASP API Security Top 10 (BOLA = object-level access control is the #1 issue).
- **LLM apps:** OWASP Top 10 for LLM Applications (prompt injection is #1).
