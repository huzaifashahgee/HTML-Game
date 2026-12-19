# CrazyGames Basic Launch Compliance — Tidelight 2.2.1

Reviewed 2026-12-19. Official docs checked: [overview](https://docs.crazygames.com/requirements/intro/), [technical](https://docs.crazygames.com/requirements/technical/), [gameplay](https://docs.crazygames.com/requirements/gameplay/), [covers/video](https://docs.crazygames.com/requirements/game-covers/), [Basic Launch guide](https://docs.crazygames.com/resources/basic-launch-metrics/). Recheck live Portal requirements at submission.

## Verified current rules and build decisions
- Basic Launch allows no SDK; ads and monetization are disabled. No SDK, advertising, tracking, cross-promotion, login, external runtime dependency, network request, or custom fullscreen is in this candidate.
- With no SDK, total game file size counts as initial download: ≤50 MB; mobile homepage eligibility threshold is ≤20 MB. Total project ceiling is 250 MB and 1,500 files. Actual ZIP/archive and extracted counts are recorded in `../PROJECT_MANIFEST.md`; package validation checks against both current size thresholds.
- All runtime paths are relative. Root entry is `index.html`. Runtime has no build step or external package dependency; it uses browser Canvas 2D, requestAnimationFrame, localStorage, ResizeObserver, pointer/keyboard APIs and optional Web Audio.
- CrazyGames requires responsive legibility at common 16:9 sizes and consistent physics across refresh rates. Logical Canvas is 960×540, constrained to 16:9 without stretch. Portrait uses surrounding background and safe-area UI. Automated layout geometry, deterministic 30/144 Hz results and input/state behavior have mocked VM tests; actual visibility, device performance and portal rendering are still untested.
- The game is English, original underwater arcade content, designed to meet PEGI 12. CrazyGames assigns final rating.
- The three included cover images are: `../artwork/Tidelight_Cover_Landscape_1920x1080.jpg` (1920×1080), `../artwork/Tidelight_Cover_Portrait_800x1200.jpg` (800×1200), `../artwork/Tidelight_Cover_Square_800x800.jpg` (800×800). Dimensions and visual crops/title framing were checked. No borders, platform marks or promotional CTA.
- The current covers documentation calls for preview videos: actual gameplay, maximum 15–20 seconds and 50 MB, landscape full-screen 1080p 16:9 and portrait 1080p 2:3. No sound, promotional text/icons or fast-forwarding; use the static cover as opening frame. Neither video is included; produce before submission.

## Status
| Requirement | Local status | Qualification |
|---|---|---|
| No SDK / no ads | PASS | Source inspected; inert `ads.js` only. |
| ZIP integrity, path references, asset dimensions, file count and size | PASS | `qa/package_validation.py`; exact metrics in manifest. |
| Landscape and portrait responsive geometry | PASS in harness | Not visual/browser QA; legibility still needs Portal/device check. |
| Controls, local save migration, pause/audio toggle, progression, stats | PASS in mocked VM | No real browser/device execution. |
| UTC-date challenge deterministic sequence and rollover | PASS in mocked VM | Includes same date, different date, replay reset, midnight rollover and displayed-label assertions. |
| Three cover exports | PASS locally | Exact dimensions plus visual crop/title inspection; portal upload still pending. |
| Preview videos | OUTSTANDING | Required by current cover submission guide; two formats not in package. |
| Browser/device/Portal preview | OUTSTANDING | No Chromium executable or Developer Portal session available here. |
| Approval/publication | NOT CLAIMED | CrazyGames review only. |

## Before submission
Upload the final archive, all covers, both preview video formats, and listing metadata. Use Developer Portal Preview and real browser/device checks; inspect console/network, keyboard/touch, sound, save/reload, visual legibility, safe areas, UTC rollover and low-memory performance. Confirm live Portal orientation, rating, upload and metadata requirements. Keep the pre-2.1 and v1 archives recoverable.
