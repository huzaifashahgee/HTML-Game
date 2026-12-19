# Tidelight — Phase 2.2.2 Release Readiness

A stabilization and QA continuation of the Phase 2.2.1 HTML5 game. No new gameplay or redesign was introduced; changes are limited to defensive local-save normalization and accessibility state announcements/control labels. No CrazyGames monetization SDK is included.

## Run
Serve this directory statically (`python3 -m http.server 8000`) and open `http://localhost:8000/`. `index.html` is the launch-root entry point. No build step, backend, or third-party runtime dependency is required.

## Controls
Desktop: ← / → or A / D to steer, Space or ↑ for charged Glow Burst, Escape/P to pause. Touch: drag in the playfield; tap Glow Burst when charged. Sound and pause are in the top bar.

## QA status
Automated Node VM integration and smoke tests pass. A real headless Chromium launch/pause/resume check passed with HTTP 200 and no page errors or failed requests. This was a desktop browser automation smoke check, not a full visual/browser matrix, physical-device test, screen-reader audit, performance profile, or CrazyGames Portal review. See `qa/TEST_REPORT.md` for exact scope, status and manual steps.

## Package & changes
The package is a clean ZIP with a single `tidelight/` root containing the launch-root `index.html`, runtime files, artwork, documentation and QA harness. The final SHA-256 and inventory are in `PROJECT_MANIFEST.md`. The manifest is outside the ZIP because it records the ZIP's own hash.

- Save data is schema-normalized on load; invalid JSON/types/ranges fall back safely, recognized legacy best/sound keys migrate, and values are bounded.
- Rapidly changing HUD/toast content is not a live region. Discrete voyage, pause/resume, completion and region states use a dedicated polite status region.
- Pause control accessible label and title follow the actual action (Pause/Resume).

## Outstanding
Full Chrome/Edge visual matrix and actual browser/device/audio/touch testing; assistive-technology review; Developer Portal Preview and submission review; gameplay preview videos. No CrazyGames approval is claimed.
