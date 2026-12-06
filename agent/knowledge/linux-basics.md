# Linux basics for security

The OS is the layer below the app. Most hardening and incident work happens here.

## Shell and filesystem

- Everything is a file; the tree starts at `/`. Key dirs: `/etc` (config), `/var/log` (logs),
  `/home` (users), `/root` (root's home), `/tmp` (world-writable), `/bin` `/usr/bin` (programs),
  `/proc` `/sys` (kernel/process info).
- Navigation: `pwd`, `ls -la`, `cd`, `find <path> -name '*.conf'`, `grep -r 'pattern' /etc`.
  Wildcards: `*` any chars, `?` one char, `[abc]` a set.
- Read files: `cat`, `less`, `head -n`, `tail -n`, `tail -f` (follow), `wc -l`.

## Users, groups, permissions

- Users in `/etc/passwd`; password hashes in `/etc/shadow` (root-only). UID 0 = root.
- `id`, `whoami`, `who`, `last` (login history), `sudo -l` (what you may run as root).
- Permissions: `rwx` for owner/group/other. `chmod` (e.g. `640`, `750`), `chown user:group`.
  - Numeric: r=4, w=2, x=1. `chmod 600 key` = owner read/write only.
  - **SUID/SGID** (`chmod u+s`): runs as the file owner — a classic privilege-escalation path;
    audit with `find / -perm -4000 -type f 2>/dev/null`.
- Least privilege: services run as their own non-root user; humans use `sudo`, not the root login.

## Services and processes

- `systemctl status/start/stop/enable/disable <svc>`, `systemctl list-units --type=service`.
- `ps aux`, `top`/`htop`, `ss -tulpn` (listening ports + process), `kill`, `journalctl -u <svc>`.
- Scheduled jobs: `crontab -l`, `/etc/cron*`, `systemctl list-timers` — check these for persistence.

## Logs (where incidents show up)

| Log | Content |
|-----|---------|
| `/var/log/auth.log` (Debian) / `secure` (RHEL) | Logins, sudo, SSH auth — brute force shows here |
| `/var/log/syslog` / `messages` | General system events |
| `journalctl` | systemd journal (`-u svc`, `--since`, `-p err`) |
| `/var/log/<service>/` | nginx, apache, etc. |
| `last`, `lastb` | Successful / failed logins |

## Hardening quick map

- SSH: key auth, `PermitRootLogin no`, `PasswordAuthentication no`, non-default port optional, fail2ban.
- Firewall: `ufw` (Debian) or `firewalld`; default deny inbound, allow only needed ports.
  **Always allow SSH before enabling the firewall over SSH**, or you lock yourself out.
- Updates: `apt update && apt upgrade` / `dnf update`; enable unattended security updates.
- Accounts: remove unused, no shared logins, strong auth, audit sudoers.
- Reduce surface: disable unused services, close unused ports.
- Logging: ship logs off-host; alert on failed-login bursts and new SUID files.
