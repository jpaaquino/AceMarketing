# Ace Digital Labs social content workspace

A workspace for planning, creating, reviewing, and tracking social content for Ace and its apps. The active accounts are Ace Digital Labs on Instagram, Calorie Genius on US-first TikTok and Vamos Espanha! on Brazilian TikTok. Each has its own brand guidance and publishing records.

## Start here

- [Agent instructions](AGENTS.md): context and rules for future work.
- [Brand brief](accounts/ace-digital-labs/BRAND.md): confirmed facts, public positioning, and open brand choices.
- [Idea backlog](accounts/ace-digital-labs/IDEAS.md): researched concepts, selections, and future topics.
- [Workboard](docs/WORKBOARD.md): priorities, content pipeline, and next actions.
- [Content workflow](docs/CONTENT-WORKFLOW.md): how an idea becomes a reviewed deliverable and a measured post.
- [Decision log](docs/DECISIONS.md): decisions and assumptions to revisit.
- [Stock image setup](docs/STOCK-IMAGES.md): the Unsplash MCP connection and verification.
- [First carousel brief](accounts/ace-digital-labs/content/ACE-001/brief.md): starting point for the first post.

## Calorie Genius onboarding — 2026-12-06

- [Brand and confirmed direction](accounts/calorie-genius/BRAND.md): English, US-first, faceless educational carousels.
- [Creative reset](accounts/calorie-genius/PILOT.md): original batch rejected; WEEK-001 now contains seven drafts for review.
- [Research and historical reconciliation](accounts/calorie-genius/research/onboarding-2026-12-06.md).
- [Current prototype](accounts/calorie-genius/content/CG-004/review.html): five slides, photography and realistic generated meal images. The old v0.1 ZIP is rejected historical material.
- From December 13, Calorie Genius uses TikTok @calorie.genius.app and the verified TikTok slot in Metricool brand 8605074. Check the [workboard](docs/WORKBOARD.md) for the live connection and queue. Ace uses Instagram @acedigitallabs in the same brand.

## Vamos Espanha!

The original TikTok account became @vamosespanha. The owner manages it from their phone. It serves Brazilians learning Spanish for Spain. [Vamos account brief](accounts/vamos-espanha/BRAND.md)

## Structure

```text
accounts/
  ace-digital-labs/
    BRAND.md
    IDEAS.md
    content/
      ACE-001/
        brief.md
docs/
  CONTENT-WORKFLOW.md
  DECISIONS.md
  WORKBOARD.md
templates/
  CONTENT-BRIEF.md
  ASSET-REGISTER.md
```

When production starts, add `copy.md`, `caption.md`, `assets/`, `source/`, and `exports/` inside the relevant content folder as needed. Track image provenance in that item's `assets/REGISTER.md` using the asset register template. Store actual post metrics in an item-level `results.md` after publication.

For a new client, create `accounts/<client-slug>/BRAND.md` and an independent `content/` directory. Establish its audience, offer, language, brand assets, and reviewer before adapting content. Use a unique account prefix for content IDs and add its items to the workboard.

No application build is needed. A shared user-level Python environment runs the global stock photography MCP server; the `$stock-photo` skill supplies the reusable workflow. This workspace contains planning documents, image-sourcing tools, and the ACE-001 seven-slide draft with editable sources and PNG exports. ACE-001 is scheduled in Metricool for 2026-12-07 at 11:00 America/Sao_Paulo; see the workboard.

- [Calorie Genius first-week batch](accounts/calorie-genius/batches/WEEK-001/README.md): seven posts, 20 slides, captions and primary-source records. Day 1 published December 6; six posts scheduled December 7–12.
