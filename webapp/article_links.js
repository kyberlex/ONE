/**
 * OPEN NETWORKED EARTH (O.N.E.) — DIRECT LINKS TO CONSTITUTION ARTICLES
 * Hash format: #art-4.3 (article) or #art-4.3.1 (clause, resolves to article 4.3).
 * Pure helpers plus small DOM actions. app.js owns state and rendering.
 */

(function () {
  'use strict';

  const PREFIX = '#art-';
  const ARTICLE_RE = /^#art-(\d+)\.(\d+)(?:\.\d+)*$/;
  const FLASH_MS = 2200;

  // True for any #art-... hash, valid or not.
  function isArticleHash(hash) {
    return typeof hash === 'string' && hash.indexOf(PREFIX) === 0;
  }

  // '#art-4.3.1' -> '4.3'; anything malformed -> null.
  function parseHash(hash) {
    const m = ARTICLE_RE.exec(hash || '');
    return m ? `${parseInt(m[1], 10)}.${parseInt(m[2], 10)}` : null;
  }

  // 'Article 4.3' -> '4.3'
  function codeOf(article) {
    return String((article && article.id) || '').replace(/^Article\s*/i, '').trim();
  }

  function findChapter(constitution, code) {
    if (!Array.isArray(constitution) || !code) return null;
    return constitution.find(c => (c.articles || []).some(a => codeOf(a) === code)) || null;
  }

  // Shareable address without the query string, so the reader's own language applies.
  function buildUrl(code) {
    return `${window.location.origin}${window.location.pathname}${PREFIX}${code}`;
  }

  function copyWithTextarea(text) {
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    let ok = false;
    try {
      ok = document.execCommand('copy');
    } catch (e) {
      ok = false;
    }
    document.body.removeChild(ta);
    return ok;
  }

  // Copies the article URL and shows a short confirmation on the button.
  async function copyLink(code, button, copiedLabel) {
    const url = buildUrl(code);
    let ok = false;
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(url);
        ok = true;
      }
    } catch (e) {
      console.warn('Clipboard write failed, trying fallback:', e);
    }
    if (!ok) ok = copyWithTextarea(url);
    if (!ok) {
      console.warn('Could not copy article link:', url);
      return false;
    }
    if (button) {
      const previous = button.getAttribute('title') || '';
      button.classList.add('copied');
      button.setAttribute('title', copiedLabel);
      setTimeout(() => {
        button.classList.remove('copied');
        button.setAttribute('title', previous);
      }, 1500);
    }
    return true;
  }

  function scrollToElement(el, headerHeight) {
    const y = el.getBoundingClientRect().top + window.scrollY - headerHeight - 12;
    window.scrollTo({ top: Math.max(0, y), behavior: 'instant' });
  }

  // Opens, scrolls to and briefly highlights a rendered article card.
  function focusArticle(code, headerHeight) {
    const card = document.getElementById(`art-${code}`);
    if (!card) return false;
    card.classList.add('open');
    const pass = () => scrollToElement(card, headerHeight);
    requestAnimationFrame(pass);
    // Late font and image reflows can move the card; correct twice.
    setTimeout(pass, 300);
    setTimeout(pass, 900);
    card.classList.remove('art-flash');
    void card.offsetWidth;
    card.classList.add('art-flash');
    setTimeout(() => card.classList.remove('art-flash'), FLASH_MS);
    return true;
  }

  window.ONEArticleLinks = {
    isArticleHash,
    parseHash,
    codeOf,
    findChapter,
    buildUrl,
    copyLink,
    focusArticle,
    scrollToElement
  };
})();
