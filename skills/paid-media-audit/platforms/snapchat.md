# Snapchat audit checks

Last verified against public sources: 2026-12-02. See `docs/references.md`. Snap updates its APIs and ad products often, so confirm in Ads Manager and the developer docs.

## Data to request

- Campaign, ad squad, and ad level export with spend, impressions, swipes, conversions, cost per conversion
- Attribution window and view-through settings in use
- Events Manager screenshot showing Pixel and Conversions API status
- Creative list with format (single image, video, collection, story) and length
- Backend orders or leads for the same dates

## Tracking and measurement

- Snap's documentation recommends implementing the Conversions API alongside the Snap Pixel for web advertisers. Check whether both are in place.
- If both send the same event, is deduplication configured so conversions are not double counted?
- Conversions API version: Snap has stated that an older version (v2) was to be deprecated in early 2025. Confirm the integration uses the current version.
- Snap reports post-view and post-swipe results. View-through conversions can be a large share, so check the split and treat them with caution.
- Reconcile Snap conversions against backend. Large gaps need an explanation before budget moves.

## Creative

- Full-screen vertical format, designed for fast attention
- Message in the first seconds, not after a logo animation
- Variety of concepts, not only resizes
- Fatigue: falling swipe-up rate or rising cost per conversion for the same ad over time
- Sound and captions: assume both on and off viewing

## Audiences

- Targeting breadth vs. delivery
- Custom audiences and exclusions
- Younger audience skew: check that creative and offer fit, and that any age-related ad policies are respected

## Budget and bidding

- Optimization goal matches the real objective
- Budget vs. cost per conversion for each ad squad
- Spend concentration in the better performers

## Landing page

- Mobile speed, message match, and checkout friction

## Common traps

- Counting view-through conversions as proof of performance
- Pixel only, no server-side events
- Reusing creative from other platforms without adapting the format
- Judging results before enough conversions exist
