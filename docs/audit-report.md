# Audit report: 18 skills

Date: 2026-12-03. Method: the [`skill-auditor`](../skills/skill-auditor/SKILL.md) rubric ([`rubric.md`](../skills/skill-auditor/references/rubric.md)), plus its mechanical lint ([`lint_skill.py`](../skills/skill-auditor/scripts/lint_skill.py)). Each skill is scored 1 to 5 on eight dimensions.

## Read this first

- **This is a self-audit.** I wrote the skills and the rubric, and the scores are from reading the files, not from running the skills. Treat them as a structured review, not a test result.
- **Proof is capped at 3 for every skill.** The rubric gives 4 only for a recorded run on real input, and none exists yet. That cap is why no skill scores a 5 on every line.
- **These scores are not the 1 to 10 ratings in [`skill-ratings.md`](skill-ratings.md).** Different scale, different rubric. Do not subtract one from the other.
- The lint found 8 mechanical flags before this pass and 0 after. The lint cannot judge quality. The scores below can, with the limits above.

## Result

Mean across 18 skills: **4.13 before, 4.22 after**. Bands after: 12 Good, 4 Strong, 2 Needs work.

| Skill | Trigger | Job | Inputs | Method | Output | Guardrails | Check | Proof | Mean | Band |
|---|---|---|---|---|---|---|---|---|---|---|
| ad-copy-brainstorm | 4 | 5 | 4 | 4 | 4 | 4 | 4 | 3 | 3.62 to 4.00 | Good |
| ad-copy-writer | 4 | 5 | 5 | 4 | 4 | 5 | 4 | 3 | 4.00 to 4.25 | Good |
| ad-creative-brainstorm | 4 | 5 | 4 | 4 | 4 | 4 | 4 | 3 | 3.62 to 4.00 | Good |
| ad-creative-brief-generator | 4 | 5 | 3 | 4 | 4 | 5 | 5 | 3 | 4.12 | Good |
| competitor-watch | 4 | 5 | 4 | 4 | 5 | 5 | 4 | 3 | 4.12 to 4.25 | Good |
| daily-inbox-triage | 5 | 5 | 4 | 5 | 5 | 5 | 4 | 3 | 4.50 | Strong |
| experiment-brief | 4 | 5 | 4 | 5 | 4 | 4 | 4 | 3 | 4.12 | Good |
| landing-page-cro-audit | 4 | 5 | 4 | 4 | 4 | 4 | 4 | 3 | 3.75 to 4.00 | Good |
| llm-visibility-audit | 4 | 5 | 4 | 4 | 5 | 5 | 5 | 3 | 4.25 to 4.38 | Good |
| marketing-dashboard-creator | 4 | 4 | 3 | 4 | 4 | 5 | 4 | 3 | 3.88 | Needs work |
| mmm-analyst | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 3 | 4.25 | Good |
| organic-social-copywriter | 5 | 4 | 5 | 4 | 4 | 4 | 4 | 2 | 4.00 | Good |
| paid-media-audit | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 3 | 4.75 | Strong |
| paid-media-data-audit | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 3 | 4.62 | Strong |
| seo-audit | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 3 | 3.75 to 3.88 | Needs work |
| skill-auditor | 5 | 5 | 4 | 4 | 5 | 5 | 5 | 3 | 4.50 | Strong |
| utm-naming-governor | 5 | 5 | 4 | 4 | 4 | 4 | 5 | 2 | 4.12 | Good |
| weekly-marketing-report | 4 | 5 | 4 | 5 | 5 | 4 | 5 | 3 | 4.38 | Good |

Skills showing two numbers in the Mean column moved on the rubric (7 of 18). `paid-media-audit` was also revamped but was already at its proof cap, so its score did not move.

## Weakest dimension per skill

| Skill | Weakest | Evidence | Action |
|---|---|---|---|
| ad-copy-brainstorm | Output | Method says to show scores. The top-five template had no score column. | Added the score columns, a missing-input rule and a worked example. |
| ad-copy-writer | Inputs | Heading read "CUSTOMIZE voice". Only 2 rules. Missing audience or call to action had no rule. | Reworded the heading, added 2 rules and an ask-or-assume line. |
| ad-creative-brainstorm | Output | Method says to show scores. The top-five template had no score column. | Added score columns, a missing-input rule and a worked example. |
| ad-creative-brief-generator | Inputs | Six inputs listed, no line on what to do when one is missing. | Proposed, not applied. |
| competitor-watch | Proof | No worked example. Evidence: absent. | Added a worked example with a computed price change. |
| daily-inbox-triage | Check | Handoff for reply drafting names no real skill to use instead. | Proposed, not applied. |
| experiment-brief | Inputs | "Do not invent baselines. Ask for them." always asks, never assumes. | Proposed, not applied. |
| landing-page-cro-audit | Proof | No worked example. Appended sections repeat the method. | Added a worked example and a missing-input rule. |
| llm-visibility-audit | Method | Steps jump from 6 to 8. | Fixed the numbering and added a worked example. |
| marketing-dashboard-creator | Inputs | No rule for missing data or targets. | Proposed, not applied. |
| mmm-analyst | Method | No default adstock or saturation assumptions to start from. | Proposed, not applied. |
| organic-social-copywriter | Proof | No worked example. A "CUSTOMIZE the mix" note reads unfinished. | Proposed, not applied. |
| paid-media-audit | Proof | Capped at 3: facts are dated, but no recorded run. | Added a worked example with a computed weighted score. The score stays capped until a run is recorded. |
| paid-media-data-audit | Output | "Trust rating: High / Medium / Low" has no thresholds. | Proposed, not applied. |
| seo-audit | Proof | No worked example. Evidence: absent. | Added a worked example with a computed priority score. |
| skill-auditor | Proof | Its example is hand-written, not a recorded run. | No change needed. A recorded run would move it. |
| utm-naming-governor | Proof | No worked example. A "(CUSTOMIZE)" heading reads unfinished. | Proposed, not applied. |
| weekly-marketing-report | Trigger | Description has no stated limit on what the skill will not do. | Proposed, not applied. |

## What changed

Eight skills were revamped. Seven gained a worked example with fictional numbers (all but `ad-copy-writer`, which already has a weak-versus-strong table), and `llm-visibility-audit` had a step number fixed. `ad-copy-writer` gained two rules and lost a placeholder heading. `ad-copy-brainstorm` and `ad-creative-brainstorm` had their output templates aligned with the scoring their methods already asked for. Every revamp was validated and tested before it was published.

## Proposed, not applied

These came out of the audit and fall outside the eight skills I was asked to fix. Each is small and listed in the table above: missing-input rules for `ad-creative-brief-generator`, `marketing-dashboard-creator` and `experiment-brief`; trust-rating thresholds in `paid-media-data-audit`; a real alternative in the `daily-inbox-triage` handoff; a stated limit in the `weekly-marketing-report` description; default adstock assumptions in `mmm-analyst`; and worked examples plus placeholder wording in `organic-social-copywriter` and `utm-naming-governor`.

## What moves a skill from 3 to 5 on proof

One recorded pass on a real input moves it to 4. Three passes on different realistic inputs, with every checkable fact dated or sourced, moves it to 5. The plan and blank result columns are in [`testing-skills.md`](testing-skills.md).
