# Meta (Facebook and Instagram) audit checks

Last verified against public sources: 2026-12-02. See `docs/references.md`. Meta changes products and thresholds often, so confirm in Ads Manager before quoting a number.

## Data to request

- Campaign, ad set, and ad level export with spend, impressions, reach, frequency, results, cost per result, CTR, CPM
- Delivery column status per ad set (Learning, Learning Limited, Active)
- Attribution setting used for reporting
- Events Manager screenshot showing event volume and match quality
- Backend orders or leads for the same dates

## Tracking and measurement

- Is the browser pixel firing the key events? Is a server-side connection (Conversions API) also sending them?
- If both send the same event, is deduplication set up with a shared event ID? Duplicate counting inflates results.
- Event match quality: are customer identifiers (hashed email, phone) passed where permitted?
- Does the optimized event match the real goal? Optimizing for a shallow event when the goal is purchase or qualified lead is a common leak.
- Do Meta results reconcile with backend within a tolerance the user accepts? Large gaps need an explanation before spend decisions.

## Structure and learning

- Meta's learning guidance has cited about 50 optimization events within 7 days per ad set to exit learning. Meta has reportedly varied this for some objectives, so treat 50 as a heuristic and check the Delivery column.
- Many ad sets each with few events means none exit learning. Look for fragmentation: many ad sets, overlapping audiences, tiny budgets.
- Ad sets flagged Learning Limited: check budget vs. cost per optimization event, audience size, and optimization event choice.
- Frequent edits to budget, audience, or creative can reset learning. Check the edit history if available.
- Check use of Advantage+ options (campaigns, placements, audience). Note what is on, what is off, and whether the choice was deliberate.

## Creative

- Count distinct concepts, not just ads. Ten resizes of one idea is one concept.
- Fatigue signals: rising frequency, falling CTR, rising CPM over time for the same ad.
- For video: look at early-view and hold metrics if available. Weak first seconds waste spend.
- Is there a clear message for each stage of the funnel, or one message for everyone?
- Copy and creative claims: any restricted or special-category content (see Meta advertising policies)?

## Audiences and targeting

- Audience overlap between ad sets that compete in the same auction
- Exclusions: are existing customers excluded from prospecting?
- Retargeting window and size: too small to learn, or too long and stale?
- Lookalike or custom audience source quality and freshness

## Budget and bidding

- Budget vs. cost per optimization event: can the ad set realistically reach the learning benchmark?
- Bid strategy and cap fit: caps set below the achievable cost can throttle delivery.
- Budget concentration: is most spend in the best performers, or spread thin?

## Landing page and post-click

- Message match between ad and page, load speed on mobile, and whether the page tracks events properly

## Common traps

- Judging an ad set by one or two days of data
- Comparing campaigns with different attribution settings
- Reading platform-reported ROAS as incremental
- Scaling budget quickly on an ad set that is still learning
