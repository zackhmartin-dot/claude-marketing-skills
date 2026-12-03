# Skill ratings and what changed

These are my own ratings from reading each skill against one question: could someone use it cold and get a strong, checkable result? They are **not** test results. Nothing here has been graded against real inputs yet, and I will not give any skill a 10 until it has passed its row in [`testing-skills.md`](testing-skills.md). Until then, 9 is the ceiling.

A separate, evidence-based pass on a 1 to 5 rubric is in [`audit-report.md`](audit-report.md). The two scales are not comparable.

Average before the upgrade pass: **7.1**. After: **8.7**.

What every skill was missing in the first version: a worked example, a pre-answer self-check, and a clear "use something else when" handoff. All 18 now have the last two. Worked examples were added where numbers or format make the skill clearer.

| Skill | Before | After | Main shortfall found | What I changed | Why it is not a 10 |
|---|---:|---:|---|---|---|
| paid-media-audit | 7 | 9 | "0 to 3 broken" was too vague to score consistently. Missing data forced guessing | Added score anchors for all 8 areas, a rule to mark areas Not scored and rescale, account-type adjustments, cross-platform summary, self-check, handoffs | Untested. Amazon, Reddit, and YouTube have no platform file |
| paid-media-data-audit | 6.5 | 8.5 | Told you to find gaps but not where they usually come from | Added a symptom to likely-cause to check table and a worked overlap example (590 claimed vs. 400 actual, 47.5%) | No tolerance guidance by design, so the user must supply one |
| utm-naming-governor | 7 | 8.5 | Defined a standard but not how to make it stick | Added owner and dictionary, URL builder advice, channel-grouping alignment note, history mapping table | The GA4 grouping note must be re-verified against current documentation |
| ad-copy-writer | 7.5 | 9 | No step forcing a recount or a diversity check | Added a self-check loop, weak vs. strong table, variant naming | Character limits verified for Google only. Other platforms ask the user to paste current specs |
| ad-copy-brainstorm | 7 | 8.5 | Lacked a method for ranking or for using real customer language | Added awareness-to-angle table, customer-language mining rules, a scored top five, banned patterns | Untested on real briefs |
| ad-creative-brainstorm | 7 | 8.5 | Concept variety was asserted, not scored | Added hook pattern table, ICE prioritization, fatigue triggers | Cannot generate or judge actual visuals |
| ad-creative-brief-generator | 7.5 | 9 | No example of a finished brief | Added a timestamped 20-second example, a generation-prompt template, accessibility and rights checklist | Specs left as "verify" by design |
| organic-social-copywriter | 6 | 8.5 | Voice was a vague instruction | Rewritten: learns a five-line voice card from samples first, three hook options per post, platform styles, review checklist, fuller calendar | Voice quality depends on the samples supplied |
| seo-audit | 7 | 8.5 | Findings list but no analysis recipes | Added striking-distance, CTR-gap, brand split, cannibalization and lost-page recipes, technical checklist, priority score, migration playbook | No scripts. Depends on the exports the user supplies |
| llm-visibility-audit | 7.5 | 8.5 | Sampling was under-specified | Added sampling design, scoring scales, mention rate and citation share definitions, entity fact sheet | The field has no settled method, so results stay indicative |
| mmm-analyst | 7.5 | 9 | Did not warn about the main ways MMM misleads | Added "when MMM is the wrong tool," pitfalls table, experiment calibration, marginal vs. average return, and the measured accuracy from the companion repo | Cannot run a model by itself without the companion code |
| marketing-dashboard-creator | 7.5 | 9 | No guidance by audience or on what to avoid | Added decision-to-metric table, audience templates, metric tree, anti-patterns, accessibility checklist, link to the working builder | Layout quality is judged by eye, not by test |
| weekly-marketing-report | 8 | 9 | Could mistake a budget shift for a performance change | Added mix vs. rate decomposition with a worked example checked by hand, normal-variation rule, format target | Untested on real data |
| competitor-watch | 6 | 8.5 | No baseline format, no materiality filter, no unattended behavior | Rewritten: baseline file schema, per-source cadence, High/Medium/Low materiality rubric, unattended-run rules | Depends on what public sources currently show |
| experiment-brief | 8 | 9 | Said "check sample size" without showing how | Added the sample size formula with a worked example (about 12,900 per group), sample ratio mismatch, peeking, multiple comparisons, novelty, result record | The formula is a planning estimate only |
| landing-page-cro-audit | 7 | 8.5 | Findings were not organized by a lens | Added five lenses, segmentation rule, instrumentation and mobile checklists, ICE backlog | Judged from screenshots and descriptions, not live behavior |
| **skill-auditor** (new) | n/a | 8 | n/a | Built with a rubric, a worked example, and a lint script with 17 unit tests. Its own lint passes with zero flags | Never run on a real library. Rubric scores are reading-based. Its proof dimension is capped at 3 by its own rules until a run is recorded |
| **daily-inbox-triage** (new) | n/a | 8.5 | n/a | Built with a tested reference scorer and a 228-message synthetic inbox. See below | Not yet run against a live mailbox. Keyword scorer misses context |

## The new skill, honestly

`daily-inbox-triage` ranks a morning inbox by time sensitivity (35), stakes (25), sender (15), directness (15), and waiting (10), and shows the evidence behind every position. It is read-only, treats email text as data, and holds scam-pattern messages out of the ranking.

The reference scorer in `marketing-analytics-toolkit/inbox/` has 42 tests. Writing them found two real problems in my first draft, both fixed:

1. A bare "on Friday" was scored as a deadline, so "I am out on Friday" ranked as urgent. Removed.
2. Equal-score emails reordered depending on input order. Added a stable tiebreak.

Known limits, also stated in the toolkit docs: the scorer is keyword-based, so a language model reading the mail will beat it on context. Tier thresholds are defaults to tune. A same-morning interview confirmation scored 67, which is "Reply today" and not "Reply first". That is the rubric working as written, and a user who wants it higher should raise the stakes weight for hiring.

## How to raise any skill to 10

Run its row in `testing-skills.md` with a real input, record the result, fix every failed criterion in the skill, and rerun. A skill earns a 10 only when it passes on at least three different realistic inputs.
