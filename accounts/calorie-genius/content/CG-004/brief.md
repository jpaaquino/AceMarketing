# CG-004 — Too tired to cook?

- Version: 0.4; status: Draft for review, proposed direction test, 2026-12-06.
- Account: TikTok @caloriegeniusapp; English, US-first, faceless.
- User brief: genuinely useful content with sharing potential; prior three designs rejected and content disliked. ACE-001 is the quality reference. Unsplash and original illustrations explicitly encouraged.
- Topic chosen by assistant for this prototype; not approved by user. Audience hypothesis: busy adults who want easier everyday food decisions. Do not equate this with a confirmed weight-loss or fitness audience.
- Promise: three easy dinner combinations plus a shopping checklist for tired evenings.
- Sequence: recognizable moment → chicken burrito bowl → tuna salad sandwich → tomato/white-bean stew → updated grocery checklist.
- Practical value: specific example ingredient quantities for one person, clearly identified protein sources, assembly steps, cooking instructions deferred to actual packaging where relevant, consolidated grocery list. Ingredient-based calorie/protein/carbohydrate/fat estimates added in v0.3; see nutrition.md for quantities, sources and limitations. No exact prep-time, cost, satiety or individualized nutrition claims. No recipe testing has been performed.
- Share/save hypothesis: useful to a partner or friend who shares dinner decisions; grocery checklist can be saved. No evidence that this topic or design has gone viral; no performance audit completed.
- Art direction: food editorial; forest green, warm cream, terracotta; large serif headlines; appetizing photo on cover; realistic AI-generated serving images on recipe slides. Borrow Ace's hierarchy, tangible examples and pacing, not its brand palette or agency voice.
- Assets: Unsplash photograph from Shashi Chaturvedula; see assets/REGISTER.md. The user rejected the v0.1 food illustrations. Slides 2–4 now use built-in image_gen images that depict the named dishes. They are disclosed as generated serving suggestions; image appearance is not evidence of exact portions or nutrient values. The Unsplash cover remains food inspiration.
- Deliverables: five 1080×1440 RGB PNGs, caption, accessibility text, source/render.py, review.html. Format and interface clearance still require native TikTok preview before release.
- Release status is recorded below.
- Next action: review as Day 1 of WEEK-001; expansion authorized on 2026-12-06. Keep CG-001/002/003 rejected; do not silently revive them.

## Revision v0.2 — 2026-12-06

User rejected illustrations on slides 2–4 and requested actual Unsplash photography or more realistic generated images. Also questioned whether people eat the combinations and whether protein was missing. Three relevant Unsplash searches returned mismatched dishes; none of those candidates was downloaded or relabeled. Created three realistic images through the built-in generator, not a paid CLI/API workflow. Revised meals to established meal types, backed by published recipe references in research.md. These simplified adaptations are not claimed to have been kitchen-tested. Added amounts and protein-source labels without inventing gram totals. The prior v0.1 ZIP, source and review documents are preserved.

## Revision v0.3 — 2026-12-06

User said “Much better” about v0.2 and requested estimated calories/macros for each dish. Positive design feedback recorded; not treated as publication approval. Added an “Estimated per serving” strip to slides 2–4, derived from ingredient-level USDA records and a manufacturer tuna label. Clarified skinless breast, water-packed tuna, bread slice size and drained bean weights to match calculation assumptions. Sources, portion model, rounding and reproducible totals are saved in nutrition.md and source/nutrition/. Updated caption and accessibility descriptions. v0.3 remains for review, unscheduled.

## Revision v0.4 — 2026-12-06

Removed the redundant approximation symbol before calorie values on slides 2–4 at the user’s request. Retained “Estimated per serving”; all nutrition values unchanged. Updated current exports, accessibility copy, preview and delivery package. No publication instruction.

## Batch inclusion — 2026-12-06

User accepted the daily growth direction and first-week production. Current v0.4 exports are included unchanged as Day 1 of WEEK-001. Positive feedback and requested revisions are retained above; no publication instruction.

## Release · 2026-12-06

Published · 2026-12-06 08:41 America/New_York · TikTok @caloriegeniusapp · Metricool 456399098. [Live post](https://www.tiktok.com/@caloriegeniusapp/photo/7716185916347403540). See [publication record](publication.json) for the caption sent.
