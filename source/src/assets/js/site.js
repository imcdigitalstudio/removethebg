/* RemoveTheBG shared site script: config, nav, reveal, consent, pricing, modal. */
window.RTBG = window.RTBG || {};
RTBG.config = {
  // Shown prices. What is charged is set on the server (netlify/lib/credits.mjs): keep both in step. No subscription.
  // Dollar prices show only when the build switched them on (body data-usd="1", from the USD_PRICES setting).
  packs: {
    p5:    { credits: 5,    months: 1,  INR: 99,   USD: 2.99 },
    p50:   { credits: 50,   months: 1,  INR: 499,  USD: 14.99 },
    p500:  { credits: 500,  months: 6,  INR: 2999, USD: 79 },
    p1000: { credits: 1000, months: 12, INR: 4999, USD: 129 }
  },
  prices: { INR: { symbol: '₹', locale: 'en-IN' }, USD: { symbol: '$', locale: 'en-US' } },
  proMaxPx: 4000,
  proBatch: 100
};
{
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };
  RTBG.store = store;

  // credits: real balances live on the server (/api/*); this browser remembers its credit codes
  // and a cached total so pages can show it straight away.
  const api = (path, body) => fetch('/api/' + path, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body || {}) })
    .then(r => r.json().catch(() => ({ error: 'Server error ' + r.status })));
  RTBG.api = api;
  const getCodes = () => { try { return JSON.parse(store.get('rtbg.codes', '[]')) || []; } catch (e) { return []; } };
  const setCodes = list => store.set('rtbg.codes', JSON.stringify([...new Set(list)].slice(0, 20)));
  RTBG.codes = getCodes;
  RTBG.codeInfo = () => { try { return JSON.parse(store.get('rtbg.codeInfo', '[]')) || []; } catch (e) { return []; } };
  RTBG.credits = () => Math.max(0, parseInt(store.get('rtbg.credits', '0'), 10) || 0);
  RTBG.creditExpiry = () => { const live = RTBG.codeInfo().filter(c => c.left > 0); return live.length ? Math.min(...live.map(c => c.expires)) : 0; };
  RTBG.isPro = () => RTBG.credits() > 0;
  const paintPlan = () => {
    const c = RTBG.credits();
    document.documentElement.classList.toggle('is-pro', c > 0);
    document.querySelectorAll('[data-credit-pill]').forEach(el => { el.textContent = c.toLocaleString() + (c === 1 ? ' credit' : ' credits'); });
    document.dispatchEvent(new Event('rtbg:credits'));
  };
  RTBG.paintPlan = paintPlan;
  RTBG.refreshCredits = async () => {
    const codes = getCodes(); if (!codes.length) { store.set('rtbg.credits', '0'); store.set('rtbg.codeInfo', '[]'); paintPlan(); return []; }
    const r = await api('balance', { codes });
    if (r && Array.isArray(r.codes)) {
      const info = r.codes.sort((a, b) => a.expires - b.expires);
      store.set('rtbg.codeInfo', JSON.stringify(info)); store.set('rtbg.credits', String(r.left || 0));
      setCodes(codes.filter(c => info.some(i => i.code === c)));
      paintPlan(); return info;
    }
    return RTBG.codeInfo();
  };
  RTBG.addCode = async code => { setCodes([code, ...getCodes()]); const info = await RTBG.refreshCredits(); return info.find(i => i.code === code); };
  // Uses `count` credits on the server, from the code that expires first. Returns { ok, used, error }.
  RTBG.useCredit = async (count = 1) => {
    let need = count, used = 0, error = '';
    for (const c of RTBG.codeInfo().filter(c => c.left > 0)) {
      if (!need) break;
      const take = Math.min(need, c.left);
      const r = await api('spend', { code: c.code, count: take });
      const got = r.ok ? take : (r.used || 0);
      used += got; need -= got; if (!r.ok) error = r.error || 'Could not use credits.';
    }
    await RTBG.refreshCredits();
    return { ok: used === count, used, error: used === count ? '' : (error || 'Not enough credits.') };
  };
  paintPlan();
  if (getCodes().length) RTBG.refreshCredits().catch(() => {});

  // visit and download counts for the owner's admin page: no cookies, nothing personal
  RTBG.track = e => { try { const b = JSON.stringify({ e }); if (!(navigator.sendBeacon && navigator.sendBeacon('/api/track', new Blob([b], { type: 'application/json' })))) fetch('/api/track', { method: 'POST', body: b, keepalive: true }).catch(() => {}); } catch (x) {} };
  if (!/^\/admin/.test(location.pathname)) RTBG.track('view');

  // Google AdSense, for visitors without credits only (people with credits see no ads)
  RTBG.config.ads = { client: 'ca-pub-5868009323790590', banner: '9720504851', after: '7173549757' };
  RTBG.fillAd = el => {
    if (!el || el.dataset.filled || RTBG.isPro()) return;
    const slot = RTBG.config.ads[el.dataset.ad]; if (!slot) return;
    el.dataset.filled = '1';
    el.innerHTML = '<ins class="adsbygoogle" style="display:block" data-ad-client="' + RTBG.config.ads.client + '" data-ad-slot="' + slot + '" data-ad-format="auto" data-full-width-responsive="true"></ins>';
    try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
  };
  document.querySelectorAll('[data-ad="banner"]').forEach(el => RTBG.fillAd(el));

  // install as an app (Add to home screen)
  let installEvt = null;
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent) && !navigator.standalone;
  if (ios) document.documentElement.classList.add('can-install');
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); installEvt = e; document.documentElement.classList.add('can-install'); });
  addEventListener('appinstalled', () => document.documentElement.classList.remove('can-install'));
  document.addEventListener('click', e => {
    const b = e.target.closest('.install-btn'); if (!b) return; e.preventDefault();
    if (installEvt) { installEvt.prompt(); installEvt.userChoice.finally(() => { installEvt = null; document.documentElement.classList.remove('can-install'); }); }
    else RTBG.modal('Add to home screen', 'iPhone: tap the Share button in Safari, then "Add to Home Screen". Android: open the browser menu (⋮) and tap "Install app" or "Add to Home screen".', [{ label: 'OK', primary: true }]);
  });
  if ('serviceWorker' in navigator && location.protocol === 'https:') addEventListener('load', () => navigator.serviceWorker.register('/sw.js').catch(() => {}));

  // Currency: rupees, unless dollar prices are switched on and the visitor is outside India or picked dollars.
  RTBG.usdOn = !!(document.body && document.body.dataset.usd === '1');
  RTBG.currency = 'INR';
  const savedCur = store.get('rtbg.cur', '');
  if (RTBG.usdOn && (savedCur === 'INR' || savedCur === 'USD')) RTBG.currency = savedCur;
  RTBG.money = (n, cur = RTBG.currency) => {
    const p = RTBG.config.prices[cur], whole = Number.isInteger(n);
    return new Intl.NumberFormat(p.locale, { style: 'currency', currency: cur, minimumFractionDigits: whole ? 0 : 2, maximumFractionDigits: cur === 'INR' || whole ? 0 : 2 }).format(n);
  };
  // price of one photo in a pack, e.g. "₹9.98" or "30¢"
  RTBG.perPhoto = (id, cur = RTBG.currency) => {
    const pk = RTBG.config.packs[id], per = pk[cur] / pk.credits;
    return cur === 'INR' ? '₹' + per.toFixed(2).replace(/\.00$/, '') : per < 1 ? Math.round(per * 100) + '¢' : RTBG.money(Math.round(per * 100) / 100, cur);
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
      b.addEventListener('click', () => { if (a.onClick) a.onClick(b); if (!a.keep) modal.classList.remove('open'); });
      row.appendChild(b);
    });
    modal.classList.add('open');
    row.firstChild && row.firstChild.focus();
  };
  if (modal) {
    modal.addEventListener('click', e => { if (e.target === modal) modal.classList.remove('open'); });
    addEventListener('keydown', e => { if (e.key === 'Escape') modal.classList.remove('open'); });
  }
  RTBG.upgrade = (why) => RTBG.modal('Unlock with credits', (why ? why + ' ' : '') + 'Credit packs start at ' + RTBG.money(RTBG.config.packs.p5[RTBG.currency]) + ' for 5 photos. No subscription.', [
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
  // Rupee amounts in the page text are marked by the build as <span class="inr" data-inr="499">₹499</span>.
  // In dollars each known amount (a pack price or a price per photo) is swapped for its dollar amount.
  const usdFor = {};
  Object.entries(RTBG.config.packs).forEach(([id, pk]) => {
    usdFor[pk.INR.toFixed(2)] = RTBG.money(pk.USD, 'USD');
    usdFor[(pk.INR / pk.credits).toFixed(2)] = RTBG.perPhoto(id, 'USD');
  });
  usdFor['10.00'] = RTBG.perPhoto('p50', 'USD'); // "just ₹10 a photo" (50-photo pack)
  const paintPrices = () => {
    const cur = RTBG.currency, usd = cur === 'USD';
    Object.entries(RTBG.config.packs).forEach(([id, pk]) => {
      document.querySelectorAll('[data-pack-price="' + id + '"]').forEach(el => { el.textContent = RTBG.money(pk[cur]); });
      document.querySelectorAll('[data-pack-per="' + id + '"]').forEach(el => { el.textContent = RTBG.perPhoto(id) + ' per photo'; });
    });
    document.querySelectorAll('.inr[data-inr]').forEach(el => {
      if (!el.dataset.inrText) el.dataset.inrText = el.textContent;
      const d = usdFor[(+el.dataset.inr.replace(/,/g, '')).toFixed(2)];
      el.textContent = usd && d ? d : el.dataset.inrText;
    });
    document.documentElement.classList.toggle('usd', usd);
    document.querySelectorAll('[data-cur]').forEach(b => { const on = b.dataset.cur === cur; b.setAttribute('aria-pressed', on); b.classList.toggle('btn-primary', on); b.classList.toggle('btn-ghost', !on); });
    document.querySelectorAll('.cur').forEach(s => { s.value = cur; });
  };
  RTBG.paintPrices = paintPrices;
  RTBG.setCurrency = (cur, remember) => {
    if (!RTBG.usdOn || !RTBG.config.prices[cur]) cur = 'INR';
    RTBG.currency = cur; if (remember) store.set('rtbg.cur', cur); paintPrices();
  };
  document.addEventListener('click', e => { const b = e.target.closest('[data-cur]'); if (b) { e.preventDefault(); RTBG.setCurrency(b.dataset.cur, true); } });
  document.querySelectorAll('.cur').forEach(s => s.addEventListener('change', () => RTBG.setCurrency(s.value, true)));
  paintPrices();
  // First visit with dollar prices on: dollars outside India, rupees in India (or if the country is unknown).
  if (RTBG.usdOn && savedCur !== 'INR' && savedCur !== 'USD') {
    let country = ''; try { country = sessionStorage.getItem('rtbg.country') || ''; } catch (e) {}
    const pick = c => { if (c && c !== 'IN' && RTBG.currency === 'INR' && !store.get('rtbg.cur', '')) RTBG.setCurrency('USD'); };
    if (country) pick(country);
    else fetch('/api/geo').then(r => r.json()).then(r => { if (!r.usd) return; try { sessionStorage.setItem('rtbg.country', r.country || '-'); } catch (e) {} pick(r.country); }).catch(() => {});
  }

  // checkout: Razorpay window; the server sets the price, checks the payment and issues the credit code
  const loadRzp = () => window.Razorpay ? Promise.resolve() : new Promise((res, rej) => { const sc = document.createElement('script'); sc.src = 'https://checkout.razorpay.com/v1/checkout.js'; sc.onload = res; sc.onerror = () => rej(new Error('Could not open Razorpay. Check your internet and try again.')); document.head.appendChild(sc); });
  RTBG.showCode = (code, left, expires) => {
    const until = expires ? new Date(expires).toLocaleDateString() : '';
    const msg = 'My RemoveTheBG credit code: ' + code + ' (' + left + ' credits' + (until ? ', valid until ' + until : '') + '). Use it at https://removethebg.com/account/';
    RTBG.modal('Payment successful ✅', 'Your credit code is ' + code + '. You have ' + left + ' credits' + (until ? ', valid until ' + until : '') + '. They are ready to use on this device. Save the code to use your credits on another phone or computer.', [
      { label: 'Copy code', primary: true, keep: true, onClick: btn => { try { navigator.clipboard.writeText(code); btn.textContent = 'Copied ✓'; } catch (e) {} } },
      { label: 'Save code (.txt)', keep: true, onClick: btn => { try { btn.textContent = 'Saved ✓'; const b = new Blob([msg + '\n'], { type: 'text/plain' }), a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'removethebg-credit-code-' + code + '.txt'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); } catch (e) {} } },
      { label: 'Send to my WhatsApp', href: 'https://wa.me/?text=' + encodeURIComponent(msg) },
      { label: 'Done' }
    ]);
  };
  RTBG.claimPayment = async paymentId => {
    const r = await api('claim', { paymentId });
    if (!r.ok) throw new Error(r.error || 'Could not confirm the payment.');
    await RTBG.addCode(r.code);
    return r;
  };
  RTBG.buy = async packId => {
    const pk = RTBG.config.packs[packId]; if (!pk) return;
    const currency = RTBG.currency;
    try {
      await loadRzp();
      const o = await api('create-order', { pack: packId, currency });
      if (!o.orderId) throw new Error(o.error || 'Could not start checkout.');
      const rz = new Razorpay({
        key: o.keyId, order_id: o.orderId, amount: o.amount, currency: o.currency,
        name: 'Remove The BG', description: o.label + ' · valid ' + o.months + (o.months === 1 ? ' month' : ' months'),
        image: location.origin + '/assets/img/icon-512.png', theme: { color: '#2563eb' },
        handler: async resp => {
          RTBG.modal('Confirming payment…', 'Please wait a moment. Payment ID: ' + resp.razorpay_payment_id, [{ label: 'OK' }]);
          try { const r = await RTBG.claimPayment(resp.razorpay_payment_id); RTBG.showCode(r.code, r.left, r.expires); }
          catch (e) { RTBG.modal('Payment received, code pending', e.message + ' Your payment ID is ' + resp.razorpay_payment_id + '. Enter it on the My credits page, or send it to us on WhatsApp ' + '+91 90042 50422 and we will add your credits.', [{ label: 'Open My credits', href: document.body.dataset.root + 'account/', primary: true }, { label: 'Close' }]); }
        }
      });
      rz.on('payment.failed', resp => RTBG.modal('Payment failed', (resp.error && resp.error.description) || 'The payment did not go through. No money was taken. Please try again.', [{ label: 'OK', primary: true }]));
      rz.open();
    } catch (e) {
      RTBG.modal('Checkout problem', e.message + ' If money was taken, contact us with your payment ID.', [{ label: 'OK', primary: true }]);
    }
  };
  document.querySelectorAll('[data-checkout]').forEach(b => b.addEventListener('click', e => { e.preventDefault(); RTBG.buy(b.dataset.checkout); }));
  // account page: credit codes on this device, add a code, recover a code from a payment ID
  const acct = document.getElementById('crLeft');
  if (acct) {
    const card = acct.closest('.card');
    const box = document.createElement('div');
    box.innerHTML = '<div id="codeList" style="margin-top:18px;display:grid;gap:8px"></div>'
      + '<form id="addCode" style="display:grid;gap:8px;margin-top:20px"><label class="lbl" for="codeIn">Have a credit code?</label><input type="text" id="codeIn" placeholder="RTBG-XXXX-XXXX" autocomplete="off" style="text-transform:uppercase"><button class="btn btn-ghost">Add code</button></form>'
      + '<form id="payIn" style="display:grid;gap:8px;margin-top:16px"><label class="lbl" for="payId">Lost your code? Enter your Razorpay payment ID</label><input type="text" id="payId" placeholder="pay_XXXXXXXXXXXXXX" autocomplete="off"><button class="btn btn-ghost">Find my credits</button></form>';
    card.appendChild(box);
    const paint = () => {
      const info = RTBG.codeInfo();
      document.getElementById('crLeft').textContent = RTBG.credits();
      const e = RTBG.creditExpiry(); document.getElementById('crExp').textContent = e ? new Date(e).toLocaleDateString() : '–';
      document.getElementById('crSize').textContent = 'Up to 4000 px';
      document.getElementById('codeList').innerHTML = info.map(c => '<div class="tag" style="display:flex;justify-content:space-between;gap:10px"><b style="color:inherit">' + c.code + '</b><span>' + (c.expired ? 'expired' : c.left + ' left · until ' + new Date(c.expires).toLocaleDateString()) + '</span></div>').join('');
    };
    document.addEventListener('rtbg:credits', paint); paint();
    RTBG.refreshCredits().catch(() => {});
    document.getElementById('addCode').addEventListener('submit', async ev => {
      ev.preventDefault(); const v = document.getElementById('codeIn').value.trim().toUpperCase();
      const got = await RTBG.addCode(v);
      RTBG.modal(got ? 'Code added' : 'Code not found', got ? v + ' has ' + got.left + (got.left === 1 ? ' credit.' : ' credits.') : 'Check the code and try again.', [{ label: 'OK', primary: true }]);
    });
    document.getElementById('payIn').addEventListener('submit', async ev => {
      ev.preventDefault();
      try { const r = await RTBG.claimPayment(document.getElementById('payId').value.trim()); RTBG.showCode(r.code, r.left, r.expires); }
      catch (e) { RTBG.modal('Not found', e.message, [{ label: 'OK', primary: true }]); }
    });
  }

  // forms in preview: handle locally
  document.querySelectorAll('form[data-preview]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    RTBG.modal(f.dataset.title || 'Thanks', f.dataset.preview, [{ label: 'OK', primary: true }]);
  }));

  document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });
}
// Real results: tap to toggle the original on touch screens
document.querySelectorAll('.result').forEach(f => f.addEventListener('click', () => f.classList.toggle('on')));
