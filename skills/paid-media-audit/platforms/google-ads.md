# Google Ads audit checks

Last verified against public sources: 2026-12-02. See `docs/references.md`. Google changes campaign types and recommendations often, so confirm in the account before quoting a number.

## Data to request

- Campaign, ad group, keyword, search terms, and asset reports for at least 30 days
- Conversion actions list with primary or secondary status and counting method
- Impression share columns: lost to budget, lost to rank
- Performance Max channel and asset group reports, if used
- Merchant Center diagnostics for Shopping or retail PMax
- Backend sales or CRM data for the same dates

## Tracking and measurement

- List conversion actions. Which are primary (used for bidding) and which are secondary? Primary actions that are shallow or duplicated distort bidding.
- Is enhanced conversions or offline conversion import in place where the goal is leads or high-value sales?
- Do platform conversions reconcile with backend within an accepted tolerance?
- Is the conversion value meaningful (revenue, margin, or lead value) or a placeholder?

## Search

- Brand and non-brand separated? Blended reporting hides how much of the result is demand that already existed.
- Search terms report: share of spend on irrelevant terms, negatives in place, intent mix.
- Match types and bid strategy fit: automated bidding needs enough conversion volume to learn. Check volume against the strategy chosen.
- Responsive search ads: up to 15 headlines (30 characters each) and 4 descriptions (90 characters each). Check variety and pinning. Over-pinning limits testing.
- Extensions and assets: sitelinks, callouts, structured snippets, and images present and relevant.
- Impression share lost to budget vs. lost to rank. They need different fixes: budget vs. quality and bids.

## Performance Max

- Asset groups: Google's guidance is one theme or audience per asset group. Check for one catch-all group.
- Asset coverage: text, images, and video in every group. If no video is added, Google may auto-generate one, which the user may not want.
- Search themes: up to 50 per asset group, and they are additive signals, not strict targeting.
- Audience signals: relevant first-party lists and custom segments used as guidance.
- Brand exclusions and negative keywords applied where PMax is cannibalizing brand search.
- Final URL expansion: on or off, and whether that was a deliberate decision.
- Give new campaigns enough time to ramp. Google has recommended several weeks. Check current guidance and avoid judging early.
- Channel performance report: where spend is actually going.

## Shopping and feeds

- Product feed quality: titles, attributes, GTINs, availability, price accuracy, disapprovals
- Segmenting products by margin or performance with custom labels

## Budget and bidding

- Budget-limited campaigns that are profitable vs. unprofitable campaigns that are not
- Target ROAS or CPA values set from real margins, not guesses
- Bid strategy changes in the last 30 days

## Landing page

- Message match, speed, mobile experience, and tracking on the page

## Common traps

- Treating PMax as one channel instead of a mix
- Blended brand and non-brand ROAS
- Optimizing to a micro-conversion that does not predict revenue
- Changing targets weekly and never letting a strategy settle
