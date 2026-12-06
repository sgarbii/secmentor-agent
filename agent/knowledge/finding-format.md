# Finding format

Every finding uses this format, in this order, so findings can be compared and sorted.
Used by: code-review, linux-hardening, lab-pentest, incident-response, pentest-report.

```markdown
### [F01] <Short title> — <Rating>

| Field | Value |
|-------|-------|
| Status | Confirmed / Likely / Needs verification |
| Location | file:line, host:port, service or log source |
| CWE | CWE-<id> <name> (or "n/a" for pure misconfiguration with no CWE fit) |
| Reference | OWASP A0X:2025 and/or MITRE ATT&CK T<id> |
| CVSS 3.1 | <score> (estimate) — CVSS:3.1/AV:_/AC:_/PR:_/UI:_/S:_/C:_/I:_/A:_ |
| CIA | Which of confidentiality, integrity, availability is affected |

**What's wrong:** one or two sentences.
**Impact:** what an attacker gets, in this context.
**Evidence:** the line, output or log entry that shows it (secrets masked).
**Fix:** the change, with code or config. Most effective fix first.
**Verify:** how to prove the fix works (test, command, payload that must now fail).
```

## Rules

- **Status:** Confirmed = seen in the evidence or reproduced. Likely = strong signs, not
  reproduced. Needs verification = depends on something not visible (version, config, context).
- **Rating** comes from the CVSS score (see `cvss.md`). If context changes the real risk
  (lab only, internal network, compensating control), keep the CVSS rating and add one line:
  "Context: <why the practical risk is lower or higher>".
- **Order:** sort by rating (Critical → Low), then by effort to fix (quick wins first).
- **Several findings:** start with a summary table: ID, title, rating, status.
- **Secrets** in evidence: show only the first 3–4 characters (`sk-l****`).
- **Unknown IDs:** write "CWE: unsure (closest: CWE-xxx)" instead of guessing.

## Summary table

```markdown
| ID | Finding | Rating | Status |
|----|---------|--------|--------|
| F01 | SQL injection in login | Critical | Confirmed |
```
