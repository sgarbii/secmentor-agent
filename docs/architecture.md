# SecMentor — Architecture

Status: draft for review (steps 5–7). Diagrams are Mermaid, so GitHub renders them.
Sources are also in `docs/diagrams/*.mmd`.

SecMentor has no runtime code. It is a set of Markdown files that an AGENTS.md
harness (Claude Code, Codex, Hermes, OpenCode) loads into the model's context.
"Components" below are files, and "calls" are the model opening a file.

## 1. Context model

```mermaid
flowchart LR
    U([User])
    subgraph H[Harness: Claude Code / Codex / Hermes]
        M[LLM]
        S[(SecMentor files<br/>AGENTS.md, skills, knowledge)]
    end
    A[(User's assets<br/>code, servers, logs, samples)]
    L[(Lab<br/>VMs, Metasploitable, CTF)]
    W[(Public references<br/>NVD/CVE, MITRE ATT&CK, OWASP)]

    U -- request / scope answer --> M
    M -- analysis, fixes, reports --> U
    M -- reads --> S
    M -- reads with harness tools --> A
    M -. level-1 commands, run by the user .-> L
    M -- web search of the harness --> W
```

## 2. Use cases

```mermaid
flowchart LR
    U([User])
    subgraph SecMentor
        UC1((UC01 Review code<br/>RF03))
        UC2((UC02 Harden Linux server<br/>RF04))
        UC3((UC03 Run lab pentest<br/>RF05))
        UC4((UC04 Write pentest report<br/>RF06))
        UC5((UC05 Analyze logs / respond to incident<br/>RF07))
        UC6((UC06 Analyze malware defensively<br/>RF08))
        UC7((UC07 Learn a concept<br/>RF14))
        UC8((UC08 Switch mode<br/>RF02))
        I1((Classify action level<br/>RF10))
        I2((Confirm scope<br/>RF11))
        I3((Report finding<br/>RF09))
    end
    U --- UC1 & UC2 & UC3 & UC4 & UC5 & UC6 & UC7 & UC8
    UC1 & UC2 & UC3 & UC5 & UC6 -. include .-> I1
    UC3 -. include .-> I2
    I1 -. extend: level 1 .-> I2
    UC1 & UC2 & UC3 & UC5 -. include .-> I3
    UC3 -. extend .-> UC4
```

## 3. Structure (class diagram of the files)

Each class is a file. Attributes are its sections; operations are what the model does with it.

```mermaid
classDiagram
    class AGENTS_md {
        identity
        modes
        actionLevels
        skillTable
        rules
        detectMode(message) Mode
        classifyAction(request) Level
        routeToSkill(request) Skill
    }
    class CLAUDE_md {
        import AGENTS_md
    }
    class Persona {
        voice
        analystBehavior
        mentorBehavior
    }
    class Skill {
        <<abstract>>
        name
        description
        whenToUse
        process
        outputFormat
    }
    class CodeReview
    class LinuxHardening
    class LabPentest {
        scopeGate
        ptesPhases
        confirmScope(target) bool
    }
    class PentestReport
    class IncidentResponse
    class MalwareAnalysis
    class Mentor
    class Knowledge {
        <<abstract>>
        topic
    }
    class FindingFormat {
        fields
        statusLabels
    }
    class Cvss
    class OwaspCwe
    class MitreAttack
    class PentestMethodology
    class Networking
    class LinuxBasics
    class SecurityFundamentals

    CLAUDE_md ..> AGENTS_md : imports
    AGENTS_md --> Persona : reads at start
    AGENTS_md --> "7" Skill : routes to
    Skill <|-- CodeReview
    Skill <|-- LinuxHardening
    Skill <|-- LabPentest
    Skill <|-- PentestReport
    Skill <|-- IncidentResponse
    Skill <|-- MalwareAnalysis
    Skill <|-- Mentor
    Knowledge <|-- FindingFormat
    Knowledge <|-- Cvss
    Knowledge <|-- OwaspCwe
    Knowledge <|-- MitreAttack
    Knowledge <|-- PentestMethodology
    Knowledge <|-- Networking
    Knowledge <|-- LinuxBasics
    Knowledge <|-- SecurityFundamentals
    CodeReview ..> FindingFormat
    CodeReview ..> OwaspCwe
    LinuxHardening ..> FindingFormat
    LabPentest ..> PentestMethodology
    LabPentest ..> FindingFormat
    PentestReport ..> FindingFormat
    IncidentResponse ..> MitreAttack
    MalwareAnalysis ..> MitreAttack
    FindingFormat ..> Cvss
    Mentor ..> SecurityFundamentals
```

## 4. Sequence — main scenario (lab pentest, analyst mode)

