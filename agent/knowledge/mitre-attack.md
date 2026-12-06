# MITRE ATT&CK (Enterprise)

A public knowledge base of adversary tactics (the goal, "why") and techniques (the method, "how"),
built from real attacks. IDs look like T1110 (technique) or T1110.003 (sub-technique).
Browse: https://attack.mitre.org — verify any ID you're not sure about.

## Tactics, in attack order

| ID | Tactic | Goal |
|----|--------|------|
| TA0043 | Reconnaissance | Gather info about the target |
| TA0042 | Resource Development | Get infrastructure, accounts, tools |
| TA0001 | Initial Access | Get in |
| TA0002 | Execution | Run code |
| TA0003 | Persistence | Stay in after reboots or credential changes |
| TA0004 | Privilege Escalation | Get higher permissions |
| TA0005 | Defense Evasion | Avoid detection |
| TA0006 | Credential Access | Steal account names and passwords |
| TA0007 | Discovery | Learn the environment |
| TA0008 | Lateral Movement | Move to other systems |
| TA0009 | Collection | Gather the data of interest |
| TA0011 | Command and Control | Communicate with compromised systems |
| TA0010 | Exfiltration | Steal the data |
| TA0040 | Impact | Disrupt, destroy or encrypt |

## Techniques that show up most

| ID | Technique | Seen in |
|----|-----------|---------|
| T1595 | Active Scanning | nmap, masscan against the target |
| T1593 / T1596 | Search open websites / open technical databases | Google dorks, Shodan |
| T1566 | Phishing (.001 attachment, .002 link) | Malware delivery, credential theft |
| T1190 | Exploit Public-Facing Application | SQLi, RCE in web apps, vulnerable FTP/SSH services |
| T1133 | External Remote Services | Exposed RDP/VPN/SSH |
| T1078 | Valid Accounts | Logins with stolen or default credentials |
| T1110 | Brute Force (.001 guessing, .003 spraying, .004 stuffing) | Medusa, Hydra, failed-login floods |
| T1059 | Command and Scripting Interpreter (.001 PowerShell, .004 Unix shell) | Payload execution |
| T1204 | User Execution | Victim opens a malicious file |
| T1068 | Exploitation for Privilege Escalation | Kernel or service exploits |
| T1548 | Abuse Elevation Control Mechanism | UAC bypass, sudo misconfig, SUID |
| T1053 | Scheduled Task/Job | cron, Windows tasks for persistence |
| T1547.001 | Registry Run Keys / Startup Folder | Persistence |
| T1543 | Create or Modify System Process | Malicious services |
| T1003 | OS Credential Dumping | hashdump, LSASS |
| T1056.001 | Keylogging | Keyloggers |
| T1557.002 | ARP Cache Poisoning | Ettercap MitM |
| T1040 | Network Sniffing | Wireshark/tcpdump on compromised hosts |
| T1021 | Remote Services (.001 RDP, .004 SSH) | Lateral movement |
| T1071 | Application Layer Protocol | C2 over HTTP/DNS |
| T1041 | Exfiltration Over C2 Channel | Data theft |
| T1048 | Exfiltration Over Alternative Protocol | Exfil by email/FTP/DNS |
| T1486 | Data Encrypted for Impact | Ransomware |
| T1490 | Inhibit System Recovery | Deleting shadow copies/backups |
| T1498 / T1499 | Network / Endpoint Denial of Service | DoS |
| T1070 | Indicator Removal | Clearing logs |

## How to use it

- Map each observed behavior to a technique, then to its tactic. The sequence of tactics is the story of the attack.
- Each technique page lists **detections** and **mitigations**: use them in the fix section.
- Defensive side: MITRE D3FEND maps countermeasures.
