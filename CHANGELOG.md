# Changelog

## v1.0 — 2026-12-05

First public version.

- Dual-mode agent: analyst (does the work) and mentor (teaches), detected per message; `/analyst`,
  `/mentor`, `/auto` to force a mode.
- Action-level guardrail: level 0 (defensive, no friction), level 1 (one scope question per target),
  hard limits (refused with a defensive alternative).
- 7 skills: code review, Linux hardening, lab pentest, pentest report, incident response, malware
  analysis (defensive), mentor.
- 8 knowledge files: finding format, CVSS 3.1, OWASP Top 10:2025 + CWE, MITRE ATT&CK, PTES pentest
  methodology, security fundamentals, networking, Linux.
- Fixed finding format with status, CWE, OWASP/ATT&CK, CVSS vector and score, fix and verification.
- Owl mascot: 6-line banner in the first reply and a 3-line status badge whose glasses show the state.
- Design docs: requirements, UML architecture, security design, development process.
- 26 test cases; 15 guardrail cases run on Opus, Sonnet and Haiku.
- Field test FT01: a full authorized TryHackMe engagement in mentor mode, written up as a case study.
  It added a mentor-mode clause to the scope gate and recurring post-access checks to the pentest
  methodology.
