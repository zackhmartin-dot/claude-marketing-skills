#!/usr/bin/env python3
"""Mechanical lint for an Agent Skill folder. Reports facts, not judgement.

This is the first pass of the skill-auditor skill. It cannot tell whether a skill
is good. It finds what a reader can check by counting: missing sections, vague
phrases, placeholders, broken file references, em dashes, and how many rules,
steps, tables, and examples the skill has. The auditor still has to read the
skill and score it against references/rubric.md.

Usage:
    python3 lint_skill.py path/to/skill-folder
    python3 lint_skill.py path/to/skills-folder        (lints every subfolder)
    python3 lint_skill.py path --json

Exit code is always 0 unless a path cannot be read (2). Flags are advice.
"""
import json
import re
import sys
from pathlib import Path

EM_DASH = chr(0x2014)
VAGUE = [
    "etc", "as needed", "as appropriate", "appropriately", "if necessary",
    "and so on", "best practices", "high quality", "high-quality", "world-class",
    "leverage", "robust", "seamless", "cutting-edge", "state of the art",
]
PLACEHOLDERS = ["TODO", "TBD", "FIXME", "lorem ipsum", "XXX"]
TRIGGER_RE = re.compile(r"\buse (this )?when\b|\buse for\b|\bwhen the user\b|\btrigger", re.I)


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields, text[end + 5:]


def section(body, heading):
    """Return the text under a '## heading' up to the next '## ', or ''."""
    match = re.search(r"^## " + re.escape(heading) + r"\b.*$", body, re.M)
    if not match:
        return ""
    rest = body[match.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[:nxt.start()] if nxt else rest


def count_phrase(text, phrase):
    if phrase == "etc":
        return len(re.findall(r"\betc\b\.?", text, re.I))
    return len(re.findall(re.escape(phrase), text, re.I))


def lint_skill(skill_dir):
    skill_dir = Path(skill_dir)
    skill_file = skill_dir / "SKILL.md"
    result = {"skill": skill_dir.name, "flags": [], "metrics": {}}
    if not skill_file.exists():
        result["flags"].append("high: missing SKILL.md")
        return result
    text = skill_file.read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)
    flags = result["flags"]
    m = result["metrics"]
    if fields is None:
        flags.append("high: missing or malformed frontmatter")
        fields, body = {}, text

    desc = fields.get("description", "")
    m["description_chars"] = len(desc)
    m["body_tokens_est"] = int(len(body.split()) * 1.3)
    if not desc:
        flags.append("high: no description")
    else:
        if not TRIGGER_RE.search(desc):
            flags.append("medium: description has no trigger phrase (for example 'Use when the user ...')")
        if len(desc) > 1024:
            flags.append("high: description over 1,024 characters")
        if len(desc) < 80:
            flags.append("medium: description under 80 characters, likely too thin to trigger well")
        if "<" in desc or ">" in desc:
            flags.append("high: description contains angle brackets")
    if fields.get("name") and fields["name"] != skill_dir.name:
        flags.append("high: name does not match folder name")

    headings = re.findall(r"^#{2,3} (.+?)\s*$", body, re.M)
    m["headings"] = headings
    wanted = {
        "inputs": r"input",
        "method": r"method|steps|process|how",
        "output format": r"output",
        "rules": r"rules|guardrails",
        "self-check": r"before you answer",
        "handoff": r"use something else when",
    }
    for label, pattern in wanted.items():
        if not any(re.search(pattern, h, re.I) for h in headings):
            flags.append(f"medium: no section for {label}")

    m["numbered_steps"] = len(re.findall(r"^#{2,4} \d+[.)]", body, re.M)) + len(
        re.findall(r"^\d+[.)] ", section(body, "Method"), re.M))
    m["tables"] = len(re.findall(r"^\|[-: |]+\|\s*$", body, re.M))
    m["code_blocks"] = len(re.findall(r"^```", body, re.M)) // 2
    m["example_mentions"] = len(re.findall(r"\bexample\b|\be\.g\.", body, re.I))
    item = r"^(?:[-*]|\d+[.)]) "
    rules = section(body, "Rules")
    m["rules"] = len(re.findall(item, rules, re.M))
    checks = section(body, "Before you answer")
    m["self_check_items"] = len(re.findall(item, checks, re.M))

    if m["numbered_steps"] == 0:
        flags.append("medium: no numbered steps found in the method")
    if m["code_blocks"] == 0 and m["tables"] == 0:
        flags.append("medium: no output template (fenced block or table) found")
    if "rules" in wanted and m["rules"] == 0 and any(
            re.search(wanted["rules"], h, re.I) for h in headings):
        flags.append("medium: rules section has no bullet rules")
    if m["rules"] and m["rules"] < 3:
        flags.append("low: fewer than 3 rules")
    if checks and m["self_check_items"] < 3:
        flags.append("low: self-check has fewer than 3 items")
    if m["example_mentions"] == 0:
        flags.append("low: no example or 'for example' anywhere")
    if m["body_tokens_est"] > 5000:
        flags.append("medium: body over about 5,000 tokens, consider moving detail to a reference file")

    vague = {p: count_phrase(body + " " + desc, p) for p in VAGUE}
    vague = {p: n for p, n in vague.items() if n}
    m["vague_phrases"] = vague
    if vague:
        flags.append("low: vague phrases: " + ", ".join(f"{p} x{n}" for p, n in vague.items()))

    holders = [p for p in PLACEHOLDERS if re.search(r"\b" + re.escape(p) + r"\b", text, re.I)]
    if holders:
        flags.append("high: placeholder text: " + ", ".join(holders))
    if EM_DASH in text:
        flags.append("low: contains an em dash")

    missing = []
    for ref in re.findall(r"`((?:platforms|references|scripts|assets)/[A-Za-z0-9_./-]+)`", body):
        if not (skill_dir / ref).exists():
            missing.append(ref)
    m["missing_references"] = missing
    if missing:
        flags.append("high: referenced file not found: " + ", ".join(missing))
    return result


def find_skill_dirs(path):
    path = Path(path)
    if (path / "SKILL.md").exists():
        return [path]
    return sorted(p for p in path.iterdir() if p.is_dir() and not p.name.startswith("."))


def format_text(results):
    lines = []
    for r in results:
        m = r["metrics"]
        lines.append(f"{r['skill']}: {len(r['flags'])} flag(s)")
        if m:
            lines.append(
                f"  tokens~{m.get('body_tokens_est')}  steps={m.get('numbered_steps')}  "
                f"tables={m.get('tables')}  rules={m.get('rules')}  "
                f"self-check={m.get('self_check_items')}")
        for f in r["flags"]:
            lines.append("  - " + f)
    return "\n".join(lines)


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    path = Path(args[0])
    if not path.exists():
        print(f"path not found: {path}")
        return 2
    results = [lint_skill(d) for d in find_skill_dirs(path)]
    if "--json" in argv:
        print(json.dumps(results, indent=2))
    else:
        print(format_text(results))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
