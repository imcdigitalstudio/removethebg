/* RemoveTheBG free trial, ₹499 offer and Meta Pixel. Loaded on every page after site.js (and app.js on editor pages).
   - First photo on a new device: a short form asks for email and mobile number, the server gives 3 free photos
     (/api/free, once per device, email and phone), then the photo is processed as usual.
   - Device lock: the server knows the device by a random id (kept here and in a cookie) and by a fingerprint
     of the device, so a private window or a new email on the same phone gets no more free photos. Before the
     form opens, the server is asked whether this device can still have a free trial; if not, the paywall opens.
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
  // Fingerprint of the device: things that stay the same in a private window or after clearing the browser
  // (screen, graphics chip, fonts, time zone, language). Only a SHA-256 hash of it is sent.
  let fpWait = null;
  const fingerprint = () => fpWait = fpWait || (async () => {
    const parts = [];
    try {
      const n = navigator, s = screen, ua = n.userAgent || '';
      const os = /iPhone|iPad|iPod/.test(ua) ? 'ios' : /Android/.test(ua) ? 'android' : /Windows/.test(ua) ? 'win' : /Macintosh|Mac OS X/.test(ua) ? 'mac' : /CrOS/.test(ua) ? 'cros' : /Linux/.test(ua) ? 'linux' : 'other';
      parts.push(os, (/Android [\d.]+; ([^;)]+)/.exec(ua) || [])[1] || '', n.platform || '', Math.max(s.width, s.height) + 'x' + Math.min(s.width, s.height), s.colorDepth,
        Math.round((window.devicePixelRatio || 1) * 100), n.hardwareConcurrency || 0, n.deviceMemory || 0, n.maxTouchPoints || 0,
        (Intl.DateTimeFormat().resolvedOptions().timeZone || ''), (n.languages || [n.language]).join(','));
      const gl = document.createElement('canvas').getContext('webgl');
      if (gl) { const e = gl.getExtension('WEBGL_debug_renderer_info'); parts.push(e ? gl.getParameter(e.UNMASKED_VENDOR_WEBGL) + '|' + gl.getParameter(e.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER), gl.getParameter(gl.MAX_TEXTURE_SIZE)); }
      const c = document.createElement('canvas').getContext('2d'), base = ['monospace', 'sans-serif', 'serif'];
      const width = f => { c.font = '72px ' + f; return c.measureText('mmmmmmmmmmlli10WQ@').width; }, bw = base.map(width);
      parts.push(['Arial', 'Calibri', 'Cambria', 'Segoe UI', 'Roboto', 'Noto Sans', 'Helvetica Neue', 'Menlo', 'Consolas', 'Ubuntu', 'Georgia', 'Verdana', 'Tahoma', 'Trebuchet MS', 'Courier New', 'Futura', 'Gill Sans', 'Comic Sans MS', 'Impact', 'Lucida Grande', 'Mangal', 'Nirmala UI', 'Avenir', 'Cantarell']
        .filter(f => base.some((b, i) => width("'" + f + "'," + b) !== bw[i])).join(','));
    } catch (e) {}
    try { const h = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(parts.join('~'))); return Array.from(new Uint8Array(h), b => b.toString(16).padStart(2, '0')).join(''); } catch (e) { return ''; }
  })();
  R.freeUsed = () => store.get('rtbg.free', '') !== '';
  // asks the server whether this device can still get the free photos (true when it can, or when the check fails)
  const freeAvailable = async () => {
    const r = await R.api('free', { device: deviceId(), fp: await fingerprint(), check: true }).catch(() => null);
    if (r && r.ok && r.available === false) { store.set('rtbg.free', 'used'); return false; }
    return true;
  };
  R.claimFree = async (email, phone) => {
    const r = await R.api('free', { device: deviceId(), fp: await fingerprint(), email, phone });
    if (r && r.ok && r.code) { store.set('rtbg.free', 'got'); await R.addCode(r.code); R.pixel('Lead', { content_name: 'free_trial' }); return r; }
    if (r && (r.used || r.code === 'already_used')) store.set('rtbg.free', 'used');
    return r || { ok: false, error: 'Could not start the free trial.' };
  };
  const needsTrial = () => !R.isPro() && !R.freeUsed();

  // form: email + mobile number, then the free photos are added. Resolves true when credits were added.
  const askDetails = () => new Promise(done => {
    const wrap = document.createElement('div');
    wrap.setAttribute('role', 'dialog'); wrap.setAttribute('aria-modal', 'true'); wrap.setAttribute('aria-labelledby', 'freeTitle');
    wrap.style.cssText = 'position:fixed;inset:0;z-index:9998;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(15,23,42,.55)';
    const field = 'display:block;width:100%;box-sizing:border-box;margin-top:6px;padding:12px 14px;border:1px solid #cbd5e1;border-radius:10px;font:16px/1.3 system-ui,sans-serif';
    wrap.innerHTML = '<form novalidate style="width:100%;max-width:400px;background:#fff;color:#0f172a;border-radius:18px;padding:24px;box-shadow:0 24px 60px rgba(0,0,0,.35);font:15px/1.5 system-ui,sans-serif">'
      + '<h3 id="freeTitle" style="margin:0 0 6px;font-size:20px">Get 3 photos free</h3>'
      + '<p style="margin:0 0 16px;color:#475569">Enter your email and mobile number to get your 3 free photos. No payment needed.</p>'
      + '<label style="display:block;font-weight:600">Email<input name="email" type="email" autocomplete="email" inputmode="email" required style="' + field + '" placeholder="you@example.com"></label>'
      + '<label style="display:block;font-weight:600;margin-top:12px">Mobile number<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required style="' + field + '" placeholder="98765 43210"></label>'
      + '<p data-err role="alert" style="margin:10px 0 0;color:#b91c1c;min-height:1.2em"></p>'
      + '<button type="submit" class="btn btn-primary" style="width:100%;margin-top:8px">Get my 3 free photos</button>'
      + '<button type="button" data-cancel class="btn btn-ghost" style="width:100%;margin-top:8px">Not now</button>'
      + '<p style="margin:12px 0 0;font-size:13px;color:#64748b">One free trial per person and per device. We use your details to give you the free photos, to stop repeat free trials and to send you RemoveTheBG offers; ask us any time to stop. <a href="/privacy/" target="_blank" rel="noopener">Privacy policy</a></p>'
      + '</form>';
    document.body.appendChild(wrap);
    const form = wrap.querySelector('form'), err = wrap.querySelector('[data-err]'), btn = form.querySelector('[type=submit]');
    const email = form.elements.email, phone = form.elements.phone;
    try { const saved = JSON.parse(store.get('rtbg.lead', '{}')); if (saved.email) email.value = saved.email; if (saved.phone) phone.value = saved.phone; } catch (e) {}
    const close = ok => { wrap.remove(); removeEventListener('keydown', onKey); done(ok); };
    const onKey = e => { if (e.key === 'Escape') close(false); };
    addEventListener('keydown', onKey);
    wrap.addEventListener('click', e => { if (e.target === wrap) close(false); });
    wrap.querySelector('[data-cancel]').addEventListener('click', () => close(false));
    form.addEventListener('submit', async e => {
      e.preventDefault(); err.textContent = '';
      const em = email.value.trim(), ph = phone.value.trim();
      if (!/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(em)) { err.textContent = 'Please enter a valid email address.'; email.focus(); return; }
      if (ph.replace(/\D/g, '').length < 8) { err.textContent = 'Please enter your mobile number.'; phone.focus(); return; }
      store.set('rtbg.lead', JSON.stringify({ email: em, phone: ph }));
      btn.disabled = true; btn.textContent = 'Adding your free photos…';
      const r = await R.claimFree(em, ph).catch(() => null);
      if (r && r.ok) { close(true); toast(`${r.left} free photos added. No payment needed.`); return; }
      if (r && (r.used || r.code === 'already_used')) { close(false); R.upgrade(); return; }
      btn.disabled = false; btn.textContent = 'Get my 3 free photos';
      err.textContent = (r && r.error) || 'Could not add free photos. Please try again.';
    });
    setTimeout(() => email.focus(), 50);
  });
  let busy = null;
  const ensureTrial = () => {
    if (!needsTrial()) return Promise.resolve(true);
    busy = busy || freeAvailable().then(ok => { if (ok) return askDetails(); R.upgrade(); return false; }).finally(() => { busy = null; });
    return busy;
  };

  // every way a photo enters the editor: hero upload, paste (RTBG.addFiles), editor upload and drag-and-drop.
  // Photos wait for the form; if the visitor closes it, nothing is processed.
  if (typeof R.addFiles === 'function') {
    const add = R.addFiles;
    R.addFiles = files => { const list = [...files]; if (!needsTrial()) return add(list); ensureTrial().then(ok => { if (ok || R.isPro()) add(list); }); };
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
      'Our most popular pack: 50 photos for ' + price + ', just ' + (R.currency === 'USD' && R.perPhoto ? R.perPhoto('p50') : '₹10') + ' a photo. One-time payment, no subscription, no watermark.', [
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
    if (pk) { R.pixel('Purchase', { value: pk[R.currency] || pk.INR, currency: pk[R.currency] ? R.currency : 'INR', content_name: buying }); buying = null; }
    return r;
  };
}
