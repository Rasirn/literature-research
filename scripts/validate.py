#!/usr/bin/env python3
"""Dependency-free structural validation for this repository's Skill format."""
from pathlib import Path
import re
import sys
from build_web_skill import ROOT, RESOURCES, render, read_skill


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        frontmatter, body, version = read_skill(root)
    except (OSError, ValueError) as exc:
        return [str(exc)]
    # Intentionally checks the simple YAML layout used by this repository,
    # not an arbitrary YAML schema or the official Agent Skills validator.
    name = re.search(r"^name: (.+)$", frontmatter, re.M)
    description = re.search(r"^description: (.+)$", frontmatter, re.M)
    if not name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name[1]) or len(name[1]) > 64:
        errors.append("Invalid Skill name")
    elif name[1] != root.name:
        errors.append(f"Skill directory must be named {name[1]!r}; got {root.name!r}")
    if not description or not 1 <= len(description[1].strip()) <= 1024:
        errors.append("Description must contain 1–1024 characters")
    if len((root / "SKILL.md").read_text(encoding="utf-8").splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines")
    discovered = {p.relative_to(root).as_posix() for folder in ("references", "assets")
                  for p in (root / folder).glob("*.md")}
    if discovered != set(RESOURCES):
        errors.append(f"Resource list mismatch; missing={set(RESOURCES)-discovered}, extra={discovered-set(RESOURCES)}")
    for rel in RESOURCES:
        if f"]({rel})" not in body:
            errors.append(f"Resource not linked from SKILL.md: {rel}")
    link = re.compile(r"\[[^\]\n]+\]\(([^)\s]+\.(?:md|bib|svg|png))(?:#[^)\s]*)?\)")
    docs = ("SKILL.md", "README.md", "CONTRIBUTING.md", *RESOURCES,
            *(p.relative_to(root).as_posix() for p in (root / "examples").rglob("*.md")))
    for rel in docs:
        p = root / rel
        if not p.is_file():
            errors.append(f"Missing {rel}")
            continue
        for target in link.findall(p.read_text(encoding="utf-8")):
            if "://" not in target and not target.startswith("#") and not (p.parent / target).is_file():
                errors.append(f"Broken local link: {rel} -> {target}")
    for rel, marker in (("README.md", f"v{version}"), ("CHANGELOG.md", f"## {version}")):
        p = root / rel
        if not p.is_file() or marker not in p.read_text(encoding="utf-8"):
            errors.append(f"Version not synchronized in {rel}")
    try:
        web = (root / "WEB-SKILL.md").read_text(encoding="utf-8")
        if web != render(root):
            errors.append("WEB-SKILL.md is stale; rebuild it")
        for rel in RESOURCES:
            if web.count(f"## `{rel}`\n") != 1:
                errors.append(f"Web bundle missing or duplicating section: {rel}")
        if not web.strip().endswith("END OF WEB-SKILL**"):
            errors.append("Web bundle completeness marker missing")
    except (OSError, ValueError) as exc:
        errors.append(f"Web bundle: {exc}")
    if not (root / "tests/scenarios.md").is_file():
        errors.append("Missing behavior evaluation scenarios")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"PASS: metadata, directory name, resource links, {len(RESOURCES)} resource sections, version and web bundle")
    print("NOTE: structural checks only; behavior scenarios require a real Agent run")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
