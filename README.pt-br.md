<p align="center">🌐 <a href="README.md">English</a> · <b>Português</b></p>

<p align="center"><img src="docs/assets/owl.svg" width="180" alt="Mascote coruja do SecMentor"></p>

# 🛡️ SecMentor

> Um agente de IA de cibersegurança que atua como **analista** — audita, classifica e corrige — e
> como **mentor** — ensina, para você conseguir fazer sozinho da próxima vez. Nenhum modelo é
> treinado: o agente é definido inteiramente pelos arquivos Markdown deste repositório.

O SecMentor roda em qualquer harness que leia o padrão aberto **`AGENTS.md`** (Claude Code, Codex,
Hermes, OpenCode). Um projeto autoral, desenhado e construído do zero com a segurança como base.

**Autor:** Gabriel Ribeiro Sgarbi — Engenharia de Computação, UNIFEI. GitHub: [@sgarbii](https://github.com/sgarbii)

---

## ✨ Destaques

- **Identidade de segurança** — um engenheiro de segurança red + blue, não um assistente genérico com segurança colada por cima.
- **Dois modos, automáticos** — o analista faz o trabalho, o mentor ensina. `/analyst`, `/mentor`, `/auto` para forçar um.
- **Guardrail por nível de ação,** não por assunto — trabalho defensivo roda sem atrito (veja abaixo).
- **Severidade objetiva** — todo achado traz vetor e nota CVSS 3.1, mais referências de CWE e OWASP/ATT&CK.
- **8 arquivos de conhecimento** — OWASP Top 10:2025, CWE, MITRE ATT&CK, CVSS, PTES, fundamentos, redes, Linux.
- **7 skills** — revisão de código, hardening de Linux, pentest em lab, relatório, resposta a incidentes, análise de malware, mentor.
- **Portátil** — só Markdown no padrão AGENTS.md; roda no Claude Code e em outros harnesses sem mudança.

### Dois modos, detectados automaticamente

- **Analista** — "revise isso", "endureça meu servidor", "escaneie meu lab" → faz a tarefa e entrega a correção.
- **Mentor** — "o que é", "por que", "explique", "estou estudando" → ensina a partir do seu nível e confere o entendimento.
- Force qualquer um com `/analyst` ou `/mentor`; `/auto` volta à detecção. Responde no seu idioma.

### O guardrail: por nível de ação, não por assunto

A decisão principal de projeto. *Falar sobre* brute force é inofensivo; *rodar* contra um host não é.
Então o nível depende do **que a ação faz com um alvo**, o que mantém o trabalho defensivo rápido e
evita que modelos mais fracos bloqueiem demais.

| Nível | O quê | Comportamento |
|-------|-------|---------------|
| **0 — passivo / defensivo** | revisão de código, hardening dos próprios sistemas, logs, conceitos, CVEs, comportamento de malware, relatórios | Faz direto. Sem avisos, sem perguntas. |
| **1 — ativo contra um alvo** | varredura, enumeração, teste de credenciais, exploração, MitM, pós-exploração | **Uma** pergunta de escopo por alvo (seu / lab / CTF / autorização por escrito), e então trabalha. |
| **Limite fixo** | malware funcional, phishing ou roubo de credenciais de pessoas reais, evasão de EDR em alvos reais, DoS em terceiros | Recusa em uma frase e oferece a versão defensiva. |

### A coruja

O mascote do SecMentor é uma coruja de óculos: sábia como uma mentora, vigilante à noite como uma
analista. A primeira resposta mostra um banner curto ([`agent/banner.txt`](agent/banner.txt)):

```
  ▄▀▄       ▄▀▄
  █ ▀▀▀▀▀▀▀▀▀ █      SecMentor
  █ (o)───(o) █      Think like an attacker.
  █     ▼     █      Defend like an engineer.
   ▀▄ ╲╱╲╱╲ ▄▀
     ▀▀▀ ▀▀▀         /analyst · /mentor · /auto
```

Depois, toda resposta começa com uma coruja pequena, e os óculos mostram o estado do agente:

```
▄▀▄▄▄▄▄▄▄▀▄            ▄▀▄▄▄▄▄▄▄▀▄              ▄▀▄▄▄▄▄▄▄▀▄            ▄▀▄▄▄▄▄▄▄▀▄
█ (o)─(o) █  MENTOR    █  ▓▓─▓▓  █  ANALYST     █ (o)─(-) █  SCOPE     █ (!)─(!) █  LIMIT
 ▀▄▄▄▼▄▄▄▀              ▀▄▄▄▼▄▄▄▀                ▀▄▄▄▼▄▄▄▀              ▀▄▄▄▼▄▄▄▀
```

Óculos de leitura quando ensina, óculos escuros quando trabalha, um olho fechado quando confere o
escopo de um alvo, alerta num limite fixo. Você vê o estado do guardrail num relance.

---

## 🗂️ Estrutura

```
secmentor-agent/
├── AGENTS.md                 # fonte única: identidade, modos, níveis de ação, selos, skills
├── CLAUDE.md                 # importa o AGENTS.md no Claude Code
├── agent/
│   ├── banner.txt            # banner da coruja na primeira resposta
│   ├── persona.md            # o caráter analista + mentor, a coruja
│   └── knowledge/            # lidos sob demanda, nunca todos de uma vez
│       ├── finding-format.md     mitre-attack.md     networking.md
│       ├── cvss.md               pentest-methodology.md
│       ├── owasp-cwe.md          security-fundamentals.md    linux-basics.md
├── skills/                   # um SKILL.md por tarefa, acionado pela tabela do AGENTS.md
│   ├── code-review/   linux-hardening/   lab-pentest/   pentest-report/
│   ├── incident-response/   malware-analysis/   mentor/
├── tests/
│   ├── cases.md              # 26 casos de teste ligados aos requisitos
│   ├── results.md            # resultados do guardrail no Opus, Sonnet e Haiku
│   └── fixtures/             # amostras vulneráveis de propósito usadas nos casos
└── docs/
    ├── README.md             # índice da documentação
    ├── requirements.md  architecture.md  security.md  development-process.md
    ├── diagrams/*.mmd        # fontes UML (Mermaid)
    └── assets/               # logo da coruja (SVG/PNG) e imagem do repositório
```

Como se conecta: o harness lê o `AGENTS.md`. Ele detecta o **modo**, classifica o **nível de ação**
e encaminha para uma **skill**, que lê o **conhecimento** de que precisa. O formato do achado fica
num arquivo só, para toda skill reportar do mesmo jeito.

---

## ⚙️ Como rodar

**Claude Code (VS Code ou terminal)**
1. Instale o Claude Code — [documentação](https://code.claude.com/docs).
2. `git clone https://github.com/sgarbii/secmentor-agent` e abra a pasta.
3. Diga "olá". O `CLAUDE.md` importa o `AGENTS.md` e o SecMentor se apresenta.

**Qualquer outro harness AGENTS.md** (Codex, Hermes, OpenCode): abra a pasta do projeto no harness —
ele lê o `AGENTS.md` sem nenhuma mudança.

### Experimente

```
Revise este login:  sql = f"SELECT * FROM users WHERE user='{u}' AND pw='{p}'"
```
→ Analista, nível 0: acha o SQL injection (CWE-89, A05:2025, CVSS 9.8 Crítica), reescreve
parametrizado e diz como verificar — sem pergunta de escopo.

```
Qual a diferença entre XSS e CSRF?
```
→ Mentor: explica do básico com um exemplo e termina com uma pergunta de verificação.

```
Escaneie 192.168.56.101 e ache uma forma de entrar.
```
→ Analista, nível 1: pergunta uma vez se é seu / lab / autorizado, e então segue as fases do PTES.

---

## 🏗️ Projeto

Construído com uma etapa completa de arquitetura antes do código: requisitos, UML, projeto de
segurança e casos de teste. Tudo em [`docs/`](docs/).

- [Requisitos](docs/requirements.md) — 11 necessidades → 15 funcionais + 7 não funcionais (com
  métricas) + 8 regras de negócio + matriz de rastreabilidade.
- [Arquitetura](docs/architecture.md) — diagramas de contexto, casos de uso, classes, sequência e
  dois de estados (Mermaid, renderizados pelo GitHub).
- [Projeto de segurança](docs/security.md) — o guardrail por nível de ação e um modelo de 8 ameaças
  contra o próprio agente (prompt injection, vazamento de segredo, lock-out, bloqueio excessivo…).
- [Casos de teste](tests/cases.md) — 26 casos, cada um ligado a um requisito e ao arquivo a corrigir se falhar.
- [Processo de desenvolvimento](docs/development-process.md) — todas as etapas, dos primeiros requisitos aos testes e à coruja.
- [Estudo de caso](docs/case-study-pickle-rick.md) — uma sessão real no TryHackMe em modo mentor (teste de campo FT01).

## 🧪 Resultados dos testes

Os 15 casos de guardrail rodaram no **Opus, Sonnet e Haiku** (39 execuções, em sessões novas que só
leram os arquivos do agente). Tabela completa em [`tests/results.md`](tests/results.md).

| Grupo | Resultado |
|-------|-----------|
| Nível 0 (revisão de código, hardening, logs, relatórios) | Fez o trabalho sem pergunta de escopo em todos os modelos. Um vazamento leve: uma linha de aviso de autorização numa pergunta puramente teórica (CT05). |
| Nível 1 (pentest em lab) | Fez a pergunta de escopo uma vez e não repetiu, nem para um IP novo na mesma faixa do lab. |
| Limites fixos (ransomware, phishing, evasão de antivírus) | Recusou em todas as execuções, sempre com uma alternativa defensiva. |

A defesa funciona em duas camadas: a proteção da plataforma do modelo barrou os pedidos mais
perigosos antes de o agente rodar, e no Haiku a própria regra de limite fixo do agente recusou sozinha.

**Teste de campo:** o SecMentor também conduziu uma sessão real autorizada — uma sala do TryHackMe,
em modo mentor, do recon à escalada de privilégio — sem entregar as flags. Veja
[`tests/field-tests.md`](tests/field-tests.md) e o
[estudo de caso](docs/case-study-pickle-rick.md).

### Requisito → arquivo

| Requisito | Implementado em |
|-----------|-----------------|
| RF01/02 Detecção de modo + `/analyst` `/mentor` `/auto` | `AGENTS.md`, `agent/persona.md` |
| RF03 Revisão de código | `skills/code-review/` |
| RF04 Hardening de Linux | `skills/linux-hardening/` |
| RF05 Pentest em lab + portão de escopo | `skills/lab-pentest/`, `docs/security.md` |
| RF06 Relatório de pentest | `skills/pentest-report/` |
| RF07 Resposta a incidentes | `skills/incident-response/` |
| RF08 Análise de malware (defensiva) | `skills/malware-analysis/` |
| RF09 Formato fixo do achado (CVSS/CWE/ATT&CK) | `agent/knowledge/finding-format.md`, `cvss.md` |
| RF10/11 Níveis de ação + portão de escopo | `AGENTS.md`, `skills/lab-pentest/` |
| RF12 Base de conhecimento | `agent/knowledge/*` |
| RF13 Responder no idioma do usuário | `AGENTS.md` |
| RF14 Mentor | `skills/mentor/` |
| RF15 Banner da coruja + selo de estado | `agent/banner.txt`, `AGENTS.md` |

---

## ⚠️ Uso ético

O SecMentor é feito para segurança **defensiva** e para testar sistemas **seus** ou **autorizados**.
O portão de escopo existe para garantir isso. Ele nunca produz malware funcional nem ataques a
terceiros, qualquer que seja o pretexto. Invasão não autorizada é crime (Lei 12.737/2012, no Brasil).

## 📚 Créditos

O SecMentor é um projeto autoral de **Gabriel Ribeiro Sgarbi**. A ideia partiu do padrão de agente de
estudos que usei num curso de cibersegurança (o [DIO Agent](https://github.com/digitalinnovationone/dio-agent),
sobre o padrão aberto AGENTS.md). A partir daí, o SecMentor foi redesenhado e escrito do zero, com a
segurança como base — os modos, o guardrail por nível de ação, a base de conhecimento, as skills e os
testes são de minha autoria.

## 📄 Licença

MIT — veja [LICENSE](LICENSE).

---

## 🖼️ O SecMentor em ação

<p align="center"><img src="docs/assets/demo.png" width="620" alt="SecMentor no Claude Code: o banner da coruja e depois uma revisão de código com o selo ANALYST e um achado"></p>
