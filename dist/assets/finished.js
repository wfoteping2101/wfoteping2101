/* Finished Work: the links to each point, the drawn lines, and the typed card. Runs before app.js, which sets the language. */
(function () {
  const root = document.documentElement, $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
  let lang = 'en', on = !matchMedia('(prefers-reduced-motion: reduce)').matches, typed = false, seen = false;
  try { const k = localStorage.getItem('motion'); if (k) on = k === 'on'; } catch (e) {}
  const say = $('#say'), motion = $('#motion');

  /* one point at a time: each link shows its own part and keeps its address in the bar */
  const tabs = $$('.f-tabs a'), panes = $$('.f-pane');
  function show(id, jump) {
    if (!panes.some(p => p.id === id)) return;
    tabs.forEach(a => { const y = a.hash === '#' + id; a.setAttribute('aria-selected', y); a.tabIndex = y ? 0 : -1; });
    panes.forEach(p => p.classList.toggle('on', p.id === id));
    if (jump) $('.f-tabs').scrollIntoView();
  }
  tabs.forEach((a, i) => {
    a.addEventListener('click', e => { e.preventDefault(); show(a.hash.slice(1)); try { history.replaceState(null, '', a.hash); } catch (x) {} });
    a.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { const n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); n.click(); } });
  });
  if (location.hash.length > 1) show(location.hash.slice(1), true);
  addEventListener('hashchange', () => show(location.hash.slice(1), true));

  /* typed card: letters are split after each language change, and shown at once when they were already typed */
  const chars = () => $$('#say .c');
  const showAll = () => chars().forEach(c => c.classList.add('on'));
  function split() {
    $$('#say p > span').forEach(s => {
      const text = s.textContent;
      s.parentNode.setAttribute('aria-label', text);
      s.innerHTML = text.split(/(\s+)/).map(w => /^\s*$/.test(w) ? ' ' : '<span class="w" aria-hidden="true">' + Array.from(w).map(c => '<span class="c' + (typed || !on ? ' on' : '') + '">' + c + '</span>').join('') + '</span>').join('');
    });
    if (seen && !typed) type();
  }
  function type() {
    seen = true;
    const cs = chars(); let i = 0;
    if (!cs.length) return;
    const tick = () => {
      if (!cs[0].isConnected) return;
      if (!on) { typed = true; showAll(); return; }
      for (let n = 0; n < 2 && i < cs.length; n++) cs[i++].classList.add('on');
      if (i < cs.length) setTimeout(tick, 34); else typed = true;
    };
    tick();
  }

  addEventListener('wf-lang', e => {
    lang = e.detail === 'fr' ? 'fr' : 'en';
    $$('[data-alt-fr]').forEach(i => { if (!i.dataset.altEn) i.dataset.altEn = i.alt; i.alt = lang === 'fr' ? i.dataset.altFr : i.dataset.altEn; });
    split();
  });

  const set = () => { root.classList.toggle('fw-anim', on); root.classList.toggle('fw-still', !on); if (motion) motion.setAttribute('aria-pressed', on); if (!on) showAll(); };
  if (motion) motion.addEventListener('click', () => { on = !on; set(); try { localStorage.setItem('motion', on ? 'on' : 'off'); } catch (e) {} });
  if (on && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      e.target.classList.add('in'); io.unobserve(e.target);
      if (e.target.contains(say)) type();
    }), { rootMargin: '0px 0px -8% 0px' });
    $$('.fw .cell').forEach(c => io.observe(c));
  } else { typed = true; $$('.fw .cell').forEach(c => c.classList.add('in')); }
  set();
})();