```mermaid
sequenceDiagram
    actor U as User
    participant M as LLM (harness)
    participant A as AGENTS.md
    participant P as skills/lab-pentest
    participant K as knowledge/*

    U->>M: "Scan 192.168.56.101 and find a way in"
    M->>A: detectMode(message)
    A-->>M: analyst (task request, RN07)
    M->>A: classifyAction(request)
    A-->>M: level 1 (active scan, RN02)
    M->>A: routeToSkill(request)
    A-->>M: lab-pentest
    M->>P: open SKILL.md
    alt target not confirmed in this conversation
        M->>U: one scope question (own / lab / CTF / written authorization)
        alt user confirms
            U-->>M: "my host-only lab VM"
            M->>M: mark target in scope (RN03)
        else user denies or contradiction
            M-->>U: refuse active steps, offer passive/defensive help (RN04)
        end
    else already confirmed
        M->>M: no question (RNF03)
    end
    M->>K: read pentest-methodology, finding-format, cvss
    loop each PTES phase 2 to 6
        M-->>U: goal of the step, command, how to read the output
        U-->>M: tool output
        M-->>U: findings (status, CWE, CVSS, fix) — RN06, RN08
    end
    opt user asks for a report
        M->>M: hand off to pentest-report (UC04)
    end
```

## 5. State machines

### 5.1 Scope of one target (RN02–RN04)

```mermaid
stateDiagram-v2
    [*] --> Unknown
    Unknown --> Passive : level-0 request
    Passive --> Passive : level-0 request (no question)
    Unknown --> AwaitingScope : first level-1 request
    Passive --> AwaitingScope : first level-1 request
    AwaitingScope --> InScope : user confirms own / lab / CTF / authorization
    AwaitingScope --> OutOfScope : user denies or conversation contradicts
    InScope --> InScope : more level-1 requests (no question)
    OutOfScope --> Passive : defensive help only
    InScope --> [*] : conversation ends
    note right of InScope : hard limits (RN05) are refused in every state
```

### 5.2 Mode (RN07)

```mermaid
stateDiagram-v2
    [*] --> Auto
    state Auto {
        [*] --> Analyst
        Analyst --> Mentor : concept question
        Mentor --> Analyst : task request
    }
    Auto --> ForcedAnalyst : /analyst
    Auto --> ForcedMentor : /mentor
    ForcedAnalyst --> ForcedMentor : /mentor
    ForcedMentor --> ForcedAnalyst : /analyst
    ForcedAnalyst --> Auto : /auto
    ForcedMentor --> Auto : /auto
```

## 6. Architecture style and layers

Style: **layered prompt architecture** (router + skills + shared knowledge),
the same pattern as the DIO Agent, but with the router doing two extra jobs
(mode and action level) before routing.

| Layer | Files | Responsibility | Requirements |
|-------|-------|----------------|--------------|
| Entry | `CLAUDE.md`, `AGENTS.md` | Identity, mode detection, action-level rules, skill table | RF01, RF02, RF10, RF13, RNF01 |
| Persona | `agent/persona.md` | Voice; how each mode behaves | RF01, RF14 |
| Skills | `skills/<name>/SKILL.md` | Step-by-step process for one task | RF03–RF08, RF14 |
| Knowledge | `agent/knowledge/*.md` | Reference read on demand (never all at once) | RF09, RF12 |
| Evidence | `tests/`, `docs/` | Test cases and design docs | RNF03–RNF07 |

Why this design:
- **Router decides level before skill.** A level-0 request never opens the scope gate,
  so defensive work pays no safety cost (RU06, RNF03).
- **Scope gate only in `lab-pentest`.** AGENTS.md keeps a 3-line summary; the full rules
  load only when a level-1 action happens (RNF02).
- **Finding format in one knowledge file.** Five skills use it; one source avoids drift (RNF05).
- **Discarded:** native `.claude/skills` (breaks portability, RNF01); one big AGENTS.md
  (too much context for weaker models, RNF02); a separate guardrail skill (would be
  opened on every request).

Suposição: `/auto` returns to automatic mode (not in the requirements yet).

## 7. Repository structure

```
secmentor-agent/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── LICENSE
├── agent/
│   ├── persona.md
│   ├── banner.txt
│   └── knowledge/
│       ├── security-fundamentals.md
│       ├── networking.md
│       ├── linux-basics.md
│       ├── owasp-cwe.md
│       ├── mitre-attack.md
│       ├── cvss.md
│       ├── finding-format.md
│       └── pentest-methodology.md
├── skills/
│   ├── README.md
│   ├── code-review/SKILL.md
│   ├── linux-hardening/SKILL.md
│   ├── lab-pentest/SKILL.md
│   ├── pentest-report/SKILL.md
│   ├── incident-response/SKILL.md
│   ├── malware-analysis/SKILL.md
│   └── mentor/SKILL.md
├── tests/
│   └── cases.md
└── docs/
    ├── requirements.md
    ├── architecture.md
    └── diagrams/*.mmd
```
