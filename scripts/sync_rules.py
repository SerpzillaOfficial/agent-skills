#!/usr/bin/env python3
"""Copy the "## Agent rules" block from llms.txt into every SKILL.md between markers.

One source of rules for all Serpzilla skills: change a rule in llms.txt, run this script,
and every skill is updated.

    python3 scripts/sync_rules.py           # update the skills
    python3 scripts/sync_rules.py --check   # only check that no skill drifted from llms.txt
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULES_SRC = ROOT / "llms.txt"
START, END = "<!-- serpzilla-rules:start -->", "<!-- serpzilla-rules:end -->"
MAX_LINES = 500


def rules_block():
    text = RULES_SRC.read_text(encoding="utf-8")
    m = re.search(r"^## Agent rules\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        sys.exit("llms.txt: section '## Agent rules' not found")
    body = m.group(1).strip()
    return ("## Serpzilla agent rules (shared)\n\n"
            "<!-- Copied from llms.txt by scripts/sync_rules.py. Do not edit in place. -->\n\n"
            "These rules apply to every Serpzilla skill. When this block and the rest of the skill "
            "disagree, follow this block.\n\n" + body)


def main():
    check = "--check" in sys.argv
    block = f"{START}\n{rules_block()}\n{END}"
    stale = []
    for skill in sorted(ROOT.glob("skills/*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        new, n = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
        if n != 1:
            sys.exit(f"{skill}: expected exactly one rules block, found {n}")
        if new != text:
            stale.append(skill)
            if not check:
                skill.write_text(new, encoding="utf-8")
        lines = new.count("\n") + 1
        print(f"{'STALE' if new != text else 'ok   '} {skill.relative_to(ROOT)} ({lines} lines)")
        if lines > MAX_LINES:
            print(f"  ! over {MAX_LINES} lines — move detail to references/")
    if check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
