# Example output: ad-copy-writer (Google Responsive Search Ad)

> **Illustrative.** "Alder & Thread" is a fictional apparel brand. The brief and claims are invented. Character counts were checked with a script. This is a hand-written example of the intended output format, not a recorded model run. See `docs/status.md`.

## Brief recap

Linen and wool basics for people who want fewer, longer-lasting clothes. Goal: shirt-collection purchases. Approved claims: free mending for 2 years, free returns, natural fabrics.

## Variant group A: Durability angle

| Field | Text | Chars (limit 30) |
|---|---|---:|
| Headline 1 | Linen Shirts That Last | 22 |
| Headline 2 | Made to Be Re-Worn | 18 |
| Headline 3 | Free Mending for 2 Years | 24 |
| Headline 4 | Natural Fabrics, Free Returns | 29 |
| Headline 5 | Shop Alder & Thread | 19 |
| Headline 6 | Fewer Clothes, Worn More | 24 |

| Field | Text | Chars (limit 90) |
|---|---|---:|
| Description 1 | Linen and wool basics cut to last, with free mending for two years. Free returns. | 81 |
| Description 2 | Build a small wardrobe you actually wear. Browse the full linen shirt collection today. | 87 |

## Claim check

| Line | Claim | Source in brief | OK? |
|---|---|---|---|
| Headline 3 | Free mending for 2 years | Approved claims | Yes |
| Description 1 | Free returns | Approved claims | Yes |
| Headline 4 | Natural fabrics, free returns | Approved claims | Yes |

## Compliance flags

- None raised. An earlier draft of Headline 4 used "Fair Prices", which is not an approved claim, so it was replaced.

## Test plan

Group A tests a durability angle. Run against a price-led group B for at least two weeks or until each group has enough conversions to compare. Primary metric: cost per purchase. Avoid pinning headlines so the system can test combinations.
