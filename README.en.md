# autonomous-dev-security-auditor-skills · Autonomous Dev & Security Auditor

[![downloads](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/KunKun24/dsh-plugin-stats/main/badges/autonomous-dev-security-auditor-skills.json)](https://github.com/KunKun24/dsh-plugin-stats)
<p>
  <img alt="DSH plugin" src="https://img.shields.io/badge/DSH-plugin-4cc9f0">
  <img alt="version" src="https://img.shields.io/badge/version-1.0.0-35d0ba">
  <img alt="license" src="https://img.shields.io/badge/license-MIT-blue">
  <img alt="audience" src="https://img.shields.io/badge/for-non--coders-8b5cf6">
  <img alt="AIGC" src="https://img.shields.io/badge/AIGC-assisted-ff9f43">
</p>

[中文](README.md) · [**English**](README.en.md)

**Takes a plain-language request all the way to working, tested, audited, deliverable software — with evidence at every step, and a question before anything risky.**

- Open-sourced by TG KunKun [@sad1881](https://t.me/sad1881) — available for all kinds of projects.

---

![Autonomous development and security audit](https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/cover.png)

## What it does

This is an AI skill for **people who do not write code**. Describe what you want; the skill does the technical work: inspect the project, write a plan, write the code, run real tests, perform a security audit, fix and retest, then hand you a delivery report you can actually read.

What separates it from "write me a feature":

| | Typical code generation | This skill |
|---|---|---|
| Progress | stops when code appears | eight-step loop, each step with status and evidence |
| Testing | "should work" | runs real commands; pass / fail / not run listed separately |
| Security | reviewed afterwards, if at all | auth, IDOR, injection and payment logic checked while coding |

It works **autonomously by default**: low-risk, reversible work inside an agreed plan is finished without bothering you with technical trivia.

## The eight-step loop

![Eight-step loop](https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/loop.png)

1. **Understand the request** — goal, scope, constraints; only ask what changes the architecture
2. **Inspect the project** — layout, framework, dependencies, how to build and test; call out doc/code drift
3. **Plan** — what will be implemented, which files change, what to test and audit
4. **Write code** — stay on the existing stack, minimal diff, no gratuitous refactor
5. **Test** — run real commands and record results honestly
6. **Audit** — general, web and Telegram Bot checks, graded critical / high / medium / low / informational
7. **Fix and retest** — smallest reasonable fix, retest the affected paths
8. **Delivery report** — facts, inferences and suggestions kept apart

## What it will not do

This is not a "deploy everything automatically" bot. The following always require **explaining the impact and getting your confirmation first**:

| Area | Examples |
|---|---|
| Secrets | reading, copying or printing keys; writing tokens into code or logs |
| Data | deleting or bulk-editing real data; changing the database schema |
| Cost | paid API calls, new servers, anything that generates a bill |
| Production | deploying, editing live config, changing state real users can see |
| Irreversible | force-push, deleting repositories, overwriting backups |

It also will not call a successful build "functionally correct", or present a static guess as "exploited".

## Install

**From the plugin market** (once listed):

```bash
dsh plugin --profile web add autonomous-dev-security-auditor-skills
```

**From GitHub**:

```bash
dsh plugin --profile web add github:KunKun24/autonomous-dev-security-auditor-skills
```

**From a local checkout** (picks up edits immediately):

```bash
git clone https://github.com/KunKun24/autonomous-dev-security-auditor-skills
dsh plugin --profile web add /absolute/path/autonomous-dev-security-auditor-skills
```

The skill activates automatically after install — no manual config edit. Verify:

```bash
dsh --profile web --dump-config | grep -A2 autonomous-dev-security-auditor
```

Requires DSH 0.2.x (`dsh --version`).

## Usage

After install, just describe the task in plain language — no need to name the skill:

> I want a Telegram bot where a customer sends an order number and gets the shipping status. Only support staff can change the status. I don't code — you decide how.

It first inspects the environment (existing project, language, whether it runs), then states the plan and the files it will touch in one or two sentences before starting. When a decision is genuinely yours (which database, whether an API costs money), it asks without jargon.

You can also scope it to one step:

> I don't trust this project. Audit only — do not change code.

## The report

![Delivery report](https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/report.png)

Six fixed sections, template at [`templates/REPORT_TEMPLATE.md`](skills/autonomous-dev-security-auditor/templates/REPORT_TEMPLATE.md):

1. **Scope** — what was done, what was not, and why
2. **Changes** — file level, one line each
3. **Tests** — command, result, failure reason, what was not run and why
4. **Security audit** — each item with grade, location, impact, reproduction, fix, retest result
5. **Deploy and rollback** — only after authorization; includes backup and rollback steps
6. **Open items** — pending decisions, known limits, next steps

Grades are **critical / high / medium / low / informational**: they describe impact, not confidence. Anything unproven is marked as needing validation.

## Configuration

The skill needs no configuration. To set project-level defaults, see [`examples/config.example.yml`](examples/config.example.yml):

```yaml
skills:
  autonomous-dev-security-auditor:
    deploy: ask            # ask | never | allow
    paidApis: ask          # may it call paid APIs directly
    reportLanguage: zh     # zh | en
```

## Layout

```text
autonomous-dev-security-auditor-skills/
├── package.json                     # DSH bundle manifest
├── cordis.patch.yml                 # registers the skill in a profile
├── index.js                         # mounts the bundled skill directory
├── skills/
│   └── autonomous-dev-security-auditor/
│       ├── SKILL.md                 # the skill itself (16 sections)
│       ├── SECURITY.md              # boundaries and disclosure
│       ├── templates/REPORT_TEMPLATE.md
│       └── examples/EXAMPLE_TASK.md # order-lookup bot, end to end
├── examples/config.example.yml
├── docs/
│   ├── images/                      # cover, icon, loop, report cards
│   └── submission.md                # market submission material
└── scripts/check.py                 # repository self-check
```

## Compatibility

| Item | Requirement |
|---|---|
| DSH | 0.2.x (`dsh --version`) |
| Node.js | ≥ 20 |
| Platform | Linux / macOS / Windows (WSL) |
| Project language | Any: Python, Node.js, PHP, Go, Java/Kotlin, Rust, C#, Ruby |
| Project type | Web front/back end, admin panel, Telegram Bot / Mini App, API, scripts, databases |

## Docs

- [The skill itself](skills/autonomous-dev-security-auditor/SKILL.md)
- [Security policy](skills/autonomous-dev-security-auditor/SECURITY.en.md) · [中文](skills/autonomous-dev-security-auditor/SECURITY.md)
- [Report template](skills/autonomous-dev-security-auditor/templates/REPORT_TEMPLATE.md)
- [Worked example](skills/autonomous-dev-security-auditor/examples/EXAMPLE_TASK.md)
- [Submission material](docs/en/submission.md) · [中文](docs/submission.md)

## Development and self-check

```bash
python3 scripts/check.py          # files, bilingual pairs, manifest, links, whitespace
```

When editing the skill, keep:

- `version` in `SKILL.md` equal to the one in `package.json`;
- the id in `cordis.patch.yml` equal to the package name;
- Chinese and English docs paired, with working relative links.

## License

[MIT](LICENSE) © 2026 KunKun24

## About AIGC

> The skill text, documentation and images in this project were produced with AIGC (AI-generated content) assistance and reviewed section by section by a human before release.
> We aim to keep the description faithful to the behaviour; if the docs and the skill disagree, please open an issue and we will fix it.
> Code and reports produced by this skill should still be reviewed by someone with the relevant experience before production use.
