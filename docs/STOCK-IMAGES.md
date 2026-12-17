# Stock photography connection

Updated: 2026-11-22. Unsplash now runs from a shared user installation, available to all local Codex projects. Pixabay and Pexels are not configured.

## Shared MCP and skill

- MCP name: `ace-images`, registered globally in Codex.
- Installation: `~/.local/share/stock-photo-mcp/`, independent of this repository.
- Global skill: [stock-photo](/Users/joaopauloaquino/.codex/skills/stock-photo/SKILL.md), automatically discoverable or invocable as `$stock-photo`.
- Maintenance and recovery: [shared installation notes](/Users/joaopauloaquino/.local/share/stock-photo-mcp/INSTALLATION.md).
- Unsplash app: [Ace Digital Labs Content](https://unsplash.com/oauth/applications/1136682). Last-known tier: Demo, 50 requests/hour shared across projects; production access has not been requested.
- Credentials: private file at `~/.config/stock-photo-mcp/unsplash-access-key` (0600 inside a 0700 directory). No key is embedded in the project or MCP registration.

The connection name and Unsplash referral identifier are retained for compatibility. They contain no editorial strategy. Ace's brand guidance stays in this repository; other projects use their own briefs and asset directories.

Reload the MCP client or start a fresh session to load the moved registration and new skill. Already-running processes can still use their earlier configuration until reloaded.

## Using photos in this project

Search using `providers: ["unsplash"]`, a brief-specific query, and `include_attribution: true`. Present previews using returned image URLs, with photographer and Unsplash credit links. Download chosen photos with the patched tool so download events are recorded; it stops if tracking fails.

Supply an absolute output path under the relevant content item's `assets/` folder. Relative file destinations are rejected. Record provenance and usage details in that item's register using [the asset template](../templates/ASSET-REGISTER.md). Check actual image dimensions before production; upstream size labels do not guarantee camera-original resolution.

## Migration and verification

The modified upstream checkout was moved intact into the shared installation. The former `.local/tools/image-search-mcp` and `.local/image-search-venv` paths now point to shared source and runtime through symlinks; the duplicate local venv was removed. The old credential path is a compatibility symlink to the new private file.

The project [launcher](../scripts/start-image-search.py) and [smoke-test command](../scripts/test-image-search.py) now delegate to the shared installation. [Patch](../scripts/unsplash.patch) and [dependency lock](../scripts/image-search-requirements.lock) remain as recovery copies; the canonical versions are in the shared installation.

Verification on 2026-11-22 passed from outside AceMarketing: MCP discovery, Unsplash search and details, attribution, tracked download, and rejection of relative paths. The temporary test image was deleted. Postman independently discovered all three tools, and the global skill passed validation. Run `python3 scripts/test-image-search.py` only when another live check is needed; it consumes API quota.
