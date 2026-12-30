/* Links that write to William. The address is put together only when a visitor presses one, so it is never printed on a page. */
(function () {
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
  const T = {
    en: ['Your email app should be open with a message to me.', 'Nothing opened? Write from', 'Close'],
    fr: ['Votre messagerie devrait être ouverte, avec un message pour moi.', 'Rien ne s’est ouvert ? Écrivez depuis', 'Fermer']
  };
  const lang = () => document.documentElement.lang === 'fr' ? 'fr' : 'en';
  const WEB = { Gmail: ['https://mail.google.com/mail/?view=cm&fs=1&to=', '&su='], Outlook: ['https://outlook.live.com/mail/0/deeplink/compose?to=', '&subject='] };
  let last = null, bar = null;
  function note() {
    const w = T[lang()];
    if (!bar) { bar = document.createElement('div'); bar.className = 'wrote'; bar.setAttribute('role', 'status'); document.body.appendChild(bar); }
    bar.innerHTML = '<p>' + w[0] + '<br>' + w[1] + '</p><div><button type="button">Gmail</button><button type="button">Outlook</button><button type="button" class="x">' + w[2] + '</button></div>';
    bar.hidden = false;
  }
  window.wfWrite = function (subject, body) {
    last = [subject, body];
    note();
    location.href = 'mailto:' + to() + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  };
  /* some visitors read their mail in a browser and have no email app, so the note offers both */
  document.addEventListener('click', e => {
    const b = e.target.closest('.wrote button');
    if (b) {
      const g = WEB[b.textContent];
      if (g) window.open(g[0] + encodeURIComponent(to()) + g[1] + encodeURIComponent(last[0]) + '&body=' + encodeURIComponent(last[1]), '_blank', 'noopener');
      else bar.hidden = true;
      return;
    }
    const a = e.target.closest('[data-mail]');
    if (!a) return;
    e.preventDefault();
    const k = a.dataset.mail, m = MAIL[lang()];
    window.wfWrite.apply(null, k.startsWith('re:') ? [decodeURIComponent(k.slice(3)), m.hello[1]] : m[k] || m.hello);
  });
  addEventListener('wf-lang', () => { if (bar && !bar.hidden) note(); });
})();
