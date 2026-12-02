#!/usr/bin/env python3
"""Validate every skill in skills/ against the Agent Skills format rules.

Checks: SKILL.md exists, YAML frontmatter has name and description, name is
lowercase letters/digits/hyphens (max 64) and matches its directory, description
is non-empty and at most 1,024 characters, no angle brackets in the description,
body is under ~5,000 tokens (estimated as words * 1.3), no em dashes, the two required
sections (self-check and handoff), and every
relative file referenced as `platforms/x.md` exists.

Usage: python3 validate_skills.py [skills_dir]
Exit code 0 if all pass, 1 otherwise.
"""
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_DESC = 1024
MAX_NAME = 64
MAX_BODY_TOKENS = 5000


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    block = text[4:end]
    body = text[end + 5:]
    fields = {}
    for line in block.splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields, body


def validate_skill(skill_dir):
    errors = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.exists():
        return [f"{skill_dir.name}: missing SKILL.md"]
    text = skill_file.read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)
    if fields is None:
        return [f"{skill_dir.name}: missing or malformed frontmatter"]

    name = fields.get("name", "")
    desc = fields.get("description", "")
    if not name:
        errors.append("missing name")
    else:
        if len(name) > MAX_NAME:
            errors.append(f"name longer than {MAX_NAME}")
        if not NAME_RE.match(name):
            errors.append("name must be lowercase letters, digits, hyphens")
        if name != skill_dir.name:
            errors.append(f"name '{name}' does not match directory '{skill_dir.name}'")
    if not desc:
        errors.append("missing description")
    else:
        if len(desc) > MAX_DESC:
            errors.append(f"description is {len(desc)} chars (max {MAX_DESC})")
        if "<" in desc or ">" in desc:
            errors.append("description contains angle brackets")

    tokens = int(len(body.split()) * 1.3)
    if tokens > MAX_BODY_TOKENS:
        errors.append(f"body about {tokens} tokens (recommended max {MAX_BODY_TOKENS})")

    if chr(0x2014) in text:
        errors.append("contains an em dash")

    for heading in ("## Before you answer", "## Use something else when"):
        if heading not in body:
            errors.append(f"missing required section: {heading}")

    for ref in re.findall(r"`((?:platforms|references|scripts|assets)/[A-Za-z0-9_./-]+)`", body):
        if not (skill_dir / ref).exists():
            errors.append(f"referenced file not found: {ref}")

    return [f"{skill_dir.name}: {e}" for e in errors]


def main(argv):
    skills_dir = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent / "skills"
    if not skills_dir.is_dir():
        print(f"skills directory not found: {skills_dir}")
        return 1
    dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    all_errors = []
    for d in dirs:
        all_errors.extend(validate_skill(d))
    print(f"Checked {len(dirs)} skills.")
    if all_errors:
        for e in all_errors:
            print("FAIL", e)
        return 1
    print("All skills passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
