/**
 * OPEN NETWORKED EARTH (O.N.E.) — FRONT PAGE BEHAVIOUR
 * "More" navigation menu, play overlay of the "Then what?" wars video,
 * and a GoatCounter event when the "100,000 Years of Work" video starts.
 * Article-link clicks in the 5-minute cards are counted by count.js itself
 * through their data-goatcounter-click attributes (article number only).
 * Subtitle language for both videos is synced by app.js (syncVideoSubtitles).
 */

(function () {
  'use strict';

  function countEvent(name) {
    const g = window.goatcounter;
    if (!g || typeof g.count !== 'function') return;
    try {
      g.count({ path: name, title: name, event: true });
    } catch (e) {
      // Counting must never break the page.
    }
  }

  function setupMoreMenu() {
    const item = document.querySelector('.nav-more');
    const btn = document.getElementById('navMoreBtn');
    if (!item || !btn) return;

    const setOpen = (open) => {
      item.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    };

    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      setOpen(!item.classList.contains('open'));
    });
    item.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setOpen(false)));
    document.addEventListener('click', (e) => {
      if (!item.contains(e.target)) setOpen(false);
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') setOpen(false);
    });
  }

  function setupWarsVideo() {
    const video = document.getElementById('warsVideoPlayer');
    const wrap = document.getElementById('warsVideoWrapper');
    const btn = document.getElementById('warsVideoPlayOverlayBtn');
    if (!video || !wrap || !btn) return;

    btn.addEventListener('click', () => {
      const p = video.play();
      if (p && typeof p.catch === 'function') p.catch(() => wrap.classList.remove('is-playing'));
    });
    video.addEventListener('play', () => wrap.classList.add('is-playing'));
    video.addEventListener('pause', () => wrap.classList.remove('is-playing'));
    video.addEventListener('ended', () => wrap.classList.remove('is-playing'));
  }

  function setupWorkVideoCount() {
    const video = document.getElementById('heroVideoPlayer');
    if (!video) return;
    video.addEventListener('play', () => countEvent('video/work/play'), { once: true });
  }

  function init() {
    setupMoreMenu();
    setupWarsVideo();
    setupWorkVideoCount();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
