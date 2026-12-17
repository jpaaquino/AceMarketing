# ACE 001 Draft delivery verification

2026-11-17 · Artwork v0.3 · Copy v0.4 · Caption v0.3 · Awaiting user review.

## Deliverables

- Seven numbered PNGs in `exports/`, each 1080 × 1350 (4:5).
- Plain-text caption and slide-specific accessibility descriptions in `exports/`.
- [Review package](ACE-001-review-v0.3.zip) and [contact sheet](contact-sheet-v0.3.png).
- Editable [slide data](source/carousel-v0.3.json), seven standalone HTML slide files, and [standard-library builder](source/build_carousel.py).
- [Current review board](source/visual-direction-v0.3.html). Original [board v0.1](source/visual-direction.html) is retained as history.

## Checks completed

The repeated comparison layout and full sequence were inspected at approximately phone width (347–390 CSS pixels); selected complex slides were also inspected at 1080 pixels. The final contact sheet uses the actual PNG exports. Removed repetitive supporting sentences to preserve readable comparison text. Corrected a slide 6 class-name collision that introduced an outer margin, then regenerated its export. Final PNG dimensions and all PNG chunk CRC checksums passed for all seven files.

The copy and artwork share the same example pairs and 139-character fictional bio, including its three line breaks. The four bio numbers are external annotations. All example slides identify the example as fictional. Every footer includes @acedigitallabs. The checklist uses drawn boxes, and the final slide retains a save CTA; sharing appears only in the caption. No agency outcomes, client stories, or process claims were invented.

The existing Playfair Display and Poppins font files and OFL records were reused. Two Unsplash photographs were retrieved using the patched tracked-download tool. Original files, metadata, download responses, license references, and credits are retained under assets/. No additional font downloads were needed.

## Format decision and source

The [Meta IG User Media reference](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media), read 2026-11-17, specifies image aspect ratios from 4:5 to 1.91:1, a maximum width of 1440, sRGB, and JPEG for API publication. We selected the already planned alternative of 1080 × 1350 to stay within that documented ratio range. This is an API specification, not a claim that Instagram's app cannot accept 3:4 images.

The requested production artifacts are PNG masters. If a later publishing instruction uses the API, convert copies to JPEG and verify that route's requirements. No publication or upload was attempted. Native app crop behavior and the live bio input limit were not directly tested.

## Review status

Local visual and file validation is complete. User approval of the finished wording and artwork remains unrecorded. No schedule or publication is authorized by this delivery. The full idea backlog remains intact.

## Photography revision validation

The revised slides 1 and 6 were inspected at 390 CSS pixels and 1080-pixel export width. The cover crop shows the work surface and hands; the bio remains legible beside the cake. Photo credits and the fictional-example label are visible. The seven actual PNGs were inspected together in contact-sheet-v0.3.png. All files remain 1080 × 1350 and pass PNG CRC checks. Slides 2–5 and 7 are byte-identical to the preceding review package. Caption and accessibility descriptions now identify the stock imagery.

Unsplash copyright license permission was checked; independent model/property release documents were not supplied. That distinction is retained in the asset register rather than represented as blanket clearance. The photographs are illustrative and are not attributed to Ace clients or partners. No contact with photographers or publication was performed. The previous ZIP and HTML review board remain available as history.
