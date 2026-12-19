# Tidelight — Phase 2.2.1

**Ride the glow.** Incremental continuation of the existing HTML5 game; no redesign. It is a standalone CrazyGames Basic Launch candidate. The v1 and Phase 2.1 archives are preserved separately.

## Play
Steer the lantern skiff on a contained 16:9 playfield for a 95-second voyage through Glowing Shoals, Moonglass Pass, Kelp Cathedral and Lantern Trench. Region palettes, scenery, obstacle patterns and pickup sets vary; speed and spawn frequency rise gradually.

- Desktop: ← / → or A / D; opposite directions cancel. Space or ↑ uses a charged Glow Burst for +25 score. Escape/P pauses.
- Touch: drag horizontally in the playfield; tap the glowing Glow Burst button when charged. Top-right controls pause and sound.
- Lights, pearls, prisms and fireflies have different point values and charge the burst. Four-pickup streak steps raise the score multiplier. Near misses award a small bonus; reef brushes subtract score and reset the streak.
- Tideglass unlocks after 15 lifetime lights; Abyssal unlocks after a 350 best score. Select unlocked skiffs from the menu.
- Four saved milestones. End-of-run stats include score, lights, best streak, near misses, reef brushes, regions and time.
- The daily course uses a deterministic UTC date seed. Each new run refreshes it, including after UTC midnight while the page remains open. Players on the same UTC date get the same initial course sequence; there is no online leaderboard.

## Run locally
From this directory, serve the folder with any static server. Example: `python3 -m http.server 8000`, then visit `http://localhost:8000`. Root entry is `index.html`; keep relative paths. No build step, backend, network call or third-party runtime package is required.

## Saving and privacy
Versioned localStorage holds best score, total lights, runs, unlocks, achievements, selected skiff and sound preference. The game migrates the v1 `tidelight-best` and `tidelight-sound` keys. No accounts, cloud save, analytics, personal-data collection or in-game advertising.

## CrazyGames Basic Launch
No CrazyGames SDK or advertising is integrated; no custom fullscreen control, external ads or cross-promotion. CrazyGames supplies fullscreen handling. Use the included three covers and the listing content in `publishing/STORE_LISTING.md`. Current CrazyGames submission guidance calls for landscape and portrait gameplay preview videos; those are not included and remain outstanding. Run the uploaded build in Developer Portal Preview before submission. Platform approval is not claimed.

## Project files
- `index.html`, `CSS/game.css` — runtime entry, responsive 16:9 stage, menus and HUD.
- `JavaScript/game.js` — Canvas gameplay, input, saves, progression and UTC-seeded daily course.
- `JavaScript/ads.js` — inert future platform-integration seam; no SDK or ad calls.
- `artwork/` — three official-size cover JPGs. Large editable PNG masters are part of the source project but excluded from the runtime ZIP.
- `publishing/STORE_LISTING.md` — accurate listing, controls, content-rating wording and screenshot plan.
- `docs/` — Basic Launch checklist, compliance status, future-only SDK guidance.
- `qa/phase2_runtime_test.cjs` — mocked Node VM integration and daily-seed tests.
- `qa/runtime_smoke_test.cjs` — legacy lightweight launch/95-second/persistence smoke test; resolves the game path relative to its own file and runs from the project root.
- `qa/package_validation.py` — standard-library ZIP/path/asset/dimension/size validator.
- `qa/TEST_REPORT.md` — executed test results and explicit browser/Portal limitations.
- `PROJECT_MANIFEST.md` — project and package inventory, byte sizes, hashes, build facts and test references. The manifest and sync log are workspace/docs files, not runtime files in the ZIP.

## Phase 2.2.1 verification
No gameplay changes were required. This pass repairs the legacy test harness path/mocks, corrects publishing age-rating language, and refreshes the hash/inventory manifest. Automated tests are mocked/local checks—not browser, device or Developer Portal QA.
