# References

Facts that appear in the skills were checked against public documentation on 2026-12-02. Platforms change these pages often, so confirm on the live page before relying on a number.

I did not save exact article URLs for every claim. Each row names the publisher and the topic to search for in that publisher's help center or documentation.

| Topic | Where to confirm | Used in |
|---|---|---|
| Agent Skills format (SKILL.md, frontmatter limits, progressive disclosure) | agentskills.io, specification page | all skills, `scripts/validate_skills.py` |
| Meta learning phase and optimization-event guidance | Meta Business Help Center, "learning phase" | `paid-media-audit/platforms/meta.md` |
| Meta Conversions API and event deduplication | Meta for Developers, Conversions API documentation | `platforms/meta.md`, `paid-media-data-audit` |
| Google Ads RSA limits (15 headlines at 30 characters, 4 descriptions at 90) | Google Ads Help, responsive search ads | `ad-copy-writer/platforms/specs.md`, `platforms/google-ads.md` |
| Performance Max asset limits, search themes (up to 50 per asset group) | Google Ads Help, Performance Max asset groups | `platforms/google-ads.md`, `specs.md` |
| LinkedIn audience size guidance (300 minimum, 50,000 suggested, 300,000 for Sponsored Content and Messaging) | LinkedIn Marketing Solutions help center, audience size | `platforms/linkedin.md` |
| TikTok learning phase guidance (avoid edits during learning) | TikTok Ads Help Center, learning phase | `platforms/tiktok.md` |
| Snap Conversions API alongside Snap Pixel, API version deprecation | Snap for Business and Snap developer documentation | `platforms/snapchat.md` |
| Pinterest Conversions API with Pinterest Tag, Event Quality Score | Pinterest Business Help Center | `platforms/pinterest.md` |
| Gmail search operators for narrowing a mailbox by date, category, and status | Google Help, "Search operators you can use with Gmail" | `daily-inbox-triage` |
| Marketing mix modeling concepts (adstock, saturation, holdout validation) | Public MMM literature and open documentation from Google Meridian and Meta Robyn | `mmm-analyst`, `marketing-analytics-toolkit` |

## Notes on sources

- Where a number came from third-party commentary rather than platform documentation (for example the TikTok learning benchmark), the skill file says so and labels it a heuristic.
- No competitor or vendor proprietary method is reproduced. The MMM material is generic practice.
