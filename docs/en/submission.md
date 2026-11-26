# Submission material · awesome-dsh-plugin

[中文](../submission.md)

Material for listing this project in [awesome-dsh-plugin](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin), the data source behind dshmarket. It matches the actual repository; copy any part into the PR.

## 1. Eligibility

| Requirement | This repository |
|---|---|
| `package.json` declares `dsh.bundle` | ✅ `"dsh": { "bundle": { "patch": "./cordis.patch.yml" } }` |
| Real code, not docs only | ✅ `index.js` mounts the bundled skill directory; `skills/` holds the 16-section skill |
| Repository at least 1 day old | Created 2026-11-27; the upstream age gate clears it 24 h later |
| `dsh-plugin` topic | ✅ (plus `deepseek-harness`, `dsh`, `skill`, …) |
| Accurate description | Describes capability and boundaries only; no "fully automatic deployment" claim |
| Exactly one new YAML | ✅ only `data/plugins/KunKun24__autonomous-dev-security-auditor-skills.yml` |

## 2. Registry entry

```yaml
url: https://github.com/KunKun24/autonomous-dev-security-auditor-skills
name: KunKun24/autonomous-dev-security-auditor-skills
category: skill
description:
  en: "Autonomous development and security-audit skill for non-coders: inspects the project, plans, writes code, runs real tests, audits auth and payment logic, then delivers a six-section report."
  zh: "面向编程零基础用户的自主开发与安全审计技能：检查项目、制定方案、编写代码、跑真实测试、审计认证与支付逻辑，最后交付六节报告。"
icon: https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/icon.png
```

`description.en` contains a colon and is quoted as a whole; `zh` is optional.

## 3. Screenshots

| File | Size | Purpose | URL |
|---|---|---|---|
| `cover.png` | 1600×840 | Cover: positioning, loop, report summary | https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/cover.png |
| `loop.png` | 1700×780 | Eight-step loop and the three behavioural rules | https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/loop.png |
| `report.png` | 1440×700 | Six-section report: test results and severity grades | https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/report.png |
| `icon.png` | 512×512 | Market card icon | https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/icon.png |

The index scrapes images from the README; those four are the first images there.

## 4. Links

- Repository: https://github.com/KunKun24/autonomous-dev-security-auditor-skills
- Skill: https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/skills/autonomous-dev-security-auditor/SKILL.md
- Report template: https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/skills/autonomous-dev-security-auditor/templates/REPORT_TEMPLATE.md
- Worked example: https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/skills/autonomous-dev-security-auditor/examples/EXAMPLE_TASK.md
- Security policy: https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/skills/autonomous-dev-security-auditor/SECURITY.en.md
- Manifest: https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/package.json
- Entry point: https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/index.js
- Self-check: https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/scripts/check.py

## 5. Install once listed

```bash
dsh plugin --profile web add autonomous-dev-security-auditor-skills
```

## 6. PR body

```markdown
### Add KunKun24/autonomous-dev-security-auditor-skills

An autonomous development + security-audit skill bundle for DSH, aimed at users who do not code.

- Declares `dsh.bundle.patch` and registers one skill via `applyFilesystemProvider`.
- Ships a 16-section skill, a six-section delivery report template and a worked example.
- Read-only with respect to the audited project; deployment, paid APIs and destructive
  data operations require explicit confirmation.
- Bilingual docs (README / SECURITY / submission note), MIT.

Repository: https://github.com/KunKun24/autonomous-dev-security-auditor-skills

The repository was created on 2026-11-27, so the age gate (`needs 1` day) will clear by
itself; no resubmission is needed.
```

## 7. Safety note

The skill inspects the target project read-only by default; writing files, installing dependencies, changing config, deploying and calling paid APIs all require an explained impact and explicit confirmation. This repository contains no credentials; hostnames, order numbers and paths in the examples are fictional.
