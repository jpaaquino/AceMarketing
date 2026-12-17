# ACE 001 Draft delivery verification

2026-11-18 · Artwork v0.4 · Copy v0.5 · Caption v0.4 · Approved by the user on 2026-12-05.

## Deliverables and checks

Seven numbered PNGs at 1080 × 1350; caption, accessibility descriptions, retained photo credits and README. [Review package](ACE-001-review-v0.4.zip), [contact sheet](contact-sheet-v0.4.png), [editable data](source/carousel-v0.4.json), [builder](source/build_carousel.py) and [HTML board](source/visual-direction-v0.4.html).

The full composition was inspected at approximately 395 CSS pixels per slide. Final PNGs were inspected as a 1440-pixel contact sheet (345 pixels per slide); slides 1, 5 and 6 were additionally inspected at 1080 pixels. The cover panel was shortened before export to leave clear separation from the photo credit. No text clipping or overlap was observed. The photo crops, accent marks, comparison order, fictional labels and closing checklist were checked. All seven 1080 × 1350 exports passed PNG chunk CRC integrity checks. The renderer returned no console messages.

Caption and accessibility exports match the current JSON. The four teaching comparisons and the 139-character fictional bio are retained; numbering is outside the bio text. The revised hook and closing statement introduce no statistics, guarantees or client claims. Previous artwork v0.3 is preserved in its ZIP; data, builder, board and text records are also retained.

Fonts and two tracked Unsplash downloads are reused. Attribution remains visible on photo slides and in caption/credits; rights evidence and independent-release limitations remain in assets/REGISTER.md. Images do not represent Ace people or clients.

## Instagram analysis limitation

Direct Instagram fetch was throttled; preview browser and regular browser host were unavailable. No actual Instagram feed or metrics were inspected. The revision uses the verified website reference and the local draft critique documented in [art direction](art-direction.md). Feed-specific matching remains pending accessible posts or screenshots.

## Format decision and source

The [Meta IG User Media reference](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media), read 2026-11-17, specifies image aspect ratios from 4:5 to 1.91:1, a maximum width of 1440, sRGB, and JPEG for API publication. We selected the already planned alternative of 1080 × 1350 to stay within that documented ratio range. This is an API specification, not a claim that Instagram's app cannot accept 3:4 images.

The requested production artifacts are PNG masters. If a later publishing instruction uses the API, convert copies to JPEG and verify that route's requirements. No publication or upload was attempted. Native app crop behavior and the live bio input limit were not directly tested.

## Review status

Local export and visual checks completed on 2026-11-18. The user approved artwork v0.4, copy v0.5, and caption v0.4 on 2026-12-05: “Esse conteudo esta excelente. Aprovado.” Nothing has been scheduled, uploaded or published through this workspace. The full idea backlog is unchanged. The review ZIP and exported artwork are retained unchanged; draft-era notes inside that package are historical.
