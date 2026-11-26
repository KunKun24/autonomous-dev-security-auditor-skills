#!/usr/bin/env python3
"""Repository self-check: files, bilingual pairs, manifest, links, whitespace.

Zero dependencies. Run from the repository root:

    python3 scripts/check.py [--root .]

Exit code 0 when everything passes, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

NAME = "autonomous-dev-security-auditor-skills"
SKILL_NAME = "autonomous-dev-security-auditor"
SKILL_DIR = f"skills/{SKILL_NAME}"

REQUIRED = [
    "package.json",
    "cordis.patch.yml",
    "index.js",
    "LICENSE",
    "README.md",
    "README.en.md",
    "CHANGELOG.md",
    ".gitignore",
    "examples/config.example.yml",
    "scripts/check.py",
    ".github/workflows/docs.yml",
    "docs/submission.md",
    "docs/en/submission.md",
    f"{SKILL_DIR}/SKILL.md",
    f"{SKILL_DIR}/SECURITY.md",
    f"{SKILL_DIR}/SECURITY.en.md",
    f"{SKILL_DIR}/templates/REPORT_TEMPLATE.md",
    f"{SKILL_DIR}/examples/EXAMPLE_TASK.md",
]

# Pairs of (Chinese, English) documents that must both exist and link to each other.
PAIRS = [
    ("README.md", "README.en.md"),
    (f"{SKILL_DIR}/SECURITY.md", f"{SKILL_DIR}/SECURITY.en.md"),
    ("docs/submission.md", "docs/en/submission.md"),
]

# Binary assets: checked for existence only.
BINARY = [
    "docs/images/cover.png",
    "docs/images/icon.png",
    "docs/images/loop.png",
    "docs/images/report.png",
]

SKILL_SECTIONS = [
    "## 角色与目标",
    "## 1. 基本原则",
    "## 2. 需求分析",
    "## 3. 项目检查",
    "## 4. 方案与计划",
    "## 5. 凭据与配置",
    "## 6. 文件、数据与操作安全",
    "## 7. 编码实施",
    "## 8. 测试与验证",
    "## 9. 安全审计",
    "## 10. 修复与复测",
    "## 11. Telegram Bot 开发",
    "## 12. 网站开发",
    "## 13. 部署与上线",
    "## 14. 交付报告",
    "## 15. 沟通方式",
    "## 16. 标准流程",
]

SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

failures: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)


def read(root: Path, rel: str) -> str | None:
    path = root / rel
    if not path.is_file():
        fail(f"missing file: {rel}")
        return None
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        fail(f"cannot read {rel}: {exc}")
        return None


def check_required(root: Path) -> None:
    for rel in REQUIRED:
        read(root, rel)
    for rel in BINARY:
        if not (root / rel).is_file():
            fail(f"missing file: {rel}")


def check_pairs(root: Path) -> None:
    for zh, en in PAIRS:
        a, b = read(root, zh), read(root, en)
        if a is not None and os.path.basename(en) not in a:
            fail(f"{zh} does not link to {en}")
        if b is not None and os.path.basename(zh) not in b:
            fail(f"{en} does not link to {zh}")


def check_manifest(root: Path) -> None:
    raw = read(root, "package.json")
    if raw is None:
        return
    try:
        pkg = json.loads(raw)
    except json.JSONDecodeError as exc:
        fail(f"package.json is not valid JSON: {exc}")
        return

    for key in ("name", "version", "description", "license", "type", "main"):
        if not pkg.get(key):
            fail(f"package.json: missing {key}")
    if pkg.get("name") != NAME:
        fail(f"package.json: name must be {NAME}")
    if not SEMVER.match(str(pkg.get("version", ""))):
        fail("package.json: version must be semver")
    if pkg.get("type") != "module":
        fail('package.json: type must be "module"')
    if pkg.get("main") != "index.js":
        fail('package.json: main must be "index.js"')

    for rel in pkg.get("files", []):
        target = root / rel.rstrip("/")
        if not target.exists():
            fail(f"package.json: files entry does not exist: {rel}")

    bundle = (pkg.get("dsh") or {}).get("bundle") or {}
    patch = bundle.get("patch")
    if not patch:
        fail("package.json: dsh.bundle.patch is required")
    elif not (root / patch).is_file():
        fail(f"package.json: dsh.bundle.patch points at a missing file: {patch}")

    peers = pkg.get("peerDependencies") or {}
    if "@deepseek-ai/dsh-skill-filesystem" not in peers:
        fail("package.json: peerDependencies must declare @deepseek-ai/dsh-skill-filesystem")
    if "engines" in pkg and "dsh" in (pkg["engines"] or {}):
        fail("package.json: do not constrain engines.dsh (installation rejects mismatches)")

    skill_md = read(root, f"{SKILL_DIR}/SKILL.md")
    if skill_md:
        match = re.search(r"^version:\s*(\S+)\s*$", skill_md, re.MULTILINE)
        if not match:
            fail("SKILL.md: frontmatter has no version")
        elif match.group(1) != pkg.get("version"):
            fail(
                f"version drift: SKILL.md {match.group(1)} vs package.json {pkg.get('version')}"
            )

    patch_raw = read(root, "cordis.patch.yml") if patch else None
    if patch_raw:
        if f"id: {NAME}" not in patch_raw:
            fail("cordis.patch.yml: does not register the package id")
        if f"name: '{NAME}'" not in patch_raw and f'name: "{NAME}"' not in patch_raw:
            fail("cordis.patch.yml: does not reference the package name")


def check_frontmatter(root: Path) -> None:
    text = read(root, f"{SKILL_DIR}/SKILL.md")
    if text is None:
        return
    if not text.startswith("---\n"):
        fail("SKILL.md: must start with YAML frontmatter")
        return
    end = text.find("\n---", 4)
    if end == -1:
        fail("SKILL.md: frontmatter is not closed")
        return
    fm = text[4:end]
    for key in ("name:", "description:", "version:", "license:"):
        if key not in fm:
            fail(f"SKILL.md: frontmatter missing {key}")
    match = re.search(r"^name:\s*(\S+)\s*$", fm, re.MULTILINE)
    if match and match.group(1) != SKILL_NAME:
        fail(f"SKILL.md: name must be {SKILL_NAME}")
    match = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
    if match:
        size = len(match.group(1).strip())
        if not 60 <= size <= 1024:
            fail(f"SKILL.md: description is {size} chars (expected 60-1024)")


def check_skill_sections(root: Path) -> None:
    text = read(root, f"{SKILL_DIR}/SKILL.md")
    if text is None:
        return
    for heading in SKILL_SECTIONS:
        if heading not in text:
            fail(f"SKILL.md: missing section {heading}")


def check_links(root: Path) -> None:
    for path in root.rglob("*.md"):
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            fail(f"cannot read {rel}: {exc}")
            continue
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = (path.parent / clean).resolve()
            if not resolved.exists():
                fail(f"{rel}: broken link {target}")


def check_whitespace(root: Path) -> None:
    suffixes = {".md", ".py", ".js", ".yml", ".yaml", ".json"}
    skip_dirs = {".git", "node_modules", "docs/images"}
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix not in suffixes:
            continue
        rel = path.relative_to(root).as_posix()
        if any(part in skip_dirs for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            fail(f"cannot read {rel}: {exc}")
            continue
        if "\t" in text:
            fail(f"{rel}: contains a tab")
        for number, line in enumerate(text.splitlines(), 1):
            if line != line.rstrip():
                fail(f"{rel}:{number}: trailing whitespace")
        if text and not text.endswith("\n"):
            fail(f"{rel}: missing final newline")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    check_required(root)
    check_pairs(root)
    check_manifest(root)
    check_frontmatter(root)
    check_skill_sections(root)
    check_links(root)
    check_whitespace(root)

    if failures:
        for item in failures:
            print(f"FAIL {item}")
        print(f"{len(failures)} problem(s)")
        return 1
    print(
        f"OK: {len(REQUIRED) + len(BINARY)} required files, {len(PAIRS)} bilingual pairs, "
        "manifest, links and whitespace clean"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
