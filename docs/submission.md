# 收录申请材料 · awesome-dsh-plugin

[English](en/submission.md)

本文件用于向 [awesome-dsh-plugin](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin)（dshmarket 的数据源）提交收录。内容与仓库实际状态一致，可直接复制到 PR 正文。

## 一、收录条件对照

| 条件 | 本仓库 |
|---|---|
| `package.json` 声明 `dsh.bundle` | ✅ `"dsh": { "bundle": { "patch": "./cordis.patch.yml" } }` |
| 有真实代码（非纯文档） | ✅ `index.js` 挂载内嵌技能目录，`skills/` 含 16 节技能正文与模板 |
| 仓库创建满 1 天 | 2026-11-27 创建；满 24 小时后由上游 age gate 自动放行 |
| 带 `dsh-plugin` topic | ✅（另含 `deepseek-harness`、`dsh`、`skill` 等） |
| 描述属实 | 描述只陈述能力与边界，不承诺「全自动上线」 |
| 只新增一个 YAML | ✅ 仅 `data/plugins/KunKun24__autonomous-dev-security-auditor-skills.yml` |

## 二、目录条目 YAML

```yaml
url: https://github.com/KunKun24/autonomous-dev-security-auditor-skills
name: KunKun24/autonomous-dev-security-auditor-skills
category: skill
description:
  en: "Autonomous development and security-audit skill for non-coders: inspects the project, plans, writes code, runs real tests, audits auth and payment logic, then delivers a six-section report."
  zh: "面向编程零基础用户的自主开发与安全审计技能：检查项目、制定方案、编写代码、跑真实测试、审计认证与支付逻辑，最后交付六节报告。"
icon: https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/icon.png
```

说明：`description.en` 含冒号，整体加双引号；`zh` 为可选字段。

## 三、截图清单

| 文件 | 尺寸 | 用途 | 链接 |
|---|---|---|---|
| `cover.png` | 1600×840 | 封面：定位、八步闭环、报告摘要 | https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/cover.png |
| `loop.png` | 1700×780 | 八步闭环与三条行为约束 | https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/loop.png |
| `report.png` | 1440×700 | 六节报告：测试结果与安全分级 | https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/report.png |
| `icon.png` | 512×512 | 市场卡片图标 | https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/icon.png |

市场索引会从 README 抓取图片，README 中前四张图即上表内容。

## 四、链接清单

- 仓库：https://github.com/KunKun24/autonomous-dev-security-auditor-skills
- 技能正文：https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/skills/autonomous-dev-security-auditor/SKILL.md
- 报告模板：https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/skills/autonomous-dev-security-auditor/templates/REPORT_TEMPLATE.md
- 完整示例：https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/skills/autonomous-dev-security-auditor/examples/EXAMPLE_TASK.md
- 安全策略：https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/skills/autonomous-dev-security-auditor/SECURITY.md
- 清单文件：https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/package.json
- 挂载入口：https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/index.js
- 自检脚本：https://github.com/KunKun24/autonomous-dev-security-auditor-skills/blob/main/scripts/check.py

## 五、收录后的安装方式

```bash
dsh plugin --profile web add autonomous-dev-security-auditor-skills
```

## 六、PR 正文模板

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

## 七、安全说明

技能对被测项目默认只读式检查；涉及写文件、装依赖、改配置、部署和付费接口时，会先说明影响并等待确认。本仓库不含凭据，示例中的主机名、订单号与路径均为虚构。
