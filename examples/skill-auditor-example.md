# Example: skill-auditor on one weak skill

> **Illustrative.** This is hand-written to show the intended format and the scoring rules. It is not a recorded model output. The audited skill, `weekly-recap`, is fictional and is not part of this library.

## The skill being audited (before)

```
---
name: weekly-recap
description: Helps with weekly recaps.
---

# Weekly Recap

Summarize the week's marketing performance and make recommendations.
Analyze the data and provide insights, etc. Be accurate and use best practices.
```

## Round 0: mechanical pass

Lint script: 12 flags. No trigger phrase in the description and the description is under 80 characters. No sections for inputs, method, output, rules, self-check, or handoff. No numbered steps and no output template. No example. Vague phrases: "etc" and "best practices".

## Scorecard (reading-based, not test results)

| Dimension | Score | Evidence | Yours |
|---|---:|---|---:|
| Trigger description | 2 | "Helps with weekly recaps." says what, never when | |
| Single job | 3 | One job, but "recommendations" is a second | |
| Inputs and gaps | 1 | Absent | |
| Method | 1 | "Analyze the data and provide insights" | |
| Output format | 1 | Absent | 2 |
| Guardrails | 1 | "Be accurate" cannot fail | 2 |
| Self-check and handoff | 1 | Absent | |
| Proof | 1 | No example, no sourced fact | |
| **Mean** | **1.4** | Band: rewrite. Fix first: 6 dimensions at 1 | |

The user's note on output format: "wall of text, and it invented a percentage." That outranks my reading, so output format and guardrails go to the top of the list.

## Questions (round 1, 3 of 8)

1. **weekly-recap:** Who reads the recap: you, your manager, or a client? *Why:* it sets length and what counts as an action. *Default if skipped:* an internal marketing lead, one screen.
2. **weekly-recap:** Where do the numbers come from, and may the recap use any number not in them? *Why:* this is what stopped the invented percentage. *Default:* only numbers in the pasted table, and anything else is labeled an assumption.
3. **weekly-recap:** May it recommend budget moves? *Why:* decides whether a limit rule is needed. *Default:* suggestions only, no move larger than a test-sized change, and a human decides.

## Suggestions, ranked by gain per effort

1. **Output format (1 to 4).** Current: absent. Proposed: add a fenced template with headline, three numbers with prior-week change, one cause labeled Known or Hypothesis, and at most three actions.
2. **Guardrails (1 to 4).** Current: "Be accurate." Proposed: "Never state a number that is not in the pasted table. Label every cause Known or Hypothesis. Stop at a draft."
3. **Trigger description (2 to 4).** Current: "Helps with weekly recaps." Proposed: "Turn a pasted table of weekly channel metrics into a one-screen recap. Use when the user pastes performance numbers and asks for a weekly summary or what to do next. Not for forecasting or budget models."

Also proposed: replace "Analyze the data" with named steps (check the columns match last week, compute week-over-week change, separate a mix shift from a rate change), add a handoff to a forecasting skill, and add a six-line worked example.

## Revamp result (after the user said "go ahead")

| Dimension | Before | After | What still caps it |
|---|---:|---:|---|
| Trigger description | 2 | 4 | Not yet tested against real prompts |
| Single job | 3 | 4 | |
| Inputs and gaps | 1 | 4 | |
| Method | 1 | 4 | No numeric thresholds supplied by the user |
| Output format | 1 | 4 | |
| Guardrails | 1 | 4 | |
| Self-check and handoff | 1 | 4 | |
| Proof | 1 | 3 | **Capped at 3: a worked example exists, but no recorded run on real input** |
| **Mean** | **1.4** | **3.9** | Band: needs work. It reaches 4.0 and above only after a recorded pass |

One suggestion was dropped: adding a long section on seasonality. It raised no score and made the skill longer.

## Changes awaiting your yes

- New file: `weekly-recap/SKILL.revamp.md` (written, not yet applied).
- Replace `weekly-recap/SKILL.md` with it, after copying the original to `SKILL.before.md`.

Nothing has been changed in your skill folder. Reply "apply weekly-recap" to proceed.
