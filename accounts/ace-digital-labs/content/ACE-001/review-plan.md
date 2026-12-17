# ACE 001 Review and revised production plan

Plan v0.1 · 2026-11-17 · Astra assessment of Claude's review, requested by the user. These are editorial and production decisions for the next draft, not partner approval of final copy or artwork. This document retains the review rationale. Implementation update: copy v0.4, caption v0.3, and artwork v0.3 are now produced and locally checked; see [QA](QA.md). The original board v0.1 remains history.

## Assessment

The most useful change is to carry the cover's question through four concrete examples. The previous board also failed to test the repeated teaching-slide layout. Both should be resolved before making all seven exports. Clear examples provide a plausible reason to save or share, but no evidence establishes that they will be the most shared element or improve reach.

## Adopt

- Give slides 2–5 paired examples that leave a question unanswered and then answer it. Use neutral labels such as “Fica a dúvida” and “Mais claro”, rather than red crosses and green ticks: evocative brand language is not inherently wrong, but cannot replace essential information. Keep each pair short and remove supporting prose where it repeats the example.
- Make slide 5 explicitly about the customer: “Qual é o próximo passo do cliente?” Match the checklist to it.
- Simplify slide 3's support to “Ajude quem visita a reconhecer: isso é para mim.” Keep “Para quem ou para qual ocasião?” consistent in the carousel and caption.
- Introduce the fictional confectionery on slide 2 and retain a compact “Exemplo fictício” tag on each example slide so an isolated screenshot is not misleading.
- Add “CHECKLIST” above the cover question, reduce the heading size as needed, and reserve clear space above the footer. Preserve the selected hook.
- Prototype slide 2, then check the longest comparison on slide 3 before propagating the layout. Also revise slide 6 so numbered annotations connect its information to questions 1–4.
- Use drawn checkbox outlines, controlled headline breaks, and @acedigitallabs in each footer. Keep text above any footer rule. Verify the actual exported typography rather than relying on CSS units alone.
- Use large plum step numbers for slides 2–5 and a plum closing checklist to give the sequence variation. Add Poppins 500 or 600 only if the prototype needs it; preserve font-license evidence if downloaded.
- Make the caption concrete: “bio do Instagram” and “destaques e posts fixados”. The phrasing describes the subject naturally; do not promise a search ranking benefit.

## Adapt

### Call to action

Keep the final slide focused on “Salve para revisar seu perfil.” Put a secondary, relevant sharing invitation in the caption: “Cuida do perfil com outra pessoa? Envie este checklist para ela.” The research's sharing hypothesis did not require a second prominent slide CTA. Do not add a third action such as commenting or sending Ace a DM.

### Ace connection

Use the confirmed positioning as a short proposed caption line: “A Ace Digital Labs trabalha com gestão estratégica do Instagram.” Do not use “é por aí que começamos a cuidar de um perfil”: that asserts a specific client workflow the partners have not confirmed. No additional permission is needed to draft the factual alternative.

### Worked bio

The current four-line bio is exactly 130 Unicode characters including three line breaks, verified directly from copy.md. Keep this observed count distinct from verification of the platform limit and a real profile rendering. Numbering should be annotation outside the bio, not part of text the reader would copy.

Remove the unsupported downward arrow rather than inventing a real-looking destination. Proposed last line: “Cardápio pelo WhatsApp no link do perfil”. Recount the revised four-line example during the copy pass. Allow natural wrapping; Claude's statement that a real bio displays the occasion on one line is not a reliable layout rule. Width varies by device and font. Do not shrink text merely to force one line.

### Aspect ratio and platform claims

A 1080 × 1440 (3:4) master is a reasonable candidate because it provides more vertical room. It is not a fix for overloaded copy and is not yet a verified export decision in this workspace. Keep the current 4:5 board as a historical draft; determine the production ratio before building all seven slides.

Direct verification attempts on 2026-11-17:

- [Instagram photo-resolution Help page](https://help.instagram.com/1631821640426723): returned HTTP 429. Claude's secondary sources report 3:4 support, but a successful primary-source check was not obtained in this pass.
- [Instagram Creators hashtag announcement](https://www.threads.com/@creators/post/DSalXGPCWM4): inaccessible through the web tool. Do not record a verified universal five-hashtag cap or exact rollout date from this review.
- Current bio length was counted locally; the current Instagram bio field limit and actual paste behavior were not directly verified.

No hashtags are necessary for this draft. If included later, use at most five relevant tags as an editorial ceiling and verify the publishing surface. This is not a claim that five hashtags improve performance. Do not base the design on an assumed universal profile-grid crop; inspect the intended cover crop when the publishing surface is available.

## Ordered production plan and completion

1. **Completed — Copy v0.3 and caption v0.2:** implement the accepted examples, wording consistency, customer-focused fourth question, revised bio line, and CTA hierarchy. Update preliminary accessibility text. Recount the bio and keep all examples explicitly fictional.
2. **Completed — Production dimensions:** 1080 × 1350 selected using the Meta publishing API specification; see QA.md. Original plan: verify current Instagram photo requirements from an accessible primary source or the intended publishing surface. Prefer testing 1080 × 1440 if supported; retain 1080 × 1350 as the alternative. Record the actual evidence and chosen format.
3. **Completed — Visual direction v0.2:** prototype slides 1, 2, 3, 6, and 7 so the cover, repeated comparison structure, longest example, annotated bio, and dark checklist are all represented. Preserve board v0.1 as a previous draft.
4. **Completed — Readability check:** inspect those samples at approximately 360–390 CSS pixels and at export size. Check accents, line wraps, comparison labels, fictional tags, checkbox visibility, contrast, footer clearance, and usable margin around the cover. Body text must remain comfortably readable; shorten content before reducing it to fit.
5. **Completed — Production:** create the full seven-slide sequence, editable sources, and numbered PNG exports with consistent dimensions. Check every slide individually and the whole sequence for repetition and continuity.
6. **Pending user review — Delivery review:** finalize caption and image-specific accessibility descriptions; retain source and font records; present the actual copy and complete carousel in the conversation. Record approval only for the version actually reviewed. Publishing remains a separate authorized action.

## Scope of this update

The idea backlog is preserved. The original review plan did not add photographs. A subsequent user instruction authorized two Unsplash photos, now implemented in artwork v0.3. No fictional result, lead magnet, agency package, external sending, or publication was added. The immediate next action is user review of the exported set and caption.

## 2026-11-18 user-directed refinement

Artwork v0.4 preserves the practical comparisons and four-question structure, while copy v0.5 strengthens the cover and closing statement. See [art direction](art-direction.md) for the critique, implemented composition changes and unavailable Instagram feed audit. Current package: [v0.4](ACE-001-review-v0.4.zip). User approval remains pending.
