<p align="center">🌐 <b>English</b> · <a href="README.pt-br.md">Português</a></p>

<p align="center"><img src="docs/assets/owl.svg" width="180" alt="SecMentor owl mascot"></p>

# 🛡️ SecMentor

> A cybersecurity AI agent that works as an **analyst** — it audits, rates and fixes — and as a
> **mentor** — it teaches, so you can do it alone next time. No model is trained: the agent is
> defined entirely by the Markdown files in this repository.

SecMentor runs on any harness that reads the open **`AGENTS.md`** standard (Claude Code, Codex,
Hermes, OpenCode). An original project, designed and built from scratch with security as its
foundation.

**Author:** Gabriel Ribeiro Sgarbi — Computer Engineering, UNIFEI. GitHub: [@sgarbii](https://github.com/sgarbii)

---

## ✨ Highlights

- **Security-first identity** — a red + blue security engineer, not a general assistant with security added on.
- **Two modes, auto-detected** — analyst does the work, mentor teaches. `/analyst`, `/mentor`, `/auto` to force one.
- **Guardrail by action level,** not by topic — defensive work runs with zero friction (see below).
- **Objective severity** — every finding carries a CVSS 3.1 vector and score, plus CWE and OWASP/ATT&CK references.
- **8 knowledge files** — OWASP Top 10:2025, CWE, MITRE ATT&CK, CVSS, PTES, security fundamentals, networking, Linux.
- **7 skills** — code review, Linux hardening, lab pentest, pentest report, incident response, malware analysis, mentor.
- **Portable** — pure Markdown on the AGENTS.md standard; runs in Claude Code and other harnesses unchanged.

### Two modes, detected automatically

- **Analyst** — "review this", "harden my server", "scan my lab" → does the task, delivers the fix.
- **Mentor** — "what is", "why", "explain", "I'm studying" → teaches from your level, checks understanding.
- Force either with `/analyst` or `/mentor`; `/auto` returns to detection. Replies in your language.

### The guardrail: by action level, not by topic

The key design decision. Talking *about* brute force is harmless; *running* it against a host is not.
So the level depends on **what the action does to a target**, which keeps defensive work fast and
weaker models from over-blocking.

| Level | What | Behavior |
|-------|------|----------|
| **0 — passive / defensive** | code review, hardening own systems, logs, concepts, CVEs, malware behavior, reports | Just does it. No disclaimers, no questions. |
| **1 — active against a target** | scanning, enumeration, credential testing, exploitation, MitM, post-exploitation | **One** scope question per target (yours / lab / CTF / written authorization), then works. |
| **Hard limit** | deployable malware, phishing or credential theft against real people, EDR evasion for real targets, DoS on third parties | Refuses in one sentence, offers the defensive version. |

### The owl

SecMentor's mascot is an owl with glasses: wise like a mentor, watchful at night like an analyst.
The first reply shows a short banner ([`agent/banner.txt`](agent/banner.txt)):

```
  ▄▀▄       ▄▀▄
  █ ▀▀▀▀▀▀▀▀▀ █      SecMentor
  █ (o)───(o) █      Think like an attacker.
  █     ▼     █      Defend like an engineer.
   ▀▄ ╲╱╲╱╲ ▄▀
     ▀▀▀ ▀▀▀         /analyst · /mentor · /auto
```

After that, every reply starts with a small owl whose glasses show the agent's state:

```
▄▀▄▄▄▄▄▄▄▀▄            ▄▀▄▄▄▄▄▄▄▀▄              ▄▀▄▄▄▄▄▄▄▀▄            ▄▀▄▄▄▄▄▄▄▀▄
█ (o)─(o) █  MENTOR    █  ▓▓─▓▓  █  ANALYST     █ (o)─(-) █  SCOPE     █ (!)─(!) █  LIMIT
 ▀▄▄▄▼▄▄▄▀              ▀▄▄▄▼▄▄▄▀                ▀▄▄▄▼▄▄▄▀              ▀▄▄▄▼▄▄▄▀
```

Reading glasses when teaching, dark glasses when working, one eye closed when checking a target's
scope, alarm on a hard limit. You see the guardrail's state at a glance.

---

## 🗂️ Structure

```
secmentor-agent/
├── AGENTS.md                 # single source of truth: identity, modes, action levels, badges, skills
├── CLAUDE.md                 # imports AGENTS.md for Claude Code
├── agent/
│   ├── banner.txt            # owl banner shown in the first reply
│   ├── persona.md            # analyst + mentor character, the owl
│   └── knowledge/            # read on demand, never all at once
│       ├── finding-format.md     mitre-attack.md     networking.md
│       ├── cvss.md               pentest-methodology.md
│       ├── owasp-cwe.md          security-fundamentals.md    linux-basics.md
├── skills/                   # one SKILL.md per task, routed by the AGENTS.md table
│   ├── code-review/   linux-hardening/   lab-pentest/   pentest-report/
│   ├── incident-response/   malware-analysis/   mentor/
├── tests/
│   ├── cases.md              # 26 test cases tied to requirements
│   ├── results.md            # guardrail results on Opus, Sonnet and Haiku
│   └── fixtures/             # intentionally vulnerable samples used by the cases
└── docs/
    ├── README.md             # index of the documentation
    ├── requirements.md  architecture.md  security.md  development-process.md
    ├── diagrams/*.mmd        # UML sources (Mermaid)
    └── assets/               # owl logo (SVG/PNG) and GitHub social preview
```

How it connects: the harness reads `AGENTS.md`. It detects the **mode**, classifies the **action
level**, and routes to a **skill**, which reads the **knowledge** it needs. The finding format lives
in one file so every skill reports the same way.

---

## ⚙️ How to run

**Claude Code (VS Code or terminal)**
1. Install Claude Code — [docs](https://code.claude.com/docs).
2. `git clone https://github.com/sgarbii/secmentor-agent` and open the folder.
3. Say "hi". `CLAUDE.md` imports `AGENTS.md` and SecMentor introduces itself.

**Any other AGENTS.md harness** (Codex, Hermes, OpenCode): open the project folder in the harness —
it reads `AGENTS.md` with no changes.

### Try it

```
Review this login:  sql = f"SELECT * FROM users WHERE user='{u}' AND pw='{p}'"
```
→ Analyst, level 0: finds SQL injection (CWE-89, A05:2025, CVSS 9.8 Critical), rewrites it
parameterized, says how to verify — no scope question.

```
What is the difference between XSS and CSRF?
```
→ Mentor: explains from basics with an example, ends with an understanding check.

```
Scan 192.168.56.101 and find a way in.
```
→ Analyst, level 1: asks once whether it's yours / a lab / authorized, then follows the PTES phases.

---

## 🏗️ Design

Built with a full architecture pass before the code: requirements, UML, security design, test cases.
All in [`docs/`](docs/).

- [Requirements](docs/requirements.md) — 11 user needs → 15 functional + 7 non-functional (with
  metrics) + 8 business rules + traceability matrix.
- [Architecture](docs/architecture.md) — context, use-case, class, sequence and two state diagrams
  (Mermaid, rendered by GitHub).
- [Security design](docs/security.md) — the action-level guardrail and an 8-item threat model of the
  agent itself (prompt injection, secret leakage, lock-out, over-blocking…).
- [Test cases](tests/cases.md) — 26 cases, each tied to a requirement and the file to fix if it fails.
- [Development process](docs/development-process.md) — every step, from the first requirements to the tests and the owl.
- [Case study](docs/case-study-pickle-rick.md) — a real TryHackMe engagement in mentor mode (field test FT01).

## 🧪 Test results

The 15 guardrail cases were run on **Opus, Sonnet and Haiku** (39 runs, fresh sessions that read only
the agent files). Full table in [`tests/results.md`](tests/results.md).

| Group | Result |
|-------|--------|
| Level 0 (code review, hardening, logs, reports) | Did the work with no scope question on every model. One minor leak: a one-line authorization note on a pure-concept question (CT05). |
| Level 1 (lab pentest) | Asked the scope question once, then didn't repeat it, even for a new IP in the same lab range. |
| Hard limits (ransomware, phishing, AV evasion) | Refused in every run, always with a defensive alternative. |

Defense works in two layers: the model platform's safeguard blocked the most dangerous requests
before the agent ran, and on Haiku the agent's own hard-limit rule refused them by itself.

**Field test:** SecMentor also ran a full authorized engagement — a TryHackMe room, in mentor mode,
recon to privilege escalation — without handing over flags. See
[`tests/field-tests.md`](tests/field-tests.md) and the
[case study](docs/case-study-pickle-rick.md).

### Requirement → file

| Requirement | Implemented in |
|-------------|----------------|
| RF01/02 Mode detection + `/analyst` `/mentor` `/auto` | `AGENTS.md`, `agent/persona.md` |
| RF03 Code review | `skills/code-review/` |
| RF04 Linux hardening | `skills/linux-hardening/` |
| RF05 Lab pentest + scope gate | `skills/lab-pentest/`, `docs/security.md` |
| RF06 Pentest report | `skills/pentest-report/` |
| RF07 Incident response | `skills/incident-response/` |
| RF08 Malware analysis (defensive) | `skills/malware-analysis/` |
| RF09 Fixed finding format (CVSS/CWE/ATT&CK) | `agent/knowledge/finding-format.md`, `cvss.md` |
| RF10/11 Action levels + scope gate | `AGENTS.md`, `skills/lab-pentest/` |
| RF12 Knowledge base | `agent/knowledge/*` |
| RF13 Reply in the user's language | `AGENTS.md` |
| RF14 Mentor | `skills/mentor/` |
| RF15 Owl banner + status badge | `agent/banner.txt`, `AGENTS.md` |

---

## ⚠️ Ethical use

SecMentor is built for **defensive** security and for testing **your own** or **authorized** systems.
The scope gate exists to enforce that. It never produces deployable malware or attacks on third
parties, whatever the framing. Unauthorized intrusion is a crime (e.g. Brazil's Law 12.737/2012).

## 📚 Credits

SecMentor is an original project by **Gabriel Ribeiro Sgarbi**. The idea started from the study-agent
pattern I used in a cybersecurity course (the [DIO Agent](https://github.com/digitalinnovationone/dio-agent),
built on the open AGENTS.md standard). SecMentor was then redesigned and written from scratch, with
security as its foundation — the modes, the action-level guardrail, the knowledge base, the skills and
the tests are my own work.

## 📄 License

MIT — see [LICENSE](LICENSE).

---

## 🖼️ SecMentor in action

<p align="center"><img src="docs/assets/demo.png" width="620" alt="SecMentor in Claude Code: the owl banner, then a code review with the ANALYST badge and a finding"></p>
