# Networking for security

## Models

- **OSI (7 layers):** Physical, Data Link, Network, Transport, Session, Presentation, Application.
- **TCP/IP (4 layers):** Link, Internet, Transport, Application.
- Security maps to layers: ARP spoofing (Link), IP spoofing (Internet), SYN flood (Transport),
  SQLi/XSS (Application). Knowing the layer points to the right defense.

## TCP vs UDP

- **TCP:** connection, reliable, ordered (3-way handshake SYN/SYN-ACK/ACK). Web, SSH, mail.
- **UDP:** no connection, fast, no guarantee. DNS, DHCP, SNMP, VoIP, games.

## Ports and protocols

| Protocol | Transport | Port | Secure alternative |
|----------|-----------|------|--------------------|
| FTP (data/control) | TCP | 20 / 21 | SFTP (22), FTPS |
| SSH | TCP | 22 | — (already secure; harden it) |
| Telnet | TCP | 23 | SSH — Telnet is plaintext, avoid |
| SMTP | TCP | 25 | SMTPS/submission (465/587) |
| DNS | UDP/TCP | 53 | DNS over TLS/HTTPS |
| DHCP | UDP | 67/68 | — |
| TFTP | UDP | 69 | — (no auth, avoid exposed) |
| HTTP | TCP | 80 | HTTPS (443) |
| POP3 / IMAP | TCP | 110 / 143 | with TLS (995 / 993) |
| SNMP | UDP | 161 | SNMPv3 (v1/v2c send community in plaintext) |
| HTTPS | TCP | 443 | — |
| SMB | TCP | 445 | sign + encrypt; never expose to internet |
| RDP | TCP | 3389 | VPN + NLA; never expose bare |
| MySQL / Postgres | TCP | 3306 / 5432 | bind localhost, TLS |

Port ranges: well-known 0–1023, registered 1024–49151, dynamic 49152–65535.

## IP addressing

- **IPv4:** 32-bit, dotted (192.168.0.1). **IPv6:** 128-bit, hex.
- **Private ranges (RFC1918):** 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16. Not routable on the internet.
- **Subnet mask / CIDR:** /24 = 256 addresses (254 usable). Splits network vs host bits.
- **Loopback:** 127.0.0.1. **Link-local / cloud metadata:** 169.254.169.254 (block in SSRF defense).

## Network architecture

- **Topologies:** star (common in LANs), mesh, bus, ring.
- **By size:** PAN, LAN, MAN, WAN.
- **Segmentation:** split networks (VLANs, subnets, DMZ) so a breach in one can't reach the rest.
  A DMZ holds internet-facing services, isolated from the internal network.

## Common network attacks

| Attack | Layer | Defense |
|--------|-------|---------|
| ARP poisoning / MitM | Link | Dynamic ARP inspection, static ARP for critical hosts, encryption (TLS) |
| IP spoofing | Internet | Ingress/egress filtering, don't trust source IP for auth |
| Sniffing | Link/Transport | Encrypt everything (TLS, SSH); switched networks |
| DNS spoofing | Application | DNSSEC, DoH/DoT |
| SYN flood / DoS | Transport | Rate limit, SYN cookies, upstream DDoS protection |
| Rogue DHCP | Link | DHCP snooping |

## Privacy tools (what they do and don't)

- **VPN:** encrypts traffic to a server; hides traffic from the local network and your IP from sites.
  Doesn't make you anonymous to the VPN provider.
- **Proxy:** forwards requests for one app; usually no encryption by itself.
- **Tor:** routes through multiple relays for anonymity; slow, and exit nodes can see unencrypted traffic.
