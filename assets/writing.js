/* Writing: the cover swings open and the article loads; inside, the nine pages turn one at a time. */
(function () {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const alts = () => document.querySelectorAll('img[data-alt-fr]').forEach(i => { i.dataset.altEn = i.dataset.altEn || i.alt; i.alt = document.documentElement.lang === 'fr' ? i.dataset.altFr : i.dataset.altEn; });
  addEventListener('wf-lang', alts); document.addEventListener('wf-lang', alts); alts();

  document.querySelectorAll('.jr').forEach(j => j.querySelectorAll('a').forEach(a => a.addEventListener('click', e => {
    if (still || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault();
    const book = j.querySelector('.jr-book').getBoundingClientRect(), seen = book.bottom > 80 && book.top < innerHeight - 80;
    j.classList.add('opening');
    setTimeout(() => { location.href = a.href; }, seen ? 560 : 0);
  })));
  addEventListener('pageshow', () => document.querySelectorAll('.opening').forEach(j => j.classList.remove('opening')));

  const bk = document.getElementById('journal');
  if (!bk) return;
  const box = bk.querySelector('.bk-pages'), pages = Array.from(bk.querySelectorAll('.pg')), nums = Array.from(bk.querySelectorAll('.nums a'));
  const prev = bk.querySelector('.prev'), next = bk.querySelector('.next');
  let at = 0;
  bk.classList.add('live');
  const clean = () => pages.forEach(p => p.classList.remove('under', 'turn-out', 'turn-in'));
  /* pictures of the next page are fetched while this one is read */
  const ready = i => pages[i] && pages[i].querySelectorAll('img[loading]').forEach(m => m.removeAttribute('loading'));
  function go(i, quiet) {
    if (i < 0 || i >= pages.length) return;
    const from = pages[at], to = pages[i], forward = i > at;
    clean();
    if (from !== to && !quiet && !still) {
      const mover = forward ? from : to;
      if (!forward) from.classList.add('under');
      mover.classList.add(forward ? 'turn-out' : 'turn-in');
      mover.addEventListener('animationend', clean, { once: true });
    }
    at = i;
    pages.forEach((p, k) => p.classList.toggle('on', k === i));
    nums.forEach((a, k) => k === i ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
    prev.disabled = i === 0; next.disabled = i === pages.length - 1;
    bk.classList.toggle('last', i === pages.length - 1);
    ready(i); ready(i + 1);
    if (!quiet) {
      try { history.replaceState(null, '', '#page-' + (i + 1)); } catch (e) {}
      if (box.getBoundingClientRect().top < 0) box.scrollIntoView({ block: 'start' });
    }
  }
  const fromHash = () => { const m = /^#page-(\d)$/.exec(location.hash); return m ? Math.min(pages.length, +m[1] || 1) - 1 : -1; };
  prev.addEventListener('click', () => go(at - 1));
  next.addEventListener('click', () => go(at + 1));
  nums.forEach((a, i) => a.addEventListener('click', e => { e.preventDefault(); go(i); }));
  addEventListener('hashchange', () => { const i = fromHash(); if (i >= 0) go(i); });
  addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown') { e.preventDefault(); go(at + 1); }
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); go(at - 1); }
  });
  /* a sideways swipe turns the page */
  let x = 0, y = 0;
  box.addEventListener('touchstart', e => { x = e.touches.length === 1 ? e.touches[0].clientX : NaN; y = e.touches[0].clientY; }, { passive: true });
  box.addEventListener('touchend', e => {
    const dx = e.changedTouches[0].clientX - x, dy = e.changedTouches[0].clientY - y;
    if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) go(at + (dx < 0 ? 1 : -1));
  }, { passive: true });
  go(Math.max(0, fromHash()), true);
})();
