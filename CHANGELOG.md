# Changelog

## Phase 2.2.2 — Release readiness (2026-12-19)
- Hardened local-save loading: validates object shape, bounded counters, allowed unlock/achievement IDs, selected skin, and boolean sound state; malformed values safely normalize.
- Added discrete polite status announcements for voyage start, pause/resume, completion, and region entry; removed live announcements from rapidly updating HUD/toast.
- Made pause control accessible name/title track Pause and Resume state; moved focus to the continue/results action on pause/completion.
- Ran existing Node VM tests and headless Chromium interaction smoke test; packaged as clean ZIP and refreshed QA report/manifest.
- No new gameplay, redesign, or monetization SDK.
