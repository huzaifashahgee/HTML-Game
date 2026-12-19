# CrazyGames Basic Launch Checklist — Tidelight 2.2.1

Reviewed 2026-12-19 against the current official docs linked below. These are the platform requirements reviewed for this candidate; portal prompts and review remain authoritative.

- [Requirements overview](https://docs.crazygames.com/requirements/intro/)
- [Technical requirements](https://docs.crazygames.com/requirements/technical/)
- [Gameplay requirements](https://docs.crazygames.com/requirements/gameplay/)
- [Game covers and preview video](https://docs.crazygames.com/requirements/game-covers/)
- [Basic Launch guide](https://docs.crazygames.com/resources/basic-launch-metrics/)

## Requirements and implementation
- **Basic Launch / SDK / ads:** SDK is optional at Basic Launch; ads and monetization are disabled. This standalone candidate contains no CrazyGames SDK, ad calls, ad network, account, external tracking, cross-promotion, outbound link, or custom fullscreen control. CrazyGames supplies fullscreen handling. No advertising has been added.
- **Limits:** with no SDK, total game file size is used for the 50 MB initial-download limit; the mobile-homepage threshold is 20 MB. General technical ceiling: 250 MB and 1,500 files. Exact final archive measurements and the member-by-member inventory are in `../PROJECT_MANIFEST.md`. The QA report summarizes the package validator outcome (16 regular files, 23 ZIP entries including directory entries; under 2 MB zipped and expanded). Source artwork masters are not in the runtime package. The actual portal's accounting is still to be confirmed on upload.
- **Paths and dependencies:** root entry `index.html`; all referenced local paths are relative. No build step or external runtime dependency. Browser-native Canvas 2D, requestAnimationFrame, localStorage, ResizeObserver, pointer/keyboard input and optional Web Audio are used.
- **Responsive/gameplay:** fixed 960×540 logical canvas remains 16:9 and contained at landscape and portrait sizes; portrait presentation uses surrounding space rather than stretching the playfield. Keyboard and pointer/touch controls are included. CrazyGames calls for legible content at responsive 16:9 sizes (including 907×510, 1216×684, 1077×606, 821×462, 800×450, 1080×607) and physics consistent across refresh rates. Automated geometry and simulated timing are covered by the VM test; visual legibility, browser/device performance and portal preview remain untested.
- **Content:** English; original underwater score chase, PEGI-12 compliant by design. Platform assigns the final content rating.
- **Covers:** all three separate cover images are included and dimension-checked: `../artwork/Tidelight_Cover_Landscape_1920x1080.jpg` (1920×1080), `../artwork/Tidelight_Cover_Portrait_800x1200.jpg` (800×1200), and `../artwork/Tidelight_Cover_Square_800x800.jpg` (800×800). Visual crops and title framing were inspected; each contains the title and no platform logo or promotional CTA.
- **Preview video:** current covers docs call for gameplay preview videos (15–20 seconds maximum, ≤50 MB) in landscape 1080p 16:9 and portrait 1080p 2:3. No sound, promotional text/icons or fast-forwarding; use the static cover as opening frame. Neither video is included; capture from the final actual build before submission. Do not present missing video as complete.
- **Publishing metadata:** title, descriptions, controls, tags, rating guidance, features and screenshot plan are in `../publishing/STORE_LISTING.md`. Metadata should be copied into the current Portal fields and checked against its live prompts.

## Status summary
| Area | Status | Evidence / remaining check |
|---|---|---|
| Basic Launch standalone/no SDK/no ads | Implemented | Source audit; inert `JavaScript/ads.js`; no external runtime assets. |
| Technical size/file-count | Pass locally | Exact archive and contents in manifest/report; reconfirm after Portal upload. |
| Relative paths / package assets | Pass locally | Automated ZIP member and reference validation. |
| Cover images, three required ratios | Pass locally | Files listed above; sizes/dimensions checked and visually inspected. |
| Preview video | Outstanding | Landscape and portrait actual-gameplay exports not included. |
| Responsive ratios and daily challenge behavior | Mocked tests pass | See QA report; not rendered in a real browser. |
| Real browser/device/Portal visual QA | Outstanding | No Chromium executable available; test Developer Portal Preview and devices. |
| CrazyGames review / acceptance | Not claimed | Only CrazyGames decides. |

## Pre-submission checklist
1. Upload the final 2.2 archive as a new build; preserve the verified pre-2.2 Phase 2.1 backup and v1 archive.
2. Use all three included covers and create both required preview-video formats from actual gameplay.
3. Run Portal Preview at desktop/tablet/mobile sizes; inspect menus, active HUD, all regions, pause, audio, end screen, portrait safe-area presentation, and visible text.
4. Test keyboard, mouse/touch, browser console/network, local save/reload, UTC date rollover, and low-memory Chromebook-class performance.
5. Confirm current Portal metadata, file-size limits, orientation settings, content rating and submission requirements. No local test constitutes platform approval.
