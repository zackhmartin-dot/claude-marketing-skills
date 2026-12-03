# Status: what is verified and what is not

Last updated: 2026-12-03. Read this before judging the repo.

## Verified

- All 18 skills pass `scripts/validate_skills.py`: valid frontmatter, name matches directory, lowercase-hyphen names, descriptions under 1,024 characters, bodies well under the recommended length, no broken references to bundled files, and both a self-check and a handoff section. A GitHub Action runs this on every push.
- The Google Ads RSA and Performance Max character limits in `ad-copy-writer/platforms/specs.md` were checked against Google's help documentation on the date shown in that file.
- The companion `marketing-analytics-toolkit` repo has 67 tests, run in CI. That includes 42 for the inbox scorer that implements the `daily-inbox-triage` rubric.
- The lint script behind `skill-auditor` has 17 unit tests, run in CI with the format validator. They test the script, not the skill's behavior in the Claude app.
- The ratings in `skill-ratings.md` are my reading of each skill, not test results.

## Not verified

- **Skill behavior in the Claude app has not been tested.** The skills are written to the published format and structured with care, but nobody has yet run all 18 against real inputs and graded the outputs. `docs/testing-skills.md` is the test plan. The result columns are blank on purpose.
- `skill-auditor` has been run once on this library, by its author, by reading the files. The scored result is in [`audit-report.md`](audit-report.md): 18 skills, mean 4.22 out of 5, no skill above 3 on proof because no recorded runs exist. Its own example is hand-written. Nine small findings from that audit are listed there as proposed, not yet applied.
- The files in `examples/` are hand-written to show the intended output format. They are not recorded model outputs. Each says so at the top.
- Platform thresholds in `skills/paid-media-audit/platforms/` (for example learning-phase event counts) are heuristics from public sources and change often. Each file carries a date. Re-verify before quoting a number to a client.
- `daily-inbox-triage` has never been run on a live mailbox. Its ranking logic is tested on a synthetic inbox only.
- The SEO and LLM visibility skills describe an audit method. They do not call any search or AI engine themselves. LLM visibility measurement is young and answers vary run to run, so the skill reports ranges and run counts.

## Honest scope

These are reference-quality, original skills written for a fictional-practice portfolio. They show how I structure marketing analysis, guardrails, and evidence rules. They are not a claim about results for any real account.
