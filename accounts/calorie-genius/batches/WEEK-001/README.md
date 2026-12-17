# WEEK-001 — Calorie Genius

**Release update · Dec 6, 2026.** Day 1 is live. Days 2–7 are scheduled for Dec 7–12 at noon US Eastern. [Publication record and final captions](release/README.md). Earlier planning notes below describe the pre-publication batch.


Draft batch v0.2 · 2026-12-06 · Seven posts / 20 slides. Daily growth direction and batch production accepted; individual drafts for review. No publication dates or times assigned.

[Interactive review](review.html) · [Download package](Calorie-Genius-WEEK-001-v0.2.zip)

| Day | Item | Topic | Slides |
| --- | --- | --- | ---: |
| 1 | [CG-004 v0.4](../../content/CG-004/brief.md) | Too tired to cook? Three backup dinners | 5 |
| 2 | [CG-007 v0.2](../../content/CG-007/brief.md) | Weighed your rice after cooking? | 3 |
| 3 | [CG-006 v0.2](../../content/CG-006/brief.md) | No microwave at work? | 3 |
| 4 | [CG-005 v0.2](../../content/CG-005/brief.md) | Plain yogurt, 6g or 16g of protein? | 2 |
| 5 | [CG-008 v0.2](../../content/CG-008/brief.md) | Peanut butter banana overnight oats | 2 |
| 6 | [CG-009 v0.2](../../content/CG-009/brief.md) | Tuna in oil or water? | 2 |
| 7 | [CG-010 v0.2](../../content/CG-010/brief.md) | One pan, three plates. How much oil do you log? | 3 |

## Review and handoff

Review the seven drafts and captions in the viewer. CG-004 v0.4 is unchanged; the other six posts are revised v0.2 drafts. Rice moves to Day 2 and yogurt to Day 4. No claim that these topics have proven viral performance.

Each content folder includes final PNG exports, caption, slide copy/accessibility text, editable source, research and asset provenance. Images generated with the built-in image tool are serving illustrations; CG-004 also retains its credited Unsplash cover. Generation prompts are in source/image-prompts.json and source/image-prompts-v0.2.json. The Day 7 review screen is cropped from the published US App Store image. Its provenance is in CG-010/source/app-store.json. No paid AI APIs used.

Meal estimates use explicit ingredient weights and USDA SR Legacy data, with a Chobani reference label for overnight oats. Product comparisons use Stonyfield and StarKist US labels checked 2026-12-06. These recipes are not kitchen-tested. Approximation symbols are omitted where estimates are already labeled.

## Regeneration

Run source/calculate_nutrition.py with Python 3, then source/build_batch.py and source/package_batch.py in a Pillow environment. The current Mac environment is /Users/joaopauloaquino/Developer/AceDigitalLabs/calorie-genius-content/.venv/bin/python. Renderer references macOS Georgia/Arial; fonts and environments are not bundled. CG-004 retains its own source/render.py. Keep relative account directory structure when unpacking.

## Release and learning

Next: creative review, then a publishing instruction specifying start date and time zone. Before release, check native TikTok crops and AI labeling and verify destination TikTok @caloriegeniusapp under shared Metricool brand 8605074. No automatic Ace Instagram cross-post. No publication or replies performed.

Record available views, saves, shares, comments and follower/profile signals at 24h, 72h and seven days. The account-level follower change cannot be attributed to an individual post without evidence. Use the first 14 days to decide what to repeat; consider the additional-post experiment only after comparing quality and workload.
