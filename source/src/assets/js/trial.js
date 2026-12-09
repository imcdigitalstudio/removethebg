/* RemoveTheBG free trial, ₹499 offer and Meta Pixel. Loaded on every page after site.js (and app.js on editor pages).
   - First photo on a new device: the server gives 3 free photos (/api/free), then the photo is processed as usual.
   - When credits run out: the pop-up offers 50 photos for ₹499 with a one-tap Buy.
   - Meta Pixel: put your Pixel ID in META_PIXEL to track PageView, Lead (free trial) and Purchase. Empty = off. */
{
  const META_PIXEL = ''; // e.g. '123456789012345'
  const R = window.RTBG; if (!R || !R.api) throw new Error('trial.js needs site.js first');
  const store = R.store;

  // Meta Pixel
  R.pixel = (ev, data) => { try { if (window.fbq) window.fbq('track', ev, data || {}); } catch (e) {} };
  if (/^\d{6,20}$/.test(META_PIXEL) && !/^\/admin/.test(location.pathname)) {
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('init', META_PIXEL); window.fbq('track', 'PageView');
  }

  // small message at the bottom of the screen
  const toast = msg => {
    let t = document.getElementById('rtbgToast');
    if (!t) { t = document.createElement('div'); t.id = 'rtbgToast'; t.setAttribute('role', 'status'); t.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:9999;max-width:92vw;padding:12px 18px;border-radius:12px;background:#0f172a;color:#fff;font:600 15px/1.4 system-ui,sans-serif;box-shadow:0 12px 40px rgba(0,0,0,.35);transition:opacity .3s'; document.body.appendChild(t); }
    t.textContent = msg; t.style.opacity = '1'; clearTimeout(t._h); t._h = setTimeout(() => { t.style.opacity = '0'; }, 4500);
  };

  // free trial
  const deviceId = () => {
    let d = store.get('rtbg.dev', '');
    if (!/^[a-z0-9]{16,40}$/.test(d)) { d = Array.from(crypto.getRandomValues(new Uint8Array(12)), b => b.toString(36).padStart(2, '0')).join('').slice(0, 24); store.set('rtbg.dev', d); }
    return d;
  };
  R.freeUsed = () => store.get('rtbg.free', '') !== '';
  R.claimFree = async () => {
    const r = await R.api('free', { device: deviceId() });
    if (r && r.ok && r.code) { store.set('rtbg.free', 'got'); await R.addCode(r.code); R.pixel('Lead', { content_name: 'free_trial' }); return r; }
    if (r && (r.used || r.code === 'already_used')) store.set('rtbg.free', 'used');
    return r || { ok: false, error: 'Could not start the free trial.' };
  };
  const needsTrial = () => !R.isPro() && !R.freeUsed();
  let busy = null;
  const ensureTrial = async () => {
    if (!needsTrial()) return;
    busy = busy || (async () => {
      toast('Adding your free photos…');
      const r = await R.claimFree().catch(() => null);
      toast(r && r.ok ? `${r.left} free photos added. No payment needed.` : ((r && r.error) || 'Could not add free photos.'));
    })().finally(() => { busy = null; });
    return busy;
  };

  // every way a photo enters the editor: hero upload, paste (RTBG.addFiles), editor upload and drag-and-drop
  if (typeof R.addFiles === 'function') {
    const add = R.addFiles;
    R.addFiles = files => { const list = [...files]; if (!needsTrial()) return add(list); ensureTrial().then(() => add(list)); };
  }
  document.addEventListener('change', e => {
    if (e.target.id !== 'appFile' || !needsTrial() || !R.addFiles) return;
    e.stopImmediatePropagation(); const list = [...e.target.files]; e.target.value = ''; R.addFiles(list);
  }, true);
  document.addEventListener('drop', e => {
    const w = e.target.closest && e.target.closest('#stageWrap');
    if (!w || !needsTrial() || !R.addFiles || !(e.dataTransfer && e.dataTransfer.files.length)) return;
    e.preventDefault(); e.stopImmediatePropagation(); w.classList.remove('drag'); R.addFiles([...e.dataTransfer.files]);
  }, true);

  // out of credits: offer the ₹499 pack first
  R.upgrade = () => {
    const price = R.money(R.config.packs.p50[R.currency]);
    R.modal(R.freeUsed() ? 'Your free photos are used up' : 'Get 50 photos for ' + price,
      'Our most popular pack: 50 photos for ' + price + ', just ₹10 a photo. One-time payment, no subscription, no watermark.', [
      { label: 'Buy 50 photos for ' + price, primary: true, onClick: () => R.buy('p50') },
      { label: 'See all packs', href: document.body.dataset.pricing },
      { label: 'Not now' }
    ]);
  };

  // Purchase event, only after a new checkout (not when someone recovers an old code)
  const buy = R.buy, claim = R.claimPayment;
  let buying = null;
  R.buy = packId => { buying = packId; return buy(packId); };
  R.claimPayment = async id => {
    const r = await claim(id), pk = buying && R.config.packs[buying];
    if (pk) { R.pixel('Purchase', { value: pk.INR, currency: 'INR', content_name: buying }); buying = null; }
    return r;
  };
}
