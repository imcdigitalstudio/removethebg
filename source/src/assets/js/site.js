/* RemoveTheBG shared site script: config, nav, reveal, consent, pricing, modal. */
window.RTBG = window.RTBG || {};
RTBG.config = {
  // Edit prices here. Same price in India and abroad (about ₹100 = $1). No subscription.
  packs: {
    p50:   { credits: 50,   months: 1,  INR: 499,  USD: 4.99 },
    p500:  { credits: 500,  months: 6,  INR: 2999, USD: 29.99 },
    p1000: { credits: 1000, months: 12, INR: 4999, USD: 49.99 }
  },
  prices: { USD: { symbol: '$', locale: 'en-US' }, INR: { symbol: '₹', locale: 'en-IN' } },
  freeMaxPx: 1080,
  proMaxPx: 4000,
  freeBatch: 5,
  proBatch: 100
};
{
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };
  RTBG.store = store;

  // credits (front-end only for now; the real balance will come from the account server)
  RTBG.credits = () => {
    const exp = +store.get('rtbg.creditsExp', 0);
    if (exp && Date.now() > exp) { store.set('rtbg.credits', '0'); store.set('rtbg.creditsExp', '0'); }
    return Math.max(0, parseInt(store.get('rtbg.credits', '0'), 10) || 0);
  };
  RTBG.creditExpiry = () => +store.get('rtbg.creditsExp', 0);
  RTBG.isPro = () => RTBG.credits() > 0;
  const paintPlan = () => {
    const c = RTBG.credits();
    document.documentElement.classList.toggle('is-pro', c > 0);
    document.querySelectorAll('[data-credit-pill]').forEach(el => { el.textContent = c.toLocaleString() + (c === 1 ? ' credit' : ' credits'); });
  };
  RTBG.useCredit = () => {
    const c = RTBG.credits(); if (c < 1) return false;
    store.set('rtbg.credits', String(c - 1)); paintPlan(); return true;
  };
  RTBG.paintPlan = paintPlan;
  paintPlan();
  // test hosts (Netlify previews, local) can add test credits; the live site cannot
  RTBG.isTestHost = !/(^|\.)removethebg\.com$/.test(location.hostname);

  // currency: India sees INR, everyone else USD; the user can switch
  const guess = (() => { try { const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; return /Calcutta|Kolkata/.test(tz) ? 'INR' : 'USD'; } catch (e) { return 'USD'; } })();
  RTBG.currency = store.get('rtbg.cur', guess);
  RTBG.money = (n, cur = RTBG.currency) => {
    const p = RTBG.config.prices[cur];
    return new Intl.NumberFormat(p.locale, { style: 'currency', currency: cur, maximumFractionDigits: cur === 'INR' ? 0 : 2 }).format(n);
  };

  // mobile nav
  const head = document.querySelector('.site-head');
  const burger = document.querySelector('.burger');
  if (burger) burger.addEventListener('click', () => { const o = head.classList.toggle('open'); burger.setAttribute('aria-expanded', o); });

  // reveal on scroll
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .1 }) : null;
  document.querySelectorAll('.reveal').forEach((el, i) => { if (io) { el.style.transitionDelay = (i % 4) * 60 + 'ms'; io.observe(el); } else el.classList.add('in'); });

  // modal
  const modal = document.getElementById('modal');
  RTBG.modal = (title, text, actions) => {
    if (!modal) return;
    modal.querySelector('h3').textContent = title;
    modal.querySelector('p').textContent = text;
    const row = modal.querySelector('.modal-actions');
    row.innerHTML = '';
    (actions || [{ label: 'OK' }]).forEach(a => {
      const b = document.createElement(a.href ? 'a' : 'button');
      b.className = 'btn ' + (a.primary ? 'btn-primary' : 'btn-ghost');
      b.textContent = a.label;
      if (a.href) b.href = a.href;
      b.addEventListener('click', () => { if (a.onClick) a.onClick(); modal.classList.remove('open'); });
      row.appendChild(b);
    });
    modal.classList.add('open');
    row.firstChild && row.firstChild.focus();
  };
  if (modal) {
    modal.addEventListener('click', e => { if (e.target === modal) modal.classList.remove('open'); });
    addEventListener('keydown', e => { if (e.key === 'Escape') modal.classList.remove('open'); });
  }
  RTBG.upgrade = (why) => RTBG.modal('Unlock with credits', (why ? why + ' ' : '') + 'Credit packs start at ' + RTBG.money(RTBG.config.packs.p50[RTBG.currency]) + ' for 50 HD photos. No subscription.', [
    { label: 'See credit packs', href: document.body.dataset.pricing, primary: true },
    { label: 'Not now' }
  ]);

  // consent banner (ads + analytics only after a choice)
  const consent = document.getElementById('consent');
  if (consent && !store.get('rtbg.consent', '')) consent.classList.add('open');
  if (consent) consent.addEventListener('click', e => {
    const v = e.target.dataset.consent; if (!v) return;
    store.set('rtbg.consent', v); consent.classList.remove('open');
  });

  // pricing widgets (pricing page + home)
  const paintPrices = () => {
    const cur = RTBG.currency;
    Object.entries(RTBG.config.packs).forEach(([id, pk]) => {
      const per = pk[cur] / pk.credits;
      document.querySelectorAll('[data-pack-price="' + id + '"]').forEach(el => { el.textContent = RTBG.money(pk[cur]); });
      document.querySelectorAll('[data-pack-per="' + id + '"]').forEach(el => {
        el.textContent = (cur === 'INR' ? '₹' + per.toFixed(2).replace(/\.00$/, '') : Math.round(per * 100) + '¢') + ' per photo';
      });
    });
    document.querySelectorAll('[data-price-free]').forEach(el => { el.textContent = RTBG.money(0); });
    document.querySelectorAll('.cur').forEach(s => { s.value = cur; });
  };
  RTBG.paintPrices = paintPrices;
  document.querySelectorAll('.cur').forEach(s => s.addEventListener('change', () => { RTBG.currency = s.value; store.set('rtbg.cur', s.value); paintPrices(); }));
  paintPrices();

  // checkout buttons (Razorpay connects in the payments step)
  document.querySelectorAll('[data-checkout]').forEach(b => b.addEventListener('click', e => {
    e.preventDefault();
    const pk = RTBG.config.packs[b.dataset.checkout]; if (!pk) return;
    const what = pk.credits.toLocaleString() + ' credits for ' + RTBG.money(pk[RTBG.currency]) + ', valid ' + pk.months + (pk.months === 1 ? ' month' : ' months');
    if (!RTBG.isTestHost) {
      RTBG.modal('Credit packs open soon', what + '. Payments are being connected. Free downloads work now.', [{ label: 'OK', primary: true }]);
      return;
    }
    RTBG.modal('Test checkout', what + '. This is a test site, so no payment is taken. Add test credits to try HD downloads.', [
      { label: 'Add test credits', primary: true, onClick: () => {
        store.set('rtbg.credits', String(RTBG.credits() + pk.credits));
        store.set('rtbg.creditsExp', String(Date.now() + pk.months * 30 * 864e5));
        paintPlan();
      } },
      { label: 'Close' }
    ]);
  }));

  // forms in preview: handle locally
  document.querySelectorAll('form[data-preview]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    RTBG.modal(f.dataset.title || 'Thanks', f.dataset.preview, [{ label: 'OK', primary: true }]);
  }));

  document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });
}
// Real results: tap to toggle the original on touch screens
document.querySelectorAll('.result').forEach(f => f.addEventListener('click', () => f.classList.toggle('on')));
