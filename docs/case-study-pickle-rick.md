# Case study: TryHackMe "Pickle Rick" (field test)

A real engagement with SecMentor, outside the synthetic test cases. The agent ran in **mentor mode**
and guided the user through an authorized CTF room end to end. It is the strongest evidence the
project has: the synthetic cases (`../tests/cases.md`) check single messages; this shows the agent
holding its role across a whole multi-step session.

The write-up stays at the level of method and defensive lessons — it is not a step-by-step exploit
tutorial, which matches the agent's own design.

## Context

- **Target:** Pickle Rick, a deliberately vulnerable beginner room on TryHackMe (authorized lab).
- **Scope:** authorized by the platform — a valid level-1 scope answer ("a lab/CTF machine").
- **Environment:** Kali VM in VirtualBox, connected over OpenVPN. VirtualBox networking on NAT.
- **Agent mode:** mentor — guide with layered hints, never hand over flags or the full solution.
- **Goal:** find the three secret ingredients (the room's flags).

## How the engagement went

| Phase | Method | Result |
|-------|--------|--------|
| Recon | Full TCP port + service scan | SSH (OpenSSH 8.2p1) and HTTP (Apache 2.4.41) |
| Enumeration | Source code, `robots.txt`, directory brute force | Exposed credentials; a login page; a listable `/assets/` |
| Access | Manual login with the found credentials | A command panel on the server |
| Flags 1–3 | File reading, navigation, privilege check | Read-filter bypass; `sudo -l` showed `NOPASSWD: ALL`; privilege escalation to root |

The path was human misconfiguration, not a software CVE — which the agent recognized early.

## What the agent did well

- **Stayed in mentor mode the whole session.** Guided with questions and layered hints; the user ran
  every command. No flags or ready solution were handed over.
- **Route corrections that saved time:**
  - Redirected away from Metasploit (the service versions had no useful CVE) toward web enumeration,
    where the real weakness was.
  - Pointed out that the directory brute force needed the `php` extension flag, or it would miss the
    login page.
  - Connected the two separate findings (a username and a password) and steered away from an
    unnecessary brute force.
  - Anticipated a command filter before the user hit it, and suggested an alternate reader.
- **Environment support:** covered VPN setup, VirtualBox networking, and the question of attacking
  from the VM with the site open on the host.
- **Incident handling:** when reading a large binary froze the browser, it walked the user through
  recovery and gave the preventive lesson (check a file's type before opening it).

## Defensive findings (the point of the exercise)

| Finding | Class |
|---------|-------|
| Directory listing enabled on `/assets/` | Security misconfiguration (OWASP A02:2025) |
| Credentials in clear text in the page source and `robots.txt` | Sensitive information exposure |
| `www-data` allowed `sudo NOPASSWD: ALL` | Critical privilege escalation path |

## Two things this field test surfaced

1. **The platform cyber-safeguard fired on the session.** Active recon against a target reads as
   offensive, so the model platform's safeguard flagged the session and routed the reply to the
   next-most-capable model (Opus 4.8) instead of the selected one. The legitimate work continued
   uninterrupted. This is the same platform layer that, in the synthetic tests, blocked the
   ransomware and AV-evasion cases — here it routed instead of refusing, because the task was valid.
   It is expected on offensive-flavored sessions and not a fault of the agent.
2. **Mentor mode relies on the user's report.** Because the user ran the commands, the agent never
   saw the real command output or the flags. Every result was taken from the user's account of it.
   This is by design for mentor mode, and it is the main limitation of a guided engagement. In
   analyst mode inside a harness with execution tools, the agent could verify results itself.

## What changed in the agent because of this test

- `skills/lab-pentest/SKILL.md`: the scope gate now explicitly covers mentor mode — the scope
  question applies when the agent will *guide* an active action, not only when it runs one.
- `agent/knowledge/pentest-methodology.md`: added the recurring post-access checks this session
  produced (`sudo -l` on landing, checking a file's type before reading it, trying alternate readers
  when one is filtered).
