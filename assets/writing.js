/* Writing: the cover swings open, then the article loads. */
(function () {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.jr').forEach(j => j.querySelectorAll('a').forEach(a => a.addEventListener('click', e => {
    if (still || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault();
    const book = j.querySelector('.jr-book').getBoundingClientRect(), seen = book.bottom > 80 && book.top < innerHeight - 80;
    j.classList.add('opening');
    setTimeout(() => { location.href = a.href; }, seen ? 620 : 0);
  })));
  /* closed again when the visitor comes back */
  addEventListener('pageshow', () => document.querySelectorAll('.opening').forEach(j => j.classList.remove('opening')));
})();
