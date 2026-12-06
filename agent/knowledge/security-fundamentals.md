# Security fundamentals

## Core terms

- **Vulnerability:** a flaw in a system, app or process that allows unwanted behavior.
- **Threat:** something (actor or event) that can exploit a vulnerability.
- **Exploit:** the technique or code that turns a vulnerability into real impact.
- **Risk = likelihood × impact.** A critical flaw that's hard to reach can be lower risk than a
  medium flaw exposed to the internet. Rate flaws by CVSS, then adjust risk by context.
- **Asset:** what you protect (data, service, reputation).
- **Attack surface:** every point an attacker can reach (open ports, inputs, dependencies, people).

## CIA triad (what security protects)

- **Confidentiality:** only authorized people read the data. Broken by: data leaks, weak crypto, IDOR.
- **Integrity:** data isn't changed without authorization. Broken by: injection, tampering, MitM.
- **Availability:** the system stays up for who needs it. Broken by: DoS, ransomware, deletion.

Every finding should name which of the three it hits (used in `finding-format.md`).
Extensions: **authenticity** (proof of origin) and **non-repudiation** (can't deny an action).

## Defense principles

- **Least privilege:** each account/process gets the minimum it needs.
- **Defense in depth:** layered controls, so one failure isn't game over.
- **Fail secure:** on error, deny by default (ties to OWASP A10).
- **Secure by default:** safe configuration out of the box.
- **Don't trust the client:** validate and authorize on the server; anything in the browser can be forged.
- **Minimize attack surface:** close unused ports, remove unused software, reduce exposed inputs.
- **Separation of duties:** no single account can do everything.

## Authentication vs authorization

- **Authentication:** who you are (password, key, MFA token).
- **Authorization:** what you may do (roles, permissions, ownership checks).
- **Factors:** something you know, have, are. **MFA** combines at least two.
- **Sessions:** stateless (self-contained token like JWT) vs stateful (server stores the session).
  Federated auth (OAuth/OIDC, SAML) lets one identity provider vouch for you to many services.

## Cryptography basics (defensive)

- **Hashing** (one-way): integrity and password storage. Passwords → Argon2id/bcrypt/scrypt with salt.
  Never MD5/SHA1 for passwords. A plain hash without salt is weak to rainbow tables.
- **Symmetric** (one shared key, fast): AES for data at rest/in transit payloads.
- **Asymmetric** (public/private key): TLS handshake, signatures, SSH keys.
- **TLS/HTTPS:** confidentiality + integrity + server authenticity in transit. Always prefer over plaintext.
- **Secrets:** in a secret manager or env vars, never in code or git history. Rotate on exposure.

## Vulnerability references

- **CVE** (cve.org): public ID for one known vulnerability, e.g. `CVE-2024-1234`.
- **NVD** (nvd.nist.gov): CVEs enriched with CVSS scores and affected versions.
- **CWE:** the weakness *type* behind CVEs (see `owasp-cwe.md`).
- No OS or software is free of vulnerabilities; patching is what closes the known ones.
