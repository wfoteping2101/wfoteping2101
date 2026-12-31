/* Finished Work: one point at a time, each with its own address; picture descriptions follow the language. */
(function () {
  const $$ = s => Array.from(document.querySelectorAll(s));
  const tabs = $$('.f-tabs a'), panes = $$('.f-pane');
  // the walkthrough videos: poster when the tab opens, file only on play, one version per language
  const films = $$('.film').map(box => {
    const v = box.querySelector('video'), ply = box.querySelector('.ply'), marks = Array.from(box.querySelectorAll('ol button')), pane = box.closest('.f-pane');
    const lang = () => document.documentElement.lang === 'fr' ? 'fr' : 'en';
    let on = false;
    function dress() {
      const L = lang(), src = v.dataset[L === 'fr' ? 'srcFr' : 'srcEn'];
      v.poster = v.dataset[L === 'fr' ? 'picFr' : 'picEn'];
      if (v.getAttribute('src') !== src) { const t = v.currentTime, p = !v.paused; v.src = src; if (t > .1) { go(t, p); } }
    }
    function go(t, play) {
      const set = () => { v.currentTime = t; if (play) v.play().catch(() => {}); };
      if (v.readyState > 0) set(); else { v.addEventListener('loadedmetadata', set, { once: true }); v.preload = 'auto'; v.load(); }
    }
    ply.hidden = false; v.controls = false;                // the bar appears once the video has started
    ply.addEventListener('click', () => { v.play().catch(() => {}); v.focus(); });
    v.addEventListener('play', () => { ply.hidden = true; v.controls = true; });
    v.addEventListener('seeking', () => { ply.hidden = true; });
    v.addEventListener('ended', () => { ply.hidden = false; });
    v.addEventListener('timeupdate', () => { const t = v.currentTime + .7; let k = 0; marks.forEach((b, i) => { if (+b.dataset.t <= t) k = i; }); marks.forEach((b, i) => i === k && v.currentTime > 0 ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current')); });
    marks.forEach(b => b.addEventListener('click', () => { ply.hidden = true; go(+b.dataset.t, true); if (innerWidth < 821) box.querySelector('.scr').scrollIntoView({ block: 'center' }); }));
    addEventListener('wf-lang', () => { if (on) dress(); });
    return id => { on = id === pane.id; if (on) dress(); else v.pause(); };
  });
  function show(id, jump) {
    if (!panes.some(p => p.id === id)) return;
    tabs.forEach(a => { const y = a.hash === '#' + id; a.setAttribute('aria-selected', y); a.tabIndex = y ? 0 : -1; });
    panes.forEach(p => p.classList.toggle('on', p.id === id));
    films.forEach(f => f(id));
    if (jump) document.querySelector('.f-tabs').scrollIntoView();
  }
  tabs.forEach((a, i) => {
    a.addEventListener('click', e => { e.preventDefault(); show(a.hash.slice(1)); try { history.replaceState(null, '', a.hash); } catch (x) {} });
    a.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { const n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); n.click(); } });
  });
  if (location.hash.length > 1) show(location.hash.slice(1), true);
  addEventListener('hashchange', () => show(location.hash.slice(1), true));
  const reports = () => { const L = document.documentElement.lang === 'fr' ? 'Fr' : 'En'; $$('.fw a[data-href-fr]').forEach(a => { a.href = a.dataset['href' + L]; }); $$('.fw img[data-src-fr]').forEach(i => { i.src = i.dataset['src' + L]; }); };
  reports(); addEventListener('wf-lang', reports);
  addEventListener('wf-lang', e => $$('.fw [data-alt-fr]').forEach(i => { i.dataset.altEn = i.dataset.altEn || i.alt; i.alt = e.detail === 'fr' ? i.dataset.altFr : i.dataset.altEn; }));
})();
