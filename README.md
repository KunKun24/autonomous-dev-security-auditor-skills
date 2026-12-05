# autonomous-dev-security-auditor-skills · 自主开发与安全审计

[![downloads](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/KunKun24/dsh-plugin-stats/main/badges/autonomous-dev-security-auditor-skills.json)](https://github.com/KunKun24/dsh-plugin-stats)
<p>
  <img alt="DSH plugin" src="https://img.shields.io/badge/DSH-plugin-4cc9f0">
  <img alt="version" src="https://img.shields.io/badge/version-1.0.0-35d0ba">
  <img alt="license" src="https://img.shields.io/badge/license-MIT-blue">
  <img alt="audience" src="https://img.shields.io/badge/面向-编程零基础-8b5cf6">
  <img alt="AIGC" src="https://img.shields.io/badge/AIGC-assisted-ff9f43">
</p>

[**简体中文**](README.md) · [English](README.en.md)

**把一个用大白话说的需求，推进到能跑、能测、能审计、能交付的软件——每一步都留下证据，风险高的地方先问你。**

- 由 TG 困困开源 [@sad1881](https://t.me/sad1881) 困困承接各种业务 欢迎咨询

---

![自主开发与安全审计](https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/cover.png)

## 它做什么

这是一个给 **不会写代码的人** 用的 AI 技能。你把想法说清楚，它负责把技术工作做完：看项目、定方案、写代码、真跑测试、做安全审计、修完再测一遍，最后给一份你看得懂的交付报告。

它和「帮我写个功能」的区别在三件事：

| | 普通代码生成 | 这个技能 |
|---|---|---|
| 进度 | 给一段代码就结束 | 八步闭环，每步有状态和证据 |
| 测试 | 常写「应该可以」 | 跑真实命令，通过/失败/未执行分列 |
| 安全 | 写完再说 | 编码阶段就按认证、越权、注入、支付逻辑过一遍 |

它默认**自主推进**：低风险、可逆的常规开发，在确认过的方案内直接做完，不拿技术细节反复打扰你。

## 八步闭环

![八步闭环](https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/loop.png)

1. **理解需求** — 目标、范围、约束；只问真正影响架构的问题
2. **检查项目** — 目录、框架、依赖、启动与测试方式，文档和代码不一致要指出来
3. **制定方案** — 实现范围、要改哪些文件、测试与审计重点
4. **编写代码** — 沿用现有技术栈，最小范围修改，不做无必要重构
5. **测试验证** — 真跑命令，结果如实记录
6. **安全审计** — 通用检查 + 网站专项 + Telegram Bot 专项，按严重/高危/中危/低危/信息项分级
7. **修复复测** — 最小合理修复，复测受影响链路
8. **交付报告** — 事实、推测、建议分三栏，不混着写

## 它不做什么

这不是一个「全自动上线机器人」。以下动作必须**先说明影响、再取得你的确认**：

| 类别 | 例子 |
|---|---|
| 秘密与凭据 | 读取、复制、打印密钥；把 token 写进代码或日志 |
| 数据 | 删除或批量修改真实数据；改数据库结构 |
| 费用 | 调用付费 API、开新服务器、产生账单的操作 |
| 生产环境 | 部署上线、改线上配置、动真实用户可见的状态 |
| 不可逆操作 | 强制推送、删仓库、覆盖备份 |

它也不会把「构建通过」说成「功能正确」，更不会把静态推测写成「已被利用」。

## 安装

**从插件市场安装**（收录后可用）：

```bash
dsh plugin --profile web add autonomous-dev-security-auditor-skills
```

**从 GitHub 安装**：

```bash
dsh plugin --profile web add github:KunKun24/autonomous-dev-security-auditor-skills
```

**本地源码安装**（改完即时生效）：

```bash
git clone https://github.com/KunKun24/autonomous-dev-security-auditor-skills
dsh plugin --profile web add /绝对路径/autonomous-dev-security-auditor-skills
```

安装后技能自动激活，不需要再手动改配置。确认是否生效：

```bash
dsh --profile web --dump-config | grep -A2 autonomous-dev-security-auditor
```

需要 DSH 0.2.x（`dsh --version` 可查）。

## 使用

装好之后直接用中文说需求，不需要提「用某个技能」：

> 我想做一个 Telegram 机器人，客户发订单号就能查物流，只有客服能改状态。我不会写代码，你看着办。

它会先检查环境（有没有现成项目、用什么语言、能不能跑起来），再用一两句话说明方案和会改哪些文件，然后开始做。中途遇到需要你决定的事（比如「要用哪个数据库」「这个接口要不要钱」），它会用不带术语的话问。

也可以指定只做其中一步：

> 这个项目我不放心，先只做安全审计，别改代码。

## 报告长什么样

![交付报告](https://raw.githubusercontent.com/KunKun24/autonomous-dev-security-auditor-skills/HEAD/docs/images/report.png)

交付报告固定六节，模板在 [`templates/REPORT_TEMPLATE.md`](skills/autonomous-dev-security-auditor/templates/REPORT_TEMPLATE.md)：

1. **需求与范围** — 做了什么、没做什么、为什么
2. **改动清单** — 文件级别，附一句说明
3. **测试报告** — 命令、结果、失败原因、未执行项及原因
4. **安全审计** — 每条含等级、位置、影响、复现条件、修复建议、复测结果
5. **部署与回滚** — 只在获得授权后执行；含备份与回滚步骤
6. **遗留与建议** — 待确认事项、已知限制、下一步建议

安全问题的等级：**严重 / 高危 / 中危 / 低危 / 信息项**。等级说的是影响，不是「我有多确定」；不确定的单独标为待验证。

## 配置

技能本身不需要配置。需要给项目加默认约束时，参考 [`examples/config.example.yml`](examples/config.example.yml)：

```yaml
# 可选：把默认边界写进技能配置
skills:
  autonomous-dev-security-auditor:
    deploy: ask            # ask | never | allow
    paidApis: ask          # 付费接口是否允许直接调用
    reportLanguage: zh     # zh | en
```

## 目录结构

```text
autonomous-dev-security-auditor-skills/
├── package.json                     # DSH bundle 清单
├── cordis.patch.yml                 # 把技能注册进 profile
├── index.js                         # 挂载内嵌技能目录
├── skills/
│   └── autonomous-dev-security-auditor/
│       ├── SKILL.md                 # 技能正文（16 节）
│       ├── SECURITY.md              # 安全边界与报告方式
│       ├── templates/
│       │   └── REPORT_TEMPLATE.md   # 六节交付报告模板
│       └── examples/
│           └── EXAMPLE_TASK.md      # 一个完整示例：订单查询 Bot
├── examples/config.example.yml      # 可选配置示例
├── docs/
│   ├── images/                      # 封面、图标、流程图、报告示例
│   └── submission.md                # 收录申请材料（中英）
└── scripts/check.py                 # 仓库自检
```

## 兼容性

| 项 | 要求 |
|---|---|
| DSH | 0.2.x（`dsh --version`） |
| Node.js | ≥ 20 |
| 平台 | Linux / macOS / Windows（WSL） |
| 项目语言 | 不限制：Python、Node.js、PHP、Go、Java/Kotlin、Rust、C#、Ruby 等 |
| 项目类型 | 网站前后端、管理后台、Telegram Bot / Mini App、API、脚本、数据库维护 |

## 文档

- [技能正文](skills/autonomous-dev-security-auditor/SKILL.md)
- [安全边界](skills/autonomous-dev-security-auditor/SECURITY.md) · [English](skills/autonomous-dev-security-auditor/SECURITY.en.md)
- [报告模板](skills/autonomous-dev-security-auditor/templates/REPORT_TEMPLATE.md)
- [完整示例](skills/autonomous-dev-security-auditor/examples/EXAMPLE_TASK.md)
- [收录申请材料](docs/submission.md) · [English](docs/en/submission.md)

## 开发与自检

```bash
python3 scripts/check.py          # 文件、双语配对、manifest、链接、空白
```

改完技能正文后请保持：

- `SKILL.md` 的 `version` 与 `package.json` 一致；
- `cordis.patch.yml` 注册的 id 与包名一致；
- 中英文档成对存在，路径互相可达。

## License

[MIT](LICENSE) © 2026 KunKun24

## 关于 AIGC

> 本项目的技能正文、文档与配图由 AIGC（AI 生成内容）辅助完成，并经人工逐条审计与整理后发布。
> 我们尽量保证描述与实际行为一致；若你发现文档与技能行为不符，欢迎开 issue 指出，我们会修正。
> 使用本技能生成的代码与报告，仍建议由具备相应经验的人复核后再用于生产环境。
