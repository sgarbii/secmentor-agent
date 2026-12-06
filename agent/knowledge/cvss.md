# CVSS 3.1 (Common Vulnerability Scoring System)

Scores a vulnerability's severity from 0.0 to 10.0. SecMentor uses the **base score**
(the flaw itself, not the environment). Official calculator: https://www.first.org/cvss/calculator/3.1
Public CVE scores: https://nvd.nist.gov

## Ratings

| Score | Rating |
|-------|--------|
| 0.0 | None |
| 0.1 – 3.9 | Low |
| 4.0 – 6.9 | Medium |
| 7.0 – 8.9 | High |
| 9.0 – 10.0 | Critical |

## Base metrics

| Metric | Values | Question it answers |
|--------|--------|---------------------|
| AV Attack Vector | N network, A adjacent, L local, P physical | Where must the attacker be? |
| AC Attack Complexity | L low, H high | Are special conditions needed (race, guessing, MitM position)? |
| PR Privileges Required | N none, L low, H high | What account does the attacker need first? |
| UI User Interaction | N none, R required | Must a victim click or open something? |
| S Scope | U unchanged, C changed | Does the impact escape the vulnerable component (e.g. XSS hits the browser, VM escape)? |
| C / I / A | H high, L low, N none | How much confidentiality, integrity, availability is lost? |

Vector format: `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`

## Reference vectors (memorize the shape, not the number)

| Case | Vector | Score |
|------|--------|-------|
| Unauthenticated RCE or SQLi with full DB control | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H | 9.8 Critical |
| Auth bypass reading all data, no write | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N | 7.5 High |
| Reflected XSS | AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N | 6.1 Medium |
| Stored XSS by a logged-in user | AV:N/AC:L/PR:L/UI:R/S:C/C:L/I:L/A:N | 5.4 Medium |
| Unauthenticated DoS of a service | AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | 7.5 High |
| Local privilege escalation to root | AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H | 7.8 High |
| Info disclosure of version banner | AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N | 5.3 Medium |

## Rules for the agent

- Always give the vector. A score without a vector can't be checked.
- Mark computed scores as "(estimate)" unless taken from NVD for a real CVE.
- Don't round into a different rating: 6.9 is Medium, 7.0 is High.
- Misconfigurations still get a vector: score what an attacker gains from them.
