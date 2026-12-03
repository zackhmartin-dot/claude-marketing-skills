# Claude Marketing Skills

A library of 18 original [Agent Skills](https://agentskills.io) for marketing analysis and creative work, written for Claude. Each skill is a folder with a `SKILL.md`: instructions, inputs, method, output format, and guardrails.

Everything here is generic and written from scratch. Example brands and numbers are fictional.

> **Read [`docs/status.md`](docs/status.md) first.** The skills pass automated format checks. Their behavior in the Claude app has not yet been graded against real inputs, and the example outputs are hand-written to show the intended format.

## Skills

### Paid media

| Skill | What it does |
|---|---|
| [`paid-media-audit`](skills/paid-media-audit/SKILL.md) | Scores an ad account on 8 weighted areas with per-platform checks for **Meta, Google Ads, LinkedIn, TikTok, Snapchat, and Pinterest** |
| [`paid-media-data-audit`](skills/paid-media-data-audit/SKILL.md) | Reconciles platform, analytics, and backend numbers and rates how far to trust them |
| [`utm-naming-governor`](skills/utm-naming-governor/SKILL.md) | Defines a UTM and campaign naming standard and lints existing names |

### Creative and copy

| Skill | What it does |
|---|---|
| [`ad-copy-brainstorm`](skills/ad-copy-brainstorm/SKILL.md) | Wide set of angles and hooks, ranked by what is worth testing |
| [`ad-copy-writer`](skills/ad-copy-writer/SKILL.md) | Platform-ready copy with character counts, claim checks, and a test plan |
| [`ad-creative-brainstorm`](skills/ad-creative-brainstorm/SKILL.md) | Creative concepts with a diversity matrix so tests teach something |
| [`ad-creative-brief-generator`](skills/ad-creative-brief-generator/SKILL.md) | Production brief from an approved concept (briefs and prompts, not finished assets) |
| [`organic-social-copywriter`](skills/organic-social-copywriter/SKILL.md) | Organic post drafts and a content calendar. Nothing is posted |

### Search and AI visibility

| Skill | What it does |
|---|---|
| [`seo-audit`](skills/seo-audit/SKILL.md) | Technical, on-page, and content audit from crawl and Search Console data |
| [`llm-visibility-audit`](skills/llm-visibility-audit/SKILL.md) | Baselines how a brand appears in AI answers, with run counts and uncertainty |

### Measurement and reporting

| Skill | What it does |
|---|---|
| [`mmm-analyst`](skills/mmm-analyst/SKILL.md) | Plans and interprets a marketing mix model with ranges and test-sized recommendations |
| [`marketing-dashboard-creator`](skills/marketing-dashboard-creator/SKILL.md) | Designs a dashboard from decisions, defines every KPI, verifies numbers |
| [`weekly-marketing-report`](skills/weekly-marketing-report/SKILL.md) | Weekly report with shown calculations and Known vs. Hypothesis labels |
| [`experiment-brief`](skills/experiment-brief/SKILL.md) | One-page test plan with decision rule and kill date before launch |
| [`landing-page-cro-audit`](skills/landing-page-cro-audit/SKILL.md) | Conversion barriers turned into a ranked test backlog |

### Productivity

| Skill | What it does |
|---|---|
| [`daily-inbox-triage`](skills/daily-inbox-triage/SKILL.md) | Scans a busy inbox each morning, filters bulk and handled mail, ranks what needs a reply by time sensitivity, stakes, sender, and directness, and shows the reasoning. Read-only. Flags scam patterns instead of ranking them |

### Quality

| Skill | What it does |
|---|---|
| [`skill-auditor`](skills/skill-auditor/SKILL.md) | Audits a set of skills: rates each 1 to 5 on eight dimensions with quoted evidence, asks for your ratings and clarifying questions where one falls short, suggests ranked fixes, writes a revamp, re-rates it, and updates only after you approve. Includes a tested lint script. See [`examples/skill-auditor-example.md`](examples/skill-auditor-example.md) and the first audit of this library in [`docs/audit-report.md`](docs/audit-report.md) |

### Intelligence

| Skill | What it does |
|---|---|
| [`competitor-watch`](skills/competitor-watch/SKILL.md) | Daily or weekly review of public competitor signals with a running log |

Companion code for the measurement and inbox skills (a small MMM, a dashboard builder, a UTM linter, and a reference inbox scorer) lives in the sibling repo **marketing-analytics-toolkit**.

## Design choices

- **One audit skill, six platform files.** `paid-media-audit` loads only the platform file it needs, so context stays small. Separate skills per platform would duplicate the scorecard six times.
- **Every skill ends the same way.** A "Before you answer" self-check and a "Use something else when" handoff, enforced by the validator.
- **Evidence rules everywhere.** No invented numbers, benchmarks, or testimonials. Findings must cite data. Hypotheses are labeled.
- **Read-only by default.** No skill logs in, publishes, or changes an account.
- **Dated heuristics.** Platform thresholds carry a verification date and a pointer in [`docs/references.md`](docs/references.md).

## Use a skill

1. Check the skill folder works with your Claude plan and settings that support Agent Skills.
2. Zip a single skill folder (the folder must contain `SKILL.md`) and upload it in Claude's skills settings, or place it where your Claude environment loads skills from.
3. Look for lines marked `CUSTOMIZE` in each skill and adjust them to your voice and rules.
4. Run the test input for that skill in [`docs/testing-skills.md`](docs/testing-skills.md) before trusting it.

## Validate locally

```
python3 scripts/validate_skills.py
python3 -I -m unittest discover -s tests
```

For a mechanical first look at any skill folder: `python3 skills/skill-auditor/scripts/lint_skill.py skills`.

Runs on every push through GitHub Actions.

## Ratings

See [`docs/skill-ratings.md`](docs/skill-ratings.md) for an honest 1 to 10 rating of each skill, what was weak, and what changed.

## Write your own

See [`docs/writing-a-good-skill.md`](docs/writing-a-good-skill.md).

## License

MIT. See [`LICENSE`](LICENSE).
