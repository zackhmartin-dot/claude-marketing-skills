# TikTok audit checks

Last verified against public sources: 2026-12-02. See `docs/references.md`. TikTok changes Smart+ and learning guidance often, so confirm in Ads Manager and the help center.

## Data to request

- Campaign, ad group, and ad level export with spend, impressions, clicks, CTR, CPM, conversions, cost per conversion
- Video metrics if available (2-second and 6-second view rates, average watch time, completion)
- Campaign type per campaign (Smart+ or manual) and bid strategy
- Events Manager or pixel and Events API status
- Backend orders or leads for the same dates

## Tracking and measurement

- Is the pixel firing the key events? Is a server-side connection (Events API) also sending them?
- Deduplication when both send the same event
- Attribution window used for reporting. Longer click windows can show conversions that shorter ones miss, so check that comparisons use the same window.
- Do TikTok conversions reconcile with backend within an accepted tolerance?

## Campaign setup and learning

- Smart+ vs. manual: was the choice deliberate, and is each tested fairly (same budget, same time, same creative inputs)?
- TikTok's help center advises avoiding pausing, budget cuts, bid reductions, and targeting changes during the learning phase. Several third-party sources cite about 50 conversions within 7 days as the learning benchmark. Treat that number as a heuristic and verify in the account.
- Edits within the first 7 days of a new campaign are a common reason for unstable results. Check the change history.
- Search Ads campaigns have their own, lower data guidance in the help center.

## Creative (the main lever on TikTok)

- Volume and variety: TikTok's systems favor having multiple creatives to test. A single video is a risk.
- Native feel: vertical, sound-on, filmed or edited like organic content, not repurposed TV spots or static banners
- Hook: first two seconds. Look at early-view metrics if provided.
- Spark Ads (boosting organic or creator posts) vs. standard ads: used or not?
- Fatigue: falling CTR and rising CPM for the same creative over time
- Creator or UGC content: rights and disclosure in place?

## Audiences

- Broad vs. narrow targeting and whether results justify the choice
- Custom audiences and exclusions (existing customers)
- Audience overlap across ad groups

## Budget and bidding

- Budget vs. cost per conversion: can the ad group realistically reach the data volume it needs?
- Cost cap or ROAS target set from real margins
- Scaling pace: large jumps can destabilize delivery

## Landing page

- Mobile speed and message match from a short-form video to the page

## Common traps

- Judging a campaign on day 2
- Running one hero video for months
- Reading view-through attribution as incremental without a cross-check
- Treating TikTok like a search channel
