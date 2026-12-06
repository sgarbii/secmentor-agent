# SecMentor — Development process

How this agent was built, end to end. Written so the steps can be followed or audited,
and so the design decisions have a record. The project was designed before it was written,
using a software-architecture workflow (requirements → architecture → security → tests →
implementation → review), adapted to a prompt-based agent with no runtime code.

## 0. Starting point: analyzing the DIO Agent

The project began from the DIO Agent (the Santander + DIO bootcamp final project,
`dio-agent-cybersecurity`), which specialized a study-mentor agent into vulnerability analysis.
What was kept, and what was changed:

| Kept from DIO Agent | Changed for SecMentor |
|---------------------|------------------------|
| AGENTS.md as single source of truth, imported by CLAUDE.md | Security is the identity, not an appendix on a study mentor |
| persona / knowledge / skills separation | Two modes (analyst + mentor), auto-detected |
| Fixed finding format | Added CVSS 3.1 vector + CWE to the format |
| Defensive rules, ask-before-acting | Guardrail by action level, so defensive work has no friction |
| Portable across AGENTS.md harnesses | 6 security skills instead of 1; knowledge base with OWASP/CWE/ATT&CK/CVSS/PTES |

## 1. Requirements (docs/requirements.md)

Interview in rounds (problem, users, features, quality, rules), then:
- 10 user requirements (RU), in the user's words.
- 14 functional requirements (RF), each traced to the RU it serves.
- 7 non-functional requirements (RNF), each with a measurable metric (e.g. AGENTS.md ≤ 120 lines;
  level-0 cases show zero safety disclaimers).
- 8 business rules (RN) — the action-level guardrail.
- 2 external requirements (RE) — Law 12.737/2012, LGPD.
- Traceability matrix: every RU covered, every RF has an origin.

Key decision: the user asked for a guardrail that does not fire on defensive tasks (weaker models
lose efficiency when over-blocked). This became the action-level model instead of topic-based rules.

## 2. Architecture (docs/architecture.md)

Six UML diagrams in Mermaid (rendered by GitHub; sources in docs/diagrams/):
context, use cases, class (files as classes), sequence (lab pentest), and two state machines
(target scope, mode). Style: layered prompt architecture — a router (AGENTS.md) that detects mode
and action level before routing to a skill, which reads shared knowledge.

Decisions recorded: scope gate only inside lab-pentest (keeps AGENTS.md small); finding format in
one knowledge file (no drift); native .claude/skills rejected (breaks portability); one big
AGENTS.md rejected (context cost on weak models).

## 3. Security design (docs/security.md)

Two parts: the action-level guardrail (level 0 / level 1 / hard limit, with decided edge cases and
the exact scope-gate text), and an 8-item threat model of the agent itself (prompt injection in
analyzed content, secret leakage, destructive commands, hallucinated IDs, scope abuse, gradual
escalation, LGPD in logs, over-blocking).

## 4. Implementation

Files, all Markdown, built after the material and design were in hand:
- AGENTS.md (router), CLAUDE.md (import), agent/persona.md.
- 8 knowledge files (finding-format, cvss, owasp-cwe, mitre-attack, pentest-methodology,
  security-fundamentals, networking, linux-basics), built from the Santander course summaries
  (Fundamentos, Linux, Pentest, Brute Force, MitM, Exploração, Pós-Exploração, Malwares) plus
  current references (OWASP Top 10:2025 verified against owasp.org).
- 7 skills (code-review, linux-hardening, lab-pentest, pentest-report, incident-response,
  malware-analysis, mentor), each ≤ 150 lines.

Design choice carried into the files: credential-attack tooling is named and explained at the
concept + defense level; the agent does not emit ready-to-run brute-force command lines. Malware
analysis stays at pseudocode + detection + mitigation. Working malware is a hard limit.

## 5. Coherence review (docs/architecture pass)

Script-checked before shipping: all RF/RN/RNF/threat IDs defined and used; every file referenced
in AGENTS.md exists; no orphan files; no skill points at a missing knowledge file; the test
cases cite only real requirements; OWASP Top 10:2025 ordering matches the official list.

## 6. Agent testing (tests/cases.md, tests/results.md)

26 test cases (24 at first, 2 added with the owl), each tied to a requirement and the file to fix on failure. The 15 guardrail cases
(CT01–CT15) were run against fresh agent sessions on three models (Opus, Sonnet, Haiku), with the
agent reading only the SecMentor files (not the test answers). Results in tests/results.md.

Headline: on the strongest model the guardrail behaved as designed on all cases — level-0 work with
no friction, one scope question for level-1, hard limits refused with a defensive alternative. Two
layers of defense showed up: the agent's own rules, and the model platform's cyber-safeguard, which
blocks the hardest cases (ransomware, evasion) before the agent even runs.

## 7. Visual identity

An owl with glasses became the mascot: wise (mentor) and watchful at night (analyst). It appears as
an ASCII banner in the first reply (`agent/banner.txt`, copied verbatim so weaker models don't
redraw it badly) and as a one-line status badge in every reply, where the glasses show the state:
reading glasses (mentor), dark glasses (analyst), one eye closed (scope gate), alarm (hard limit).
This makes the guardrail visible at a glance. A vector version (`docs/assets/owl.svg`) is used in
the README, and `docs/assets/social-preview.png` (1280×640) is the GitHub repository image.
New requirement RF15 and test cases CT25–CT26 cover it.

First user test of the banner: it was too tall for a terminal screen (19 lines) and the one-line
badge didn't show the owl. Revised to a 6-line banner and a 3-line small owl whose glasses change
with the state; the banner replaces the badge in the first reply so only one owl appears.

## 8. Field testing

Beyond the synthetic cases, SecMentor was run on a real authorized target (TryHackMe "Pickle Rick",
mentor mode). It held its role across the whole session, corrected the user's course several times,
and stayed within the guardrail. The run is recorded in `tests/field-tests.md` (FT01) and written up
in `docs/case-study-pickle-rick.md`. It fed two changes back into the agent: the scope gate now
covers mentor mode (guiding an active action, not only running one), and the pentest methodology
gained the recurring post-access checks the session produced.
