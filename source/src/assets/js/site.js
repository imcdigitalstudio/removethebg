/* RemoveTheBG shared site script: config, nav, reveal, consent, pricing, modal. */
window.RTBG = window.RTBG || {};
RTBG.config = {
  // Edit prices here. Free + one Pro plan.
  prices: {
    USD: { symbol: '$', locale: 'en-US', month: 6.99, year: 62.99 },
    INR: { symbol: '₹', locale: 'en-IN', month: 199, year: 1399 }
  },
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

  // plan (front-end preview: real plan comes from the account API once connected)
  RTBG.isPro = () => store.get('rtbg.plan', 'free') === 'pro';
  const paintPlan = () => document.documentElement.classList.toggle('is-pro', RTBG.isPro());
  paintPlan();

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
  RTBG.upgrade = (why) => RTBG.modal('This is a Pro feature', (why ? why + ' ' : '') + 'Pro is ' + RTBG.money(RTBG.config.prices[RTBG.currency].month) + ' a month or ' + RTBG.money(RTBG.config.prices[RTBG.currency].year) + ' a year.', [
    { label: 'See Pro', href: document.body.dataset.pricing, primary: true },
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
    const p = RTBG.config.prices[RTBG.currency];
    const period = store.get('rtbg.period', 'year');
    document.querySelectorAll('[data-price="pro"]').forEach(el => {
      el.innerHTML = RTBG.money(period === 'year' ? p.year : p.month) + ' <small>/' + (period === 'year' ? 'year' : 'month') + '</small>';
    });
    document.querySelectorAll('[data-per="pro"]').forEach(el => {
      el.textContent = period === 'year' ? 'About ' + RTBG.money(p.year / 12) + ' a month, billed yearly' : 'or ' + RTBG.money(p.year) + ' a year, save ' + Math.round((1 - p.year / (p.month * 12)) * 100) + '%';
    });
    document.querySelectorAll('[data-price-free]').forEach(el => { el.innerHTML = RTBG.money(0) + ' <small>forever</small>'; });
    document.querySelectorAll('.period button').forEach(b => b.classList.toggle('on', b.dataset.period === period));
    document.querySelectorAll('.cur').forEach(s => { s.value = RTBG.currency; });
    document.querySelectorAll('[data-save]').forEach(el => { el.textContent = 'save ' + Math.round((1 - p.year / (p.month * 12)) * 100) + '%'; });
  };
  RTBG.paintPrices = paintPrices;
  document.querySelectorAll('.period button').forEach(b => b.addEventListener('click', () => { store.set('rtbg.period', b.dataset.period); paintPrices(); }));
  document.querySelectorAll('.cur').forEach(s => s.addEventListener('change', () => { RTBG.currency = s.value; store.set('rtbg.cur', s.value); paintPrices(); }));
  paintPrices();

  // checkout buttons (payments connect in the backend step)
  document.querySelectorAll('[data-checkout]').forEach(b => b.addEventListener('click', e => {
    e.preventDefault();
    const period = store.get('rtbg.period', 'year');
    RTBG.modal('Checkout is being connected', 'In the live site this opens secure checkout for Pro (' + (period === 'year' ? 'yearly' : 'monthly') + ', ' + RTBG.currency + '). For this preview you can switch Pro on to test the Pro features.', [
      { label: 'Preview as Pro', primary: true, onClick: () => { store.set('rtbg.plan', 'pro'); paintPlan(); } },
      { label: 'Close' }
    ]);
  }));
  document.querySelectorAll('[data-plan-free]').forEach(b => b.addEventListener('click', () => { store.set('rtbg.plan', 'free'); paintPlan(); }));

  // forms in preview: handle locally
  document.querySelectorAll('form[data-preview]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    RTBG.modal(f.dataset.title || 'Thanks', f.dataset.preview, [{ label: 'OK', primary: true }]);
  }));

  document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });
}
// Real results: tap to toggle the original on touch screens
document.querySelectorAll('.result').forEach(f => f.addEventListener('click', () => f.classList.toggle('on')));
