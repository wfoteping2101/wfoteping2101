/* Finished Work: one point at a time, each with its own address; picture descriptions follow the language. */
(function () {
  const $$ = s => Array.from(document.querySelectorAll(s));
  const tabs = $$('.f-tabs a'), panes = $$('.f-pane');
  function show(id, jump) {
    if (!panes.some(p => p.id === id)) return;
    tabs.forEach(a => { const y = a.hash === '#' + id; a.setAttribute('aria-selected', y); a.tabIndex = y ? 0 : -1; });
    panes.forEach(p => p.classList.toggle('on', p.id === id));
    if (jump) document.querySelector('.f-tabs').scrollIntoView();
  }
  tabs.forEach((a, i) => {
    a.addEventListener('click', e => { e.preventDefault(); show(a.hash.slice(1)); try { history.replaceState(null, '', a.hash); } catch (x) {} });
    a.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { const n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); n.click(); } });
  });
  if (location.hash.length > 1) show(location.hash.slice(1), true);
  addEventListener('hashchange', () => show(location.hash.slice(1), true));
  addEventListener('wf-lang', e => $$('.fw [data-alt-fr]').forEach(i => { i.dataset.altEn = i.dataset.altEn || i.alt; i.alt = e.detail === 'fr' ? i.dataset.altFr : i.dataset.altEn; }));
})();
