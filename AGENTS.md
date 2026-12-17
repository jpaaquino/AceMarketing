# Ace Digital Labs content workspace

## Purpose and context

This project plans and produces Instagram content for Ace Digital Labs, a marketing agency focused on strategic management of Instagram accounts. The user and their wife Luciana are partners in the business. Ace also wants to develop and promote its technology offer. Ace’s first carousel is scheduled. The workspace also manages app social content, starting with Calorie Genius on TikTok (authorized 2026-12-06).

- Website: https://acedigitallabs.com
- Instagram: https://www.instagram.com/acedigitallabs/
- Start with Ace's own account. Keep the structure reusable for future client accounts.
- This is a content production workspace. Do not scaffold an application or introduce build dependencies unless the work requires it.

## Read before working

1. Read `README.md` for the workspace map.
2. Read the relevant `accounts/<account-slug>/BRAND.md` and account-specific instructions for facts, positioning, and working assumptions. Ace guidance below is specific to Ace; Calorie Genius uses English, US-first, faceless educational carousels.
3. Read `docs/WORKBOARD.md` and the relevant content item's `brief.md` for current work.
4. Follow `docs/CONTENT-WORKFLOW.md`; record durable decisions in `docs/DECISIONS.md`.

The user's latest instructions override working assumptions. Separate user-confirmed facts, public website statements, proposed creative directions, and unresolved questions. Do not turn a draft into an approved decision.

## Multi-account operations

- When important evidence or account access is missing, ask the user directly and continue any independent work. The user confirmed this preference on 2026-12-12.

- Metricool brand 8605074 (acedigitallabs) serves Ace Instagram @acedigitallabs. Its TikTok slot is designated for Calorie Genius @calorie.genius.app. Read back the live network and exact handle before releasing food posts. If the connection is absent or points elsewhere, keep the posts in draft. Select one network per account.

- Active accounts are Ace Digital Labs (Instagram, ACE-), Calorie Genius (US-first TikTok, CG-) and Vamos Espanha! (Brazilian TikTok, VE-). The original TikTok @caloriegeniusapp became @vamosespanha on December 13, 2026. Manage Vamos from the owner’s phone. Keep Calorie Genius results from before the rename with that campaign and identify its original account.
- Keep app development separate. Read existing code and marketing records for evidence; do not modify an app to create social content.
- Preserve legacy IDs and historical approvals/rejections when onboarding. Code presence is not proof of a released feature.
- The user wants a browser-based handoff using each operator’s ChatGPT subscription, without OpenAI API credits. No cloud migration is complete; connections and portable rendering must be tested separately.

## Brand and editorial guidance — Ace account

- Lead with strategic Instagram management and the business problem the content helps solve.
- Introduce technology through concrete business needs. Do not invent packages, prices, delivery promises, or capabilities. The website already mentions technology, but the new offer's scope remains open.
- Use the human, warm, conversational Instagram voice confirmed by the user. Ground writing in people, real stories, listening and care; recognize the reader’s existing expertise. For Ace copy, read accounts/ace-digital-labs/research/instagram-voice-2026-12-05.md, based on 11 actual captions retrieved through Metricool. Its detailed writing rules are evidence-based editorial guidance, not invented user approvals. Avoid a lecturing tone, formulaic marketing language and guaranteed outcomes.
- Use Brazilian Portuguese as the provisional language for Ace audience-facing drafts, based on the website's default language. Confirm the language and market in each brief; this is not a confirmed account-wide rule.
- For Ace carousel posts, default to short, natural, welcoming captions in everyday language. Complement the slides instead of repeating their content; use a simple opening and one clear invitation. Avoid generic marketing slogans, formulaic phrasing, and unnecessary explanations. Longer captions are exceptions when the content needs them. Confirmed user preference, 2026-12-05.
- Keep internal documentation in English unless requested otherwise.
- Do not invent results, testimonials, follower counts, client stories, or partner responsibilities. Attribute public claims and verify their suitability before reuse.
- Keep the partners' personal relationship as internal context unless they request it in public content.
- Do not claim to have inspected Instagram posts or visual branding when access was unavailable.

## Content and asset handling

- Keep account-specific material under `accounts/<account-slug>/`; do not mix clients' assets, voice, metrics, or credentials.
- Give every content item a stable ID and its own folder. Start Ace items at `ACE-001`; use filenames such as `slide-01.png` and `caption.md` when those deliverables exist.
- Track each item in `docs/WORKBOARD.md`, linking its brief. Record status, next action, dependencies, and published URL when available.
- Keep editable sources, downloaded assets, and final exports separate within each item's folder. Create those folders only when needed.
- Use the global `ace-images` MCP server and `$stock-photo` skill for stock photography; Unsplash is configured. The shared runtime is independent of this project; keep Ace strategy in this repository. See `docs/STOCK-IMAGES.md` for setup, credentials location, and verification. Pixabay and Pexels are not configured.
- Create custom diagrams, illustrations, and branded graphics as needed; the user confirmed stock sourcing is for photos. Distinguish generated illustrations from real photographs.
- Always retain attribution links and license evidence internally. For Ace final artwork and audience-facing captions, omit visible stock-photo credits when the asset license permits use without attribution (user preference confirmed 2026-12-05). Keep required attribution in API-powered search/results previews, using returned Unsplash URLs and photographer/profile links. Do not waive attribution required by a different asset license or apply this Ace preference to other clients without confirmation. Use the patched download tool for chosen photos so download events are tracked. Keep searches tied to specific content briefs; do not bulk harvest.
- Use `templates/ASSET-REGISTER.md` to record source URLs, provider asset IDs, creators, license terms/evidence, attribution requirements, download dates, and placement. An image search result alone does not establish usage rights.
- Never present stock models as Ace partners or clients. Do not invent license clearance or attribution details.
- Keep credentials out of documents and version control.
- Preparing drafts and local exports is within the content workflow. Publishing, scheduling, or sending material externally requires the user's instruction for that action. Preserve authorization already given; do not repeatedly ask.
- Record approval only when actually given, with reviewer, date, and version. Revisions after approval need their status updated.
- Update the workboard and relevant decision records as work progresses. Keep unknown dates, metrics, and owners explicitly unset rather than guessing.

## Mac storage and memory discipline

This Mac repeatedly runs out of disk space during mobile development. Apply these defaults unless the user explicitly requests otherwise.

- Before a substantial build, check free space. Below 20 GiB, avoid launching another full build; explain the space requirement and reclaim only disposable outputs created by this task, or ask for a concrete cleanup choice.
- Reuse the project's existing build/DerivedData location. Do not create a new full cache under /tmp or .derived for each task. Concurrent builds must not share a writable build directory; serialize when practical, or use an isolated task-owned directory and remove it when finished.
- If an isolated temporary build is necessary, record its exact path and ownership. After build processes exit, retain requested deliverables and necessary diagnostics, then delete only this task's regenerable build output. Preserve modified dependency checkouts and never sweep arbitrary temporary folders.
- Prefer one heavy build at a time within the task. Check for other active builds and avoid adding unnecessary parallel work on this machine.
- Reuse existing simulator devices. Start only those needed for the current test. Shut down only devices this task started, after verification; never interrupt devices or emulators owned by the user or another task.
- Do not clear active global Gradle, SwiftPM, or CocoaPods caches as routine maintenance: repeated rebuilding wastes time and space. Do not delete release archives, source files, simulator data, or macOS swap files without specific authorization.
- At completion of build-heavy work, report retained temporary build outputs and their size if any, and flag free space below 20 GiB.
