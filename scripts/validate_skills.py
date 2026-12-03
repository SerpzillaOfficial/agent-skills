#!/usr/bin/env python3
"""Check every skill against the Agent Skills spec and the repo's own rules.

    python3 scripts/validate_skills.py

Checks: frontmatter present; name matches the folder (lowercase, digits, single hyphens,
1-64 chars); description 1-1024 chars; metadata.version present; SKILL.md under 500 lines;
every file in references/ is linked from its SKILL.md; evals/evals.json is valid JSON.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_LINES = 500


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else None


def field(fm, key):
    m = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
    return m.group(1).strip().strip('"') if m else None


def check_skill(skill_md):
    errors = []
    folder = skill_md.parent
    text = skill_md.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if fm is None:
        return [f"{skill_md}: missing frontmatter"]
    name = field(fm, "name")
    if name != folder.name or not NAME_RE.match(name or "") or len(name) > 64:
        errors.append(f"{skill_md}: name '{name}' must match folder '{folder.name}' and the naming rules")
    desc = field(fm, "description") or ""
    if not 1 <= len(desc) <= 1024:
        errors.append(f"{skill_md}: description is {len(desc)} chars (1-1024)")
    if not re.search(r"^\s+version:\s*\S+", fm, re.M):
        errors.append(f"{skill_md}: metadata.version missing")
    if text.count("\n") + 1 > MAX_LINES:
        errors.append(f"{skill_md}: over {MAX_LINES} lines")
    for ref in sorted((folder / "references").glob("*")):
        if f"references/{ref.name}" not in text:
            errors.append(f"{skill_md}: references/{ref.name} is not linked from SKILL.md")
    evals = folder / "evals" / "evals.json"
    if evals.exists():
        try:
            json.loads(evals.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{evals}: invalid JSON ({exc})")
    return errors


def main():
    skills = sorted(ROOT.glob("skills/*/SKILL.md"))
    errors = [e for s in skills for e in check_skill(s)]
    for e in errors:
        print(f"✗ {e}")
    if errors:
        sys.exit(1)
    print(f"✓ {len(skills)} skills valid")


if __name__ == "__main__":
    main()
