#!/usr/bin/env python3
"""Validate package metadata and build the Serpzilla skill archives."""

import argparse
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from validate_skills import ROOT, frontmatter

SKILLS = ROOT / "skills"
EXCLUDED = {"evals", "__pycache__"}
VERSION = re.compile(r"\d+\.\d+\.\d+")
SKILL_VERSION = re.compile(r'^  version: "([^"]+)"[ \t]*$', re.M)


def json_file(relative_path):
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


def package_inputs():
    skills = sorted(SKILLS.glob("*/SKILL.md"))
    if not skills:
        raise ValueError("No skills found")

    claude = json_file(".claude-plugin/plugin.json")
    codex = json_file(".codex-plugin/plugin.json")
    marketplace = json_file(".claude-plugin/marketplace.json")
    market_entry = next((entry for entry in marketplace["plugins"] if entry["name"] == claude["name"]), None)
    if market_entry is None or codex["name"] != claude["name"]:
        raise ValueError("Claude, Codex and marketplace plugin names must match")
    version = claude["version"]
    if not VERSION.fullmatch(version) or version != codex["version"] or version != market_entry["version"]:
        raise ValueError("Plugin versions must match and use X.Y.Z")

    versions_text = (ROOT / "VERSIONS.md").read_text(encoding="utf-8")
    if not re.search(rf"^### {re.escape(version)} \([^)]+\)$", versions_text, re.M):
        raise ValueError(f"VERSIONS.md is missing the section for {version}")

    descriptions = json_file("packaging/claude-web-descriptions.json")
    if set(descriptions) != {skill.parent.name for skill in skills}:
        raise ValueError("Claude web descriptions must cover exactly the packaged skills")

    builds = []
    for skill in skills:
        name = skill.parent.name
        text = skill.read_text(encoding="utf-8")
        header = frontmatter(text)
        match = SKILL_VERSION.search(header or "")
        if match is None or match.group(1) != version:
            raise ValueError(f"{skill}: metadata.version must be {version}")
        row = rf"^\|\s*{re.escape(name)}\s*\|\s*{re.escape(version)}\s*\|"
        if not re.search(row, versions_text, re.M):
            raise ValueError(f"VERSIONS.md: expected {name} at {version}")

        short = descriptions[name]
        if not isinstance(short, str) or not 1 <= len(short.strip()) <= 200 or "\n" in short or "\r" in short:
            raise ValueError(f"{name}: Claude web description must be one line of at most 200 characters")

        web_header, replacements = re.subn(
            r"^description:.*$", lambda _: f"description: {json.dumps(short, ensure_ascii=False)}",
            header, count=1, flags=re.M,
        )
        if replacements != 1:
            raise ValueError(f"{skill}: missing one-line description")
        web_text = text.replace(header, web_header, 1)
        builds.append((skill.parent, text, web_text))
    return version, builds


def write_archive(target, folder, skill_text):
    with ZipFile(target, "w") as archive:
        for path in sorted(folder.rglob("*")):
            relative = path.relative_to(folder)
            if not path.is_file() or any(part.startswith(".") or part in EXCLUDED for part in relative.parts):
                continue
            entry = ZipInfo(f"{folder.name}/{relative.as_posix()}", (2020, 1, 1, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            data = skill_text.encode("utf-8") if relative == Path("SKILL.md") else path.read_bytes()
            archive.writestr(entry, data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    parser.add_argument("--check", action="store_true", help="validate inputs without writing archives")
    parser.add_argument("--version", action="store_true", help="validate inputs and print only the version")
    args = parser.parse_args()
    try:
        version, builds = package_inputs()
    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, f"Packaging check failed: {error}\n")

    if args.version:
        print(version)
        return
    print(f"Package metadata valid for {version}")
    if args.check:
        return
    args.output.mkdir(parents=True, exist_ok=True)
    for folder, regular, web in builds:
        for stem, content in ((folder.name, regular), (f"{folder.name}-claude-web", web)):
            for filename in (f"{stem}.zip", f"{stem}-{version}.zip"):
                write_archive(args.output / filename, folder, content)
                print(filename)


if __name__ == "__main__":
    main()
