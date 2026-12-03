---
name: utm-naming-governor
description: Define and enforce a UTM and campaign naming convention, lint a list of URLs or campaign names against it, and output corrected versions. Use when tracking is messy, traffic shows up as unassigned or direct, or the user wants a naming standard for paid and organic campaigns.
---

# UTM and Naming Governor

## Purpose

Clean attribution starts with consistent names. This skill defines a standard, checks existing names against it, and fixes them.

## Inputs

1. A list of landing page URLs with UTMs, or campaign, ad set, and ad names
2. Channels in use and reporting needs (what the team wants to slice by)
3. Optional: existing convention, a shared tracking sheet

## Method

1. **Agree the fields.** Start with the five standard parameters: source, medium, campaign, term, content. Decide what each carries.
2. **Write the dictionary.** One table of allowed values for source and medium. New values are added deliberately, not on the fly.
3. **Define the campaign pattern.** Example: `yyyymm_objective_audience_offer`. Use fields the team will actually need in reports.
4. **Set formatting rules.** Lowercase, no spaces, one separator (underscore or hyphen), no special characters, a maximum length.
5. **Lint the list.** Flag every violation with the rule it broke and the corrected value.
6. **Output** the standard, the lint results, and a corrected list.

## Default rules (defaults, adjust to the team)

- Lowercase only
- Allowed characters: letters, numbers, hyphens, underscores
- Source = the platform or site (`meta`, `google`, `linkedin`, `newsletter`)
- Medium = the channel type from a fixed list (`paid_social`, `cpc`, `email`, `organic_social`, `referral`)
- Campaign follows the agreed pattern
- Content identifies the creative or variant, not the audience
- Never put personal data in a URL parameter

## Output format

```
Naming standard (one page): fields, pattern, allowed values
Lint results
| Row | Field | Issue | Original | Corrected |
|---|---|---|---|---|
Summary: rows checked, rows failing, most common issue
Recommended next steps
```

## Rules

- Do not change values that are already valid.
- Flag, do not guess, when a corrected value could be ambiguous. Ask.
- Remind the user that renaming live campaigns can break historical reporting. Recommend applying the standard to new campaigns first.
- Pair with `paid-media-data-audit` when attribution gaps appear. A script for linting lives in the companion `marketing-analytics-toolkit` repo.

## Make the standard stick

- **Owner and dictionary.** Name one owner. Keep allowed source and medium values in one shared sheet. New values are requested, not improvised.
- **Builder, not memory.** Give the team a sheet or form that assembles the URL from dropdowns. Typing UTMs by hand is where errors start.
- **Analytics grouping.** GA4 assigns traffic to default channel groups using rules on source and medium. Choose medium values so paid traffic lands in the paid groups and email lands in Email. Confirm the current rules in GA4's documentation before finalizing the dictionary, since they change.
- **Keep personal data out.** Never put emails, names, or IDs that identify a person in a URL parameter.
- **Redirects.** Link shorteners and redirects can strip parameters. Test a final URL end to end before launch.
- **History.** Do not rewrite old campaign names in place. Keep an old-to-new mapping table so reports can be joined across the change.

## Extra output: mapping table

```
| Old campaign name | New campaign name | Status | Note |
|---|---|---|---|
```

## Worked example (fictional rows)

Standard: source from a fixed list (`meta`, `google`), medium from a fixed list (`paid_social`, `cpc`), campaign `yyyymm_objective_audience_offer`.

```
| Row | Field | Issue | Original | Corrected |
|---|---|---|---|---|
| 1 | source | Capital letter, not in the dictionary | Facebook | meta |
| 1 | medium | Space and capital | Paid Social | paid_social |
| 1 | campaign | Special character, no pattern | Spring Sale! | 202603_sales_all_spring |
| 2 | all | Valid | google / cpc / 202603_leads_smb_demo | unchanged |
| 3 | source | Ambiguous, could be one of several platforms | fb | ask: is this meta? |

Summary: 3 rows checked, 1 failing, 1 needs an answer, 1 valid.
```

Row 2 is left alone because it already follows the standard.

## Before you answer

- Is every proposed value lowercase, separator-consistent, and inside the dictionary?
- Did you leave valid values alone and ask about ambiguous ones?
- Did you warn that renaming live campaigns can split reporting history?

## Use something else when

The question is about trust in the numbers, not names: `paid-media-data-audit`.
