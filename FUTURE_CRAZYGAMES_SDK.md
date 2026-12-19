# Future CrazyGames SDK Integration — Not Integrated

Phase 2 remains a Basic Launch candidate. It intentionally contains no CrazyGames SDK script, ads, external services, or simulated SDK event. The inert `JavaScript/ads.js` seam keeps gameplay independent of platform integration.

If selected for a later Full Launch, re-read the official current HTML5 SDK docs and add integration only in a reviewed release:

1. Detect an actual CrazyGames runtime safely; standalone local/independent hosting must remain fully playable without SDK availability.
2. Connect gameplay start/stop to actual playable, paused, and ended states; never fire start while still on the menu.
3. For a future rewarded ad, show only an explicit optional choice and grant the stated reward only after the SDK's successful completion callback. No reward-ad UI exists now.
4. Request an interstitial only at a natural run transition, under the current SDK's policy and frequency requirements. Pause game simulation and audio before a request; resume correctly on every success/error/disabled path.
5. Ads remain disabled in Basic Launch. Never add third-party ads or fake ad result callbacks.
6. Cloud save is not implemented. If added later, use documented Data module API, schema/version migrations and local fallback. Current best score, skiff unlocks, milestones, sound preference and run count are stored in localStorage.
7. Keep consent/privacy disclosures aligned to any future personal-data collection. Current game has no analytics or personal-data collection.
8. Test all SDK behavior in CrazyGames Developer Portal Preview, including offline, disabled ads, AdBlock, rejected promises, interruption and resume paths.
