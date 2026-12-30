/* Finished Work: start buttons that open a filled-in email, the drawn lines, and the typed card. Runs before app.js, which sets the language. */
(function () {
  const root = document.documentElement, $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
  /* put together only when a visitor presses a link */
  const to = () => atob(['bW9jLmtvb2x0dW9AMT', 'AxMmduaXBldG9mdw=='].join('')).split('').reverse().join('');
  const MAIL = {
    en: {
      hello: ['A message from your website', 'Hello William,\n\n'],
      job: ['One job for the job file', 'Hello William,\n\nTrade and town:\nThe job:\nWhere the photos are now:\nWhen I need the report:\n'],
      event: ['An event for the guest desk', 'Hello William,\n\nThe event and the date:\nThe place:\nAbout how many guests:\nEnglish, French or both:\n'],
      house: ['A house for the house file', 'Hello William,\n\nThe town and the year the house was built:\nLiving in it, selling it or renting it:\nGood days for a visit:\n']
    },
    fr: {
      hello: ['Un message depuis votre site', 'Bonjour William,\n\n'],
      job: ['Un chantier pour le dossier de chantier', 'Bonjour William,\n\nMétier et ville :\nLe chantier :\nOù sont les photos aujourd’hui :\nPour quand je veux le rapport :\n'],
      event: ['Une fête pour le bureau des invités', 'Bonjour William,\n\nLa fête et la date :\nLe lieu :\nNombre d’invités environ :\nFrançais, anglais ou les deux :\n'],
      house: ['Une maison pour le dossier de la maison', 'Bonjour William,\n\nLa ville et l’année de construction :\nJ’y habite, je la vends ou je la loue :\nJours possibles pour une visite :\n']
    }
  };
  let lang = 'en', on = !matchMedia('(prefers-reduced-motion: reduce)').matches, typed = false, seen = false;
  try { const k = localStorage.getItem('motion'); if (k) on = k === 'on'; } catch (e) {}
  const said = $('#said'), say = $('#say');

  let last = 'hello';
  $$('[data-mail]').forEach(a => a.addEventListener('click', e => {
    e.preventDefault();
    last = a.dataset.mail;
    said.hidden = false;
    if (!a.closest('#contact')) $('#contact').scrollIntoView();
    const m = MAIL[lang][last];
    location.href = 'mailto:' + to() + '?subject=' + encodeURIComponent(m[0]) + '&body=' + encodeURIComponent(m[1]);
  }));
  /* for visitors who read their mail in a browser and have no email app */
  const WEB = { gmail: 'https://mail.google.com/mail/?view=cm&fs=1&to=', outlook: 'https://outlook.live.com/mail/0/deeplink/compose?to=' };
  $$('[data-web]').forEach(b => b.addEventListener('click', () => {
    const m = MAIL[lang][last], g = b.dataset.web === 'gmail';
    window.open(WEB[b.dataset.web] + encodeURIComponent(to()) + (g ? '&su=' : '&subject=') + encodeURIComponent(m[0]) + '&body=' + encodeURIComponent(m[1]), '_blank', 'noopener');
  }));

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

  const set = () => { root.classList.toggle('fw-anim', on); root.classList.toggle('fw-still', !on); $('#motion').setAttribute('aria-pressed', on); if (!on) showAll(); };
  $('#motion').addEventListener('click', () => { on = !on; set(); try { localStorage.setItem('motion', on ? 'on' : 'off'); } catch (e) {} });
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
