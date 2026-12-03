"""Tests for the skill-auditor lint script. Standard library only."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINT_PATH = ROOT / "skills" / "skill-auditor" / "scripts" / "lint_skill.py"
spec = importlib.util.spec_from_file_location("lint_skill", LINT_PATH)
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)

GOOD = """---
name: good-skill
description: Turn a pasted table of weekly numbers into a short report. Use when the user pastes metrics and asks for a weekly summary.
---

# Good Skill

## Inputs

1. A table of numbers.

## Method

### 1. Read the table
Check the columns.

### 2. Write the report
Use the template.

## Output format

```
Report for <week>
```

## Rules

- Never invent a number.
- Label every cause Known or Hypothesis.
- Stop at a draft.

## Before you answer

- Is every number from the table?
- Is every cause labeled?
- Is the report a draft?

## Use something else when

The user wants a forecast: use a forecasting skill. For example, a budget model.
"""


def make_skill(root, name, text, extra_files=None):
    folder = Path(root) / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(text, encoding="utf-8")
    for rel, content in (extra_files or {}).items():
        target = folder / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    return folder


class LintTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def flags(self, name, text, extra=None):
        return lint.lint_skill(make_skill(self.tmp.name, name, text, extra))["flags"]

    def test_good_skill_has_no_flags(self):
        self.assertEqual(self.flags("good-skill", GOOD), [])

    def test_missing_skill_file(self):
        folder = Path(self.tmp.name) / "empty-skill"
        folder.mkdir()
        flags = lint.lint_skill(folder)["flags"]
        self.assertTrue(any("missing SKILL.md" in f for f in flags))

    def test_missing_frontmatter(self):
        flags = self.flags("no-front", "# Just a heading\n\nSome text.\n")
        self.assertTrue(any("frontmatter" in f for f in flags))

    def test_description_without_trigger(self):
        text = GOOD.replace(
            "Use when the user pastes metrics and asks for a weekly summary.",
            "It is a nice reporting helper for numbers and tables of data.")
        flags = self.flags("good-skill", text)
        self.assertTrue(any("no trigger phrase" in f for f in flags))

    def test_name_must_match_folder(self):
        flags = self.flags("other-folder", GOOD)
        self.assertTrue(any("name does not match" in f for f in flags))

    def test_angle_brackets_in_description(self):
        text = GOOD.replace("weekly numbers", "weekly <numbers>")
        flags = self.flags("good-skill", text)
        self.assertTrue(any("angle brackets" in f for f in flags))

    def test_em_dash_detected(self):
        text = GOOD.replace("Check the columns.", "Check the columns " + chr(0x2014) + " all of them.")
        flags = self.flags("good-skill", text)
        self.assertTrue(any("em dash" in f for f in flags))

    def test_placeholder_detected(self):
        text = GOOD.replace("Check the columns.", "TODO check the columns.")
        flags = self.flags("good-skill", text)
        self.assertTrue(any("placeholder" in f for f in flags))

    def test_vague_phrases_counted(self):
        text = GOOD.replace("Check the columns.", "Check the columns, rows, etc. and use best practices as needed.")
        result = lint.lint_skill(make_skill(self.tmp.name, "good-skill", text))
        vague = result["metrics"]["vague_phrases"]
        self.assertEqual(vague.get("etc"), 1)
        self.assertEqual(vague.get("best practices"), 1)
        self.assertEqual(vague.get("as needed"), 1)

    def test_missing_reference_file(self):
        text = GOOD.replace("Use the template.", "Use `references/template.md`.")
        flags = self.flags("good-skill", text)
        self.assertTrue(any("references/template.md" in f for f in flags))

    def test_existing_reference_file_is_fine(self):
        text = GOOD.replace("Use the template.", "Use `references/template.md`.")
        flags = self.flags("good-skill", text, {"references/template.md": "x"})
        self.assertFalse(any("not found" in f for f in flags))

    def test_missing_required_sections(self):
        text = GOOD.split("## Before you answer")[0]
        flags = self.flags("good-skill", text)
        self.assertTrue(any("self-check" in f for f in flags))
        self.assertTrue(any("handoff" in f for f in flags))

    def test_numbered_rules_and_checks_are_counted(self):
        text = GOOD.replace("- Never invent a number.", "1. Never invent a number.").replace(
            "- Is every number from the table?", "1. Is every number from the table?")
        result = lint.lint_skill(make_skill(self.tmp.name, "good-skill", text))
        self.assertEqual(result["metrics"]["rules"], 3)
        self.assertEqual(result["metrics"]["self_check_items"], 3)

    def test_heading_with_suffix_still_counts(self):
        text = GOOD.replace("## Before you answer", "## Before you answer (self-check loop)")
        result = lint.lint_skill(make_skill(self.tmp.name, "good-skill", text))
        self.assertEqual(result["metrics"]["self_check_items"], 3)

    def test_find_skill_dirs_handles_single_and_many(self):
        make_skill(self.tmp.name, "a-skill", GOOD.replace("good-skill", "a-skill"))
        make_skill(self.tmp.name, "b-skill", GOOD.replace("good-skill", "b-skill"))
        many = lint.find_skill_dirs(self.tmp.name)
        self.assertEqual([p.name for p in many], ["a-skill", "b-skill"])
        single = lint.find_skill_dirs(Path(self.tmp.name) / "a-skill")
        self.assertEqual([p.name for p in single], ["a-skill"])


class RepoTests(unittest.TestCase):
    def test_every_real_skill_lints_without_high_flags(self):
        skills = ROOT / "skills"
        for d in lint.find_skill_dirs(skills):
            result = lint.lint_skill(d)
            high = [f for f in result["flags"] if f.startswith("high:")]
            self.assertEqual(high, [], f"{d.name}: {high}")

    def test_skill_auditor_passes_its_own_lint(self):
        result = lint.lint_skill(ROOT / "skills" / "skill-auditor")
        self.assertEqual(result["flags"], [])


if __name__ == "__main__":
    unittest.main()
