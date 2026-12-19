/* Future CrazyGames integration seam. Basic Launch intentionally has no SDK, ads, or fake ad results. */
(() => {
  'use strict';
  const unavailable = () => Promise.resolve({ available: false, reason: 'No advertising SDK integrated.' });
  window.TidelightPlatform = Object.freeze({
    basicLaunch: true,
    gameplayStart() {}, gameplayStop() {},
    requestRewarded: unavailable, requestInterstitial: unavailable,
    saveProgress: async () => ({ available: false }), loadProgress: async () => null
  });
})();
