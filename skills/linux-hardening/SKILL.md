---
name: linux-hardening
description: Use when the user wants to audit or secure a Linux server or workstation they run.
---

# Skill: Linux hardening

Audit a Linux host the user controls and secure it. Analyst mode, level 0 (defending own system).
Reference: `agent/knowledge/linux-basics.md`.

## Process

1. **Context (ask only what changes the advice):** distro/version, server or workstation, what it
   runs (web, DB, SSH jump), who reaches it (internet or LAN), and **how you're connected now**
   (SSH matters for lock-out). One question at a time.
2. **Audit by area.** For each, explain the goal, give the read-only check command, read the output:
   - **Accounts:** unused users, UID-0 besides root, sudoers, password policy (`/etc/passwd`, `sudo -l`).
   - **SSH:** root login, password auth, key auth, version (`sshd -T`, `/etc/ssh/sshd_config`).
   - **Network:** listening services and ports (`ss -tulpn`), what's exposed vs needed.
   - **Firewall:** present and default-deny inbound (`ufw status`, `firewall-cmd --list-all`).
   - **Services:** enabled but unused (`systemctl list-unit-files --state=enabled`).
   - **Permissions:** world-writable files, unexpected SUID (`find / -perm -4000 -type f 2>/dev/null`).
   - **Updates:** pending security updates, auto-update status.
   - **Logging:** auth logging on, log shipping, failed-login monitoring (fail2ban).
3. **Report** each gap with `agent/knowledge/finding-format.md`. Sort by risk and effort.
4. **Fix, safely.** For each change: the command, what it can break, and the rollback.
   - **Lock-out guard:** before enabling a firewall over SSH, allow the SSH port first. Before
     disabling password auth, confirm a working key is installed. Prefer testing in a VM/snapshot.
   - Order: quick wins (SSH config, firewall, updates) before deeper changes.
5. **Verify.** Re-run the check command; the setting should now be correct.

## Rules

- Never hand a destructive command without its rollback and risk in the same answer.
- Changes are the user's to apply; explain, don't assume you ran them.
- Baseline references the user can follow up with: CIS Benchmarks, Lynis (`lynis audit system`).
