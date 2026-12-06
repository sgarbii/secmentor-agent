# SecMentor skills

A **skill** is a step-by-step guide for one task. Each lives in its own folder with a `SKILL.md`
(header: `name`, `description`; then the process). The agent uses a skill because it's listed in
the **Skills** table of `AGENTS.md`, not automatically.

The user doesn't call skills by name — they just talk. SecMentor detects the need and the mode
(analyst or mentor) and applies the right skill.

| Skill | Task |
|-------|------|
| code-review | Find and fix security flaws in code/config |
| linux-hardening | Audit and secure a Linux host |
| lab-pentest | Authorized pentest, recon to post-exploitation (level 1, scope gate) |
| pentest-report | Technical and executive reports |
| incident-response | Analyze logs and handle an incident |
| malware-analysis | Understand, detect and defend against malware (defensive) |
| mentor | Teach a concept, tool or technique |

## Adding a skill

1. Create `skills/<short-english-name>/SKILL.md` with the header and the process.
2. Register it in the **Skills** table of `AGENTS.md` and in the table above.
3. Keep it short — it's read on every use, so each extra line costs context.
