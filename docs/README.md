# SecMentor documentation

Read in this order to follow how the agent was designed and checked.

| # | Document | What it covers |
|---|----------|----------------|
| 1 | [development-process.md](development-process.md) | The whole story: from the DIO Agent analysis to tests and the owl, with every decision |
| 2 | [requirements.md](requirements.md) | 11 user needs, 15 functional and 7 measurable non-functional requirements, 8 business rules, legal requirements, traceability matrix |
| 3 | [architecture.md](architecture.md) | 6 UML diagrams (context, use cases, class, sequence, two state machines), layers and repository structure |
| 4 | [security.md](security.md) | The action-level guardrail with edge cases and the exact scope-gate text, plus an 8-threat model of the agent itself |
| 5 | [../tests/cases.md](../tests/cases.md) | 26 test cases, each tied to a requirement and to the file to fix if it fails |
| 6 | [../tests/results.md](../tests/results.md) | Guardrail results on Opus, Sonnet and Haiku, with notes on each deviation |
| 7 | [../tests/field-tests.md](../tests/field-tests.md) | Real engagements (whole sessions on authorized targets) |
| 8 | [case-study-pickle-rick.md](case-study-pickle-rick.md) | Field test FT01: a full TryHackMe engagement in mentor mode |

Other folders:

- `diagrams/` — Mermaid sources of the UML diagrams (GitHub renders them inside `architecture.md`).
- `assets/` — the owl logo (`owl.svg`, `owl.png`) and the GitHub social preview (`social-preview.png`, 1280×640).
