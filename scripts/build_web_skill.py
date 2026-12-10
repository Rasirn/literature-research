#!/usr/bin/env python3
"""Generate a deterministic, standalone web-readable edition of the skill."""
from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = (
    "research-planning.md", "search-strategy.md", "paper-analysis.md",
    "cross-paper-synthesis.md", "evidence-validation.md", "incremental-research.md",
    "writing-standards.md", "quality-control.md",
)
ASSETS = (
    "research-brief.md", "literature-index.md", "paper-note.md",
    "thematic-review.md", "evidence-matrix.md",
)
RESOURCES = tuple(f"references/{name}" for name in REFERENCES) + tuple(
    f"assets/{name}" for name in ASSETS
)
LOCAL_MD_LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+\.md)\)")


def read_skill(root: Path = ROOT) -> tuple[str, str, str]:
    raw = (root / "SKILL.md").read_text(encoding="utf-8")
    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    if not match:
        raise ValueError("SKILL.md needs YAML frontmatter")
    frontmatter, body = match.groups()
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', frontmatter, re.M)
    if not version:
        raise ValueError('Expected metadata version in the form version: "0.1.0"')
    return frontmatter, body.strip(), version.group(1)


def portable_links(content: str, parent: str = "") -> str:
    def replace(match: re.Match) -> str:
        title, target = match.groups()
        if "://" in target or target.startswith("#"):
            return match.group(0)
        full = (Path(parent) / target).as_posix()
        if full in RESOURCES:
            return f"{title}（见下文 `{full}`）"
        return match.group(0)
    return LOCAL_MD_LINK.sub(replace, content)


def demote_headings(content: str, by: int = 1) -> str:
    # Avoid modifying fenced examples, including Markdown template examples.
    lines = []
    fence = None
    for line in content.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            if fence is None:
                fence = marker.group(1)
            elif marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence):
                fence = None
        if fence is None:
            line = re.sub(r"^(#{1,5})(?= )", lambda m: "#" * min(6, len(m[1]) + by), line)
        lines.append(line)
    return "\n".join(lines)


def render(root: Path = ROOT) -> str:
    _, body, version = read_skill(root)
    sections = [
        f"# Literature Research Skill — 网页端完整规范\n\n版本：{version}",
        "此文件由仓库的 `SKILL.md`、`references/` 和 `assets/` 自动合并。"
        "用户明确要求采用此 Skill 时，将其作为本轮文献调研的工作规范。"
        "按任务选择阶段和所需参考章节；无需安装、执行脚本或另外打开仓库文件。"
        "下文的资源路径仅用于定位本文件中的对应章节。模板仅供组织内容，不需要逐项填写。"
        "若无法读取到文件末尾的完整性标记，不得宣称已加载全部规范。",
        "## 核心工作流（SKILL.md）\n\n" + demote_headings(portable_links(body), 2),
    ]
    for resource in RESOURCES:
        content = (root / resource).read_text(encoding="utf-8").strip()
        parent = str(Path(resource).parent)
        sections.append(f"## `{resource}`\n\n" + demote_headings(portable_links(content, parent), 2))
    sections.append(f"---\n\n**完整性标记：literature-research v{version} · 8 份参考规范 · 5 份模板 · END OF WEB-SKILL**")
    return "\n\n".join(sections) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check without modifying files")
    args = parser.parse_args()
    output = ROOT / "WEB-SKILL.md"
    expected = render()
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != expected:
            print("ERROR: WEB-SKILL.md is missing or stale; run python3 scripts/build_web_skill.py", file=sys.stderr)
            return 1
        print("OK: WEB-SKILL.md matches source files")
    else:
        output.write_text(expected, encoding="utf-8")
        print(f"Generated {output.name} ({len(expected):,} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
