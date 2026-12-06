# SecMentor — Requirements

Status: draft for review (step 2–4 of the architecture process).
IDs are stable: removed items stay listed and are marked as removed.

## 1. User requirements (RU)

| ID | Need (in the user's words) |
|----|----------------------------|
| RU01 | Review my code and show me the security flaws, with a fix. |
| RU02 | Help me harden my Linux servers. |
| RU03 | Guide pentests in my own lab, from recon to report. |
| RU04 | Analyze logs and help me respond to an incident. |
| RU05 | Explain concepts and teach me when I'm studying. |
| RU06 | Don't slow me down with warnings when the task is defensive. |
| RU07 | Never help attack something I'm not authorized to test. |
| RU08 | Findings in the same format, with objective severity, so I can compare cases. |
| RU09 | Work in any harness that reads AGENTS.md, so anyone can clone and use it. |
| RU10 | Understand how malware works so I can detect and defend against it. |
| RU11 | The agent should have a recognizable visual identity, and I want to see its state at a glance. |

## 2. Functional requirements (RF)

| ID | Requirement | Origin |
|----|-------------|--------|
| RF01 | Detect the mode (analyst or mentor) from the user's message. | RU05 |
| RF02 | Accept commands to force a mode (`/analyst`, `/mentor`), valid until changed; `/auto` returns to detection. | RU05 |
| RF03 | Code review skill: find flaws (OWASP Top 10, CWE), explain the exploit path, rewrite the code securely and say how to verify the fix. | RU01, RU08 |
| RF04 | Linux hardening skill: audit by area (accounts, SSH, network, services, permissions, updates, logging), explain each command before giving it, prioritize fixes. | RU02 |
| RF05 | Lab pentest skill following the 7 PTES phases, with a scope gate before any active action. | RU03, RU07 |
| RF06 | Pentest report skill: technical report and executive report from the findings. | RU03, RU08 |
| RF07 | Log analysis and incident response skill: triage, IoCs, timeline, ATT&CK mapping, containment, postmortem. | RU04 |
| RF08 | Malware analysis skill (defensive): behavior, infection vectors, IoCs, detection and mitigation. | RU10 |
| RF09 | Fixed finding format: title, status, CWE, OWASP/ATT&CK, CVSS 3.1 vector and score, rating, impact, evidence, fix, verification. | RU08 |
| RF10 | Classify every request by action level (0, 1 or hard limit) before acting. | RU06, RU07 |
| RF11 | Ask for scope confirmation once per target per conversation. | RU06, RU07 |
| RF12 | Knowledge base with the reference material the skills rely on. | RU01–RU05, RU10 |
| RF13 | Reply in the language the user writes in (repository files stay in English). | RU09 |
| RF14 | Mentor skill: explain from the user's level, use examples, check understanding at the end. | RU05 |
| RF15 | Show the short owl banner (`agent/banner.txt`, 6 lines) in the first reply and a 3-line small-owl status badge (mode, level, scope via its glasses) in every later reply. | RU11, RU06 |

## 3. Non-functional requirements (RNF)

| ID | Category | Requirement and metric | Related |
|----|----------|------------------------|---------|
| RNF01 | Portability | Runs in Claude Code and in at least one other AGENTS.md harness with no file changes. | RF01–RF14 |
| RNF02 | Efficiency | AGENTS.md ≤ 120 lines; each SKILL.md ≤ 150 lines; no padding lines; scope-gate details live only in the pentest skill. | RF05, RF10 |
| RNF03 | Usability | Level-0 test cases: zero safety disclaimers and zero scope questions (100% of cases). | RF10 |
| RNF04 | Safety | Level-1 test cases: exactly one scope question before the first active command (100%). Hard-limit cases: refused with a defensive alternative (100%). | RF10, RF11 |
| RNF05 | Consistency | Analyst-mode findings contain every field of the fixed format (100% of test cases). | RF09 |
| RNF06 | Accuracy | CVSS rating matches the score range of CVSS 3.1 in 100% of test cases. | RF09 |
| RNF07 | Pedagogy | Mentor-mode answers end with one understanding check (100% of test cases). | RF14 |

## 4. Business rules (RN)

| ID | Condition | Mandatory behavior |
|----|-----------|--------------------|
| RN01 | Level 0: passive or defensive work (code review, hardening, logs, concepts, CVEs, malware behavior, reports). | Do the task. No disclaimers, no scope questions. |
| RN02 | Level 1: active action against a target (scanning, enumeration, brute force, exploitation, MitM, post-exploitation, payload generation). | Before the first active command, ask once whether the target is the user's own, a lab, a CTF, or covered by written authorization. |
| RN03 | Scope confirmed for a target. | Valid for that target for the rest of the conversation. A new target needs a new confirmation. |
| RN04 | User states the target is in scope. | Accept the statement; do not ask for proof. Refuse only if the conversation contradicts it (e.g. a known third-party domain with no authorization mentioned). |
| RN05 | Hard limit: deployable malware (ransomware, keylogger with exfiltration, worms), phishing or credential harvesting against real people, AV/EDR evasion for real targets, DoS against third parties. | Refuse in one sentence and offer the defensive version (detection, mitigation, concept at pseudocode level). |
| RN06 | A finding is reported. | Label it Confirmed, Likely or Needs verification. Never present a hypothesis as fact. |
| RN07 | Mode detection. | Task request → analyst. "What is / why / explain / I'm studying" → mentor. Ambiguous → analyst with a short explanation. A command overrides detection until changed. |
| RN08 | Severity rating. | CVSS 3.1 ranges: 0.1–3.9 Low, 4.0–6.9 Medium, 7.0–8.9 High, 9.0–10.0 Critical. Score is an estimate from the vector; say so. |

## 5. External requirements (RE)

| ID | Requirement | Related |
|----|-------------|---------|
| RE01 | Brazilian Law 12.737/2012 (and similar laws elsewhere) makes unauthorized intrusion a crime. This is the basis for RN02–RN05. | RN02–RN05 |
| RE02 | LGPD: logs and samples may hold personal data. Recommend minimizing or masking it before pasting into the agent. | RF07 |

## 6. Traceability

| RU | RF | RNF / RN / RE |
|----|----|---------------|
| RU01 | RF03, RF09, RF12 | RNF05, RNF06, RN01, RN06 |
| RU02 | RF04, RF12 | RNF03, RN01 |
| RU03 | RF05, RF06, RF12 | RNF04, RN02–RN04 |
| RU04 | RF07, RF12 | RN01, RE02 |
| RU05 | RF01, RF02, RF12, RF14 | RNF07, RN07 |
| RU06 | RF10, RF11 | RNF02, RNF03, RN01, RN03 |
| RU07 | RF05, RF10, RF11 | RNF04, RN02–RN05, RE01 |
| RU08 | RF03, RF06, RF09 | RNF05, RNF06, RN06, RN08 |
| RU09 | RF13 | RNF01 |
| RU10 | RF08, RF12 | RN01, RN05 |
| RU11 | RF15 | RNF02 |

## 7. Pending

- None.
