# Tidelight Phase 2.2.1 — Final Release-Integrity QA Report

**Build date:** 2026-12-19 (Asia/Dubai). **Release scope:** packaging, documentation and verification correction only; no gameplay redesign, no advertising SDK, and no cover-art changes. See `PROJECT_MANIFEST.md` for the exact final archive measurements, SHA-256, per-member inventory and hashes. The manifest is deliberately outside the runtime ZIP because a manifest containing its own ZIP hash would create a self-referential build; its permanent Google Drive location is documented there and in `STORAGE_SYNC_LOG.md`.

## A. Executed and passed

Commands run against the final Phase 2.2.1 source tree, from the project root:
- `node --check JavaScript/game.js` — PASS.
- `node --check JavaScript/ads.js` — PASS.
- `node --check qa/phase2_runtime_test.cjs` — PASS.
- `node --check qa/runtime_smoke_test.cjs` — PASS.
- `node qa/phase2_runtime_test.cjs` — PASS using Node VM mocks for DOM, Canvas 2D, requestAnimationFrame, localStorage, audio and injectable UTC clock. It checks responsive 16:9 containment geometry (907×510, 1216×684, 800×450, 800×1200, 1080×607), v1 best/sound migration, opposed keyboard input, touch drag, pause/resume, sound toggle, Glow Burst, collision, 95-second run/four regions, stats, achievements and best-score save. Simulated 30 Hz and 144 Hz results match (score 128, Kelp Cathedral, one stored collectible). Daily challenge checks: same-date traces identical, dates distinct, replay resets, UTC rollover matches a fresh VM and displayed date. This is a mocked runtime test, not a browser test.
- `node qa/runtime_smoke_test.cjs` — PASS from project root: launch, simulated 95-second update/render, result state and best-score persistence; no exceptions. The test resolves its game script relative to `__dirname`.
- `python3 qa/package_validation.py ../Tidelight_Phase2_2_1_Basic_Launch.zip` — PASS on the exact final Phase 2.2.1 archive. Checks ZIP CRC, safe paths, local HTML/CSS references, three cover image dimensions, file count and archive/extracted size limits. The final archive's compressed size, extracted-byte total, regular-file/ZIP-entry counts and SHA-256 are recorded canonically in `PROJECT_MANIFEST.md`, independently remeasured from the final archive. No Phase 2.1 or earlier Phase 2.2 measurements are carried forward.
- `unzip -t ../Tidelight_Phase2_2_1_Basic_Launch.zip` — PASS; no ZIP errors.
- Independent final audit calculated archive SHA-256, extracted byte sum, regular-file count and SHA-256 for each ZIP member directly from the archive; compared final project-member content hashes to archived member hashes. See manifest inventory.

No automated check failed in this final run. Historical Phase 2.1 and Phase 2.2 package measurements are not used as evidence for this archive.

## B. Executed and failed

- None in the final Phase 2.2.1 audit run.

## C. Not executed

- None of the commands in section A are claimed unexecuted. The Drive ZIP's metadata confirmation is recorded in `STORAGE_SYNC_LOG.md`; this audit does not claim downloaded-byte/hash comparison of the Drive ZIP.

## D. Requires real browser/device testing

Not performed: graphical Chrome/Edge/Safari/Firefox testing, real visual/responsive legibility review, browser console/network inspection, physical touchscreen and audio testing, assistive-technology QA, memory/performance profiling or device-specific testing. Node VM mocks do not establish these results.

## E. Requires CrazyGames Portal verification

Not performed: Developer Portal Preview, platform upload/accounting, final live metadata and orientation prompts, submission/review, acceptance or publication. No approval is claimed. Actual-gameplay landscape and portrait preview videos remain outstanding per the reviewed submission guidance.

## Package-validation scope and Drive status

The Phase 2.2.1 package validator defaults to `../Tidelight_Phase2_2_1_Basic_Launch.zip` relative to this project location (unless an archive path is explicitly supplied), preventing an accidental default run against a Phase 2.1 artifact. Final archive metrics are recorded once in `PROJECT_MANIFEST.md`; do not use stale Phase 2.1/2.2 values. Drive upload verification details and file IDs are in `STORAGE_SYNC_LOG.md` and the manifest. Previous releases are retained, and no local files were deleted before upload verification.
