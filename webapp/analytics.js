/*
 * Privacy-safe counting for the O.N.E. portal with GoatCounter.
 * No cookies, no fingerprinting, no personal data. See webapp/ANALYTICS.md.
 * Must load before https://gc.zgo.at/count.js (it reads window.goatcounter at load).
 * Author: Kyberlex <kyberlex@proton.me> — AGPL-3.0-or-later
 */
(function () {
  'use strict';

  // Sections of the single-page portal that get their own path in the stats.
  var SECTIONS = ['synoptic', 'co-stewards', 'gateways', 'constitution', 'benchmark',
    'roadmap', 'challenge', 'simulator-section', 'books'];
  var ROMAN = { I: 1, II: 2, III: 3, IV: 4, V: 5, VI: 6, VII: 7, VIII: 8, IX: 9, X: 10, XI: 11,
    XII: 12, XIII: 13, XIV: 14, XV: 15 };

  // Path = page path plus a known section, never the query string. Query parameters
  // (?ref=, ?lang=, ?audit=...) therefore never create a separate page; count.js still
  // sends the query on its own, so GoatCounter can read campaign parameters from it.
  function cleanPath() {
    var id = (location.hash || '').replace(/^#/, '');
    return location.pathname + (SECTIONS.indexOf(id) > -1 ? '#' + id : '');
  }

  function get(name) {
    try { return new URLSearchParams(location.search).get(name); } catch (e) { return null; }
  }

  // ?ref=kery (or utm_source) is reported as the referrer, as GoatCounter's docs show.
  function cleanReferrer(defaultRef) {
    return get('ref') || get('utm_source') || defaultRef;
  }

  window.goatcounter = {
    path: function () { return cleanPath(); },
    referrer: function (r) { return cleanReferrer(r); }
  };

  function gc() {
    return window.goatcounter && typeof window.goatcounter.count === 'function' ? window.goatcounter : null;
  }

  function countEvent(name) {
    var g = gc();
    if (g) g.count({ path: name, title: name, event: true });
  }

  // Event name for a link to an ebook file, from its file name; null for any other link.
  function ebookEvent(href) {
    var file;
    try { file = decodeURIComponent((href || '').split('?')[0].split('/').pop()); } catch (e) { return null; }
    var m = file.match(/^O\.N\.E\._Constitution_([a-z]{2})\.(epub|pdf)$/i);
    if (m) return 'constitution/' + m[2].toLowerCase() + '/' + m[1].toLowerCase();
    m = file.match(/^ONE NETWORKED EARTH \(O\.N\.E\.\)(?:_([a-z]{2}))?\.(epub|pdf)$/i);
    if (m) return 'constitution/' + m[2].toLowerCase() + '/' + (m[1] || 'en').toLowerCase();
    m = file.match(/^O\.N\.E\._Vol(\d+)_.*_([a-z]{2})\.(epub|pdf)$/i);
    if (m) return 'book/vol' + m[1] + '/' + m[2].toLowerCase() + '/' + m[3].toLowerCase();
    return null;
  }

  // Name every ebook link and chapter tab, then let count.js bind them (it skips bound ones).
  function tagAndBind() {
    var links = document.querySelectorAll('a[href*="assets/ebooks/"]');
    Array.prototype.forEach.call(links, function (a) {
      var name = ebookEvent(a.getAttribute('href'));
      if (name) a.setAttribute('data-goatcounter-click', name);
      else a.removeAttribute('data-goatcounter-click');
    });
    var tabs = document.querySelectorAll('.chapter-tab-btn[data-chapter]');
    Array.prototype.forEach.call(tabs, function (b) {
      var c = b.getAttribute('data-chapter');
      b.setAttribute('data-goatcounter-click', c === 'ALL' ? 'constitution/all' : 'constitution/ch' + (ROMAN[c] || c));
    });
    var briefings = document.querySelectorAll('[data-vol-id] .btn-briefing, [data-vol-id] .volume-card-thumb-wrap');
    Array.prototype.forEach.call(briefings, function (el) {
      var vol = el.closest('[data-vol-id]').getAttribute('data-vol-id');
      el.setAttribute('data-goatcounter-click', 'book/' + vol + '/briefing');
    });
    var g = gc();
    if (g && typeof g.bind_events === 'function') g.bind_events();
  }

  // Opening a chapter in the accordion (not closing it) counts as reading that chapter.
  document.addEventListener('click', function (e) {
    var header = e.target.closest && e.target.closest('.chapter-header');
    if (!header) return;
    var block = header.closest('.chapter-block');
    if (!block) return;
    setTimeout(function () {
      if (!block.classList.contains('open')) return;
      var c = block.getAttribute('data-chapter');
      countEvent('constitution/ch' + (ROMAN[c] || c));
    }, 0);
  });

  // A visitor reaching the constitution section, by link or by scrolling: once per page load.
  var constitutionSeen = false;
  var constitutionCounted = false;
  function flushConstitution() {
    if (constitutionSeen && !constitutionCounted && gc()) {
      constitutionCounted = true;
      countEvent('constitution/open');
    }
  }
  function watchConstitution() {
    var sec = document.getElementById('constitution');
    if (!sec || !('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        constitutionSeen = true;
        io.disconnect();
        flushConstitution(); // if count.js is not loaded yet, start() flushes it later
      });
    }, { threshold: 0.25 });
    io.observe(sec);
  }

  // Moving to another section of the page counts as a page view of that section.
  window.addEventListener('hashchange', function () {
    var g = gc();
    if (g) g.count({ path: cleanPath() });
  });

  function start() {
    tagAndBind();
    watchConstitution();
    var pending = null;
    new MutationObserver(function () {
      if (pending) return;
      pending = setTimeout(function () { pending = null; tagAndBind(); }, 300);
    }).observe(document.body, { childList: true, subtree: true });
    // count.js loads async; bind once more when it is ready.
    var tries = 0;
    var wait = setInterval(function () {
      tries += 1;
      if (gc() || tries > 40) { clearInterval(wait); tagAndBind(); flushConstitution(); }
    }, 250);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
