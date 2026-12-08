/* RemoveTheBG editor: on-device cutout, background editor, Prompt Studio, batch, export. */
{
  const $ = id => document.getElementById(id);
  const root = document.body.dataset.root || './';
  const cfg = RTBG.config;
  const app = $('app'); if (!app) throw 0;

  const state = { items: [], cur: -1, mode: 'clean', bg: 'transparent', color: '#ffffff', ratio: 'original', fill: 85, shadow: true, format: 'png', quality: 'std' };
  const statusEl = $('appStatus');
  const say = (t, keep) => { statusEl.textContent = t; statusEl.style.opacity = 1; clearTimeout(say.t); if (!keep) say.t = setTimeout(() => statusEl.style.opacity = 0, 2800); };

  /* ---------- loading scripts and the model on demand ---------- */
  const loadScript = src => new Promise((res, rej) => { if ([...document.scripts].some(s => s.src.endsWith(src.replace(root, '')))) return res(); const s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = () => rej(new Error('Could not load ' + src)); document.head.appendChild(s); });
  let sessionP = null;
  const getSession = () => sessionP || (sessionP = (async () => {
    say('Loading the on-device AI (first time only)…', true);
    await loadScript(root + 'assets/vendor/ort.min.js');
    ort.env.wasm.wasmPaths = new URL(root + 'assets/vendor/', location.href).href;
    ort.env.wasm.numThreads = 1;
    let model = root + 'assets/models/cutout.onnx';
    if (document.body.dataset.model === 'js') { // preview hosting that cannot serve .onnx files
      await loadScript(root + 'assets/models/cutout-model.js');
      model = Uint8Array.from(atob(window.RTBG_MODEL_B64), c => c.charCodeAt(0));
    }
    return ort.InferenceSession.create(model, { executionProviders: ['wasm'] });
  })().catch(e => { sessionP = null; throw e; }));
  const loadImg = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = () => rej(new Error('That file is not an image we can read.')); i.src = src; });

  /* ---------- cutout with the owner's 4.6 MB model, unchanged (320 × 320 mask, scaled up) ---------- */
  async function cutout(img) {
    const s = await getSession();
    const N = 320, c = document.createElement('canvas'); c.width = c.height = N;
    const g = c.getContext('2d'); g.drawImage(img, 0, 0, N, N);
    const px = g.getImageData(0, 0, N, N).data, plane = N * N, t = new Float32Array(3 * plane), mean = [.485, .456, .406], std = [.229, .224, .225];
    for (let i = 0; i < plane; i++) for (let k = 0; k < 3; k++) t[k * plane + i] = (px[i * 4 + k] / 255 - mean[k]) / std[k];
    const out = await s.run({ [s.inputNames[0]]: new ort.Tensor('float32', t, [1, 3, N, N]) });
    const m = out[s.outputNames[0]].data; let lo = Infinity, hi = -Infinity;
    for (const v of m) { if (v < lo) lo = v; if (v > hi) hi = v; }
    const mc = document.createElement('canvas'); mc.width = mc.height = N; const mg = mc.getContext('2d'), mi = mg.createImageData(N, N);
    for (let i = 0; i < plane; i++) { mi.data[i * 4] = mi.data[i * 4 + 1] = mi.data[i * 4 + 2] = 255; mi.data[i * 4 + 3] = Math.round((m[i] - lo) / (hi - lo + 1e-8) * 255); }
    mg.putImageData(mi, 0, 0);
    const iw = img.naturalWidth || img.width, ih = img.naturalHeight || img.height, sc = Math.min(1, cfg.proMaxPx / Math.max(iw, ih));
    const W = Math.round(iw * sc), H = Math.round(ih * sc), cut = document.createElement('canvas'); cut.width = W; cut.height = H;
    const cg = cut.getContext('2d'); cg.drawImage(img, 0, 0, W, H); cg.globalCompositeOperation = 'destination-in'; cg.imageSmoothingQuality = 'high'; cg.drawImage(mc, 0, 0, W, H);
    return cut;
  }
  function trim(cv) {
    const g = cv.getContext('2d', { willReadFrequently: true }), W = cv.width, H = cv.height, d = g.getImageData(0, 0, W, H).data; let x0 = W, y0 = H, x1 = 0, y1 = 0;
    for (let y = 0; y < H; y += 2) for (let x = 0; x < W; x += 2) if (d[(y * W + x) * 4 + 3] > 24) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    if (x1 <= x0) return null;
    const o = document.createElement('canvas'); o.width = x1 - x0 + 2; o.height = y1 - y0 + 2; o.getContext('2d').drawImage(cv, -x0, -y0); return o;
  }

  /* ---------- items and batch ---------- */
  const strip = $('strip');
  function addItem(item) { state.items.push(item); paintStrip(); select(state.items.length - 1); return item; }
  function paintStrip() {
    strip.classList.toggle('hidden', state.items.length < 2);
    strip.innerHTML = '';
    state.items.forEach((it, i) => {
      const b = document.createElement('button'); b.className = 'thumb' + (i === state.cur ? ' on' : ''); b.title = it.name;
      b.setAttribute('aria-label', 'Edit ' + it.name);
      if (it.trimmed) { const im = new Image(); im.src = it.thumb || (it.thumb = it.trimmed.toDataURL('image/png')); im.alt = ''; b.appendChild(im); } else b.textContent = it.error ? '!' : '…';
      b.addEventListener('click', () => select(i)); strip.appendChild(b);
    });
    $('zipBtn').classList.toggle('hidden', state.items.filter(i => i.trimmed).length < 2);
  }
  function select(i) { state.cur = i; paintStrip(); render(); if (state.mode === 'studio') pushStudio(); }
  const current = () => state.items[state.cur];

  async function addFiles(files) {
    const imgs = [...files].filter(f => f.type.startsWith('image/'));
    if (!imgs.length) return say('Choose a JPG, PNG or WebP image.');
    const limit = RTBG.isPro() ? cfg.proBatch : cfg.freeBatch;
    if (imgs.length > limit) RTBG.upgrade(`Free batches hold ${cfg.freeBatch} photos; you added ${imgs.length}. The first ${limit} will be processed. With credits a batch holds ${cfg.proBatch}.`);
    const batch = imgs.slice(0, limit).map(f => addItem({ name: f.name.replace(/\.[^.]+$/, ''), file: f }));
    $('empty').classList.add('hidden');
    for (const [n, it] of batch.entries()) {
      try {
        if (it.file.size > 15 * 1024 * 1024) throw new Error('Images must be under 15 MB.');
        say(batch.length > 1 ? `Removing background ${n + 1} of ${batch.length}…` : 'Removing background…', true);
        it.img = await loadImg(URL.createObjectURL(it.file));
        it.cut = await cutout(it.img); it.trimmed = trim(it.cut);
        if (!it.trimmed) throw new Error('No clear subject found in this photo.');
      } catch (e) { it.error = e.message; say(e.message); }
      paintStrip(); if (state.items.indexOf(it) === state.cur) { render(); if (state.mode === 'studio') pushStudio(); }
    }
    if (batch.some(b => b.trimmed)) say(batch.length > 1 ? 'Batch ready' : 'Background removed');
  }
  RTBG.addFiles = files => { addFiles(files); app.scrollIntoView({ behavior: 'smooth' }); };

  /* ---------- background editor (2D) ---------- */
  const clean = $('cleanCanvas'), wrapEl = $('stageWrap');
  const RATIOS = { original: null, square: 1, portrait: 4 / 5, story: 9 / 16, landscape: 16 / 9 };
  function drawScene(cv, it, longSide) {
    const src = it.trimmed, full = it.cut;
    const r = RATIOS[state.ratio];
    let W, H;
    if (!r) { const ar = full.width / full.height; W = ar >= 1 ? longSide : Math.round(longSide * ar); H = ar >= 1 ? Math.round(longSide / ar) : longSide; }
    else { W = r >= 1 ? longSide : Math.round(longSide * r); H = r >= 1 ? Math.round(longSide / r) : longSide; }
    cv.width = W; cv.height = H;
    const g = cv.getContext('2d'); g.clearRect(0, 0, W, H);
    if (state.bg === 'color' || state.bg === 'white') { g.fillStyle = state.bg === 'white' ? '#ffffff' : state.color; g.fillRect(0, 0, W, H); }
    if (state.bg.startsWith('grad')) { const gr = g.createLinearGradient(0, 0, W, H); const p = GRADS[state.bg]; gr.addColorStop(0, p[0]); gr.addColorStop(1, p[1]); g.fillStyle = gr; g.fillRect(0, 0, W, H); }
    let x, y, w, h;
    if (!r) { w = W; h = H; x = 0; y = 0; g.save(); if (state.shadow && state.bg !== 'transparent') shadowUnder(g, W, H, W * .5, H * .96, W * .35); g.drawImage(full, 0, 0, W, H); g.restore(); return; }
    const f = state.fill / 100, s = Math.min(W * f / src.width, H * f / src.height);
    w = src.width * s; h = src.height * s; x = (W - w) / 2; y = (H - h) / 2;
    if (state.shadow && state.bg !== 'transparent') shadowUnder(g, W, H, W / 2, y + h - h * .01, w * .48);
    g.imageSmoothingQuality = 'high'; g.drawImage(src, x, y, w, h);
  }
  function shadowUnder(g, W, H, cx, cy, rx) {
    g.save(); g.translate(cx, cy); g.scale(1, .16);
    const gr = g.createRadialGradient(0, 0, 0, 0, 0, rx); gr.addColorStop(0, 'rgba(0,0,0,.32)'); gr.addColorStop(.6, 'rgba(0,0,0,.12)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(0, 0, rx, 0, Math.PI * 2); g.fill(); g.restore();
  }
  const GRADS = { gradSky: ['#dbe8ff', '#9cc1ff'], gradPeach: ['#fde3d3', '#f3a98d'], gradMint: ['#e2f6ec', '#9fd9bd'], gradNight: ['#1d2338', '#3b2f5c'] };
  function render() {
    const it = current();
    wrapEl.classList.toggle('checker', state.mode === 'clean' && state.bg === 'transparent');
    if (!it || !it.trimmed) { clean.classList.add('hidden'); return; }
    clean.classList.toggle('hidden', state.mode !== 'clean');
    drawScene(clean, it, 1200);
  }
  // before/after
  const peek = $('peekBtn');
  const showOrig = on => { const it = current(); if (!it || !it.img || state.mode !== 'clean') return; if (on) { const g = clean.getContext('2d'); g.clearRect(0, 0, clean.width, clean.height); const s = Math.min(clean.width / it.img.naturalWidth, clean.height / it.img.naturalHeight); const w = it.img.naturalWidth * s, h = it.img.naturalHeight * s; g.drawImage(it.img, (clean.width - w) / 2, (clean.height - h) / 2, w, h); } else render(); };
  ['pointerdown', 'keydown'].forEach(ev => peek.addEventListener(ev, e => { if (ev === 'keydown' && e.key !== ' ' && e.key !== 'Enter') return; showOrig(true); }));
  ['pointerup', 'pointerleave', 'keyup', 'blur'].forEach(ev => peek.addEventListener(ev, () => showOrig(false)));

  // controls
  document.querySelectorAll('[data-bg]').forEach(b => b.addEventListener('click', () => {
    state.bg = b.dataset.bg; document.querySelectorAll('[data-bg]').forEach(x => x.classList.toggle('on', x === b)); render();
  }));
  $('bgColor').addEventListener('input', e => { state.color = e.target.value; state.bg = 'color'; document.querySelectorAll('[data-bg]').forEach(x => x.classList.toggle('on', x.dataset.bg === 'color')); e.target.parentElement.style.background = e.target.value; render(); });
  $('ratio').addEventListener('change', e => { state.ratio = e.target.value; $('fillRow').classList.toggle('hidden', state.ratio === 'original'); render(); });
  $('fill').addEventListener('input', e => { state.fill = +e.target.value; $('fillVal').textContent = state.fill + '%'; render(); });
  $('shadow').addEventListener('change', e => { state.shadow = e.target.checked; render(); });

  /* ---------- Prompt Studio (3D) ---------- */
  const sCanvas = $('studioCanvas');
  let studioReady = false;
  async function ensureStudio() {
    if (studioReady) return;
    if (!window.THREE) await loadScript(root + 'assets/vendor/three.min.js');
    if (!window.Studio) await loadScript(root + 'assets/js/studio.js');
    Studio.init(sCanvas, wrapEl); studioReady = true;
    const fillSel = (id, obj) => { $(id).innerHTML = Object.entries(obj).map(([k, v]) => `<option value="${k}">${v}</option>`).join(''); };
    fillSel('sSurface', Studio.options.surface); fillSel('sProp', Studio.options.prop); fillSel('sLight', Studio.options.light);
    fillSel('sGobo', Studio.options.gobo); fillSel('sCam', Studio.options.cam); fillSel('sDecor', Studio.options.decor);
    applyPrompt();
  }
  function pushStudio() { const it = current(); if (studioReady && it && it.cut) Studio.setProduct(it.cut); }
  const syncStudio = () => { const S = Studio.state; $('sSurface').value = S.surface; $('sProp').value = S.prop; $('sLight').value = S.light; $('sGobo').value = S.gobo; $('sCam').value = S.cam; $('sDecor').value = S.decor; $('sBack').value = S.back; $('sMain').value = S.main; };
  function applyPrompt() {
    const out = Studio.applyPrompt($('prompt').value);
    const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    $('understood').innerHTML = out.hits.map(([k, v]) => `<span class="tag"><b>${esc(k)}</b>${esc(v)}</span>`).join('') + out.miss.map(w => `<span class="tag miss" title="Not in the studio vocabulary yet">${esc(w)}</span>`).join('');
    syncStudio(); pushStudio();
    say(out.fixed.length ? `Scene ready · fixed spelling: ${out.fixed.map(([o, w]) => o + ' → ' + w).join(', ')}` : out.miss.length ? `Scene ready · ${out.miss.length} word(s) not understood` : 'Scene ready');
  }
  $('promptGo').addEventListener('click', applyPrompt);
  $('prompt').addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); applyPrompt(); } });
  $('examples').addEventListener('click', e => { const c = e.target.closest('[data-p]'); if (!c) return; document.querySelectorAll('#examples .on').forEach(x => x.classList.remove('on')); c.classList.add('on'); $('prompt').value = c.dataset.p; applyPrompt(); });
  [['sSurface', 'surface'], ['sProp', 'prop'], ['sLight', 'light'], ['sGobo', 'gobo'], ['sCam', 'cam'], ['sDecor', 'decor']].forEach(([id, k]) => $(id).addEventListener('change', e => { Studio.set(k, e.target.value); syncStudio(); }));
  $('sBack').addEventListener('input', e => Studio.set('back', e.target.value));
  $('sMain').addEventListener('input', e => Studio.set('main', e.target.value));

  /* ---------- modes ---------- */
  async function setMode(m) {
    state.mode = m;
    document.querySelectorAll('.tabs button').forEach(b => { b.classList.toggle('on', b.dataset.mode === m); b.setAttribute('aria-selected', b.dataset.mode === m); });
    $('panelClean').classList.toggle('hidden', m !== 'clean'); $('panelStudio').classList.toggle('hidden', m !== 'studio');
    sCanvas.classList.toggle('hidden', m !== 'studio'); peek.classList.toggle('hidden', m !== 'clean');
    if (m === 'studio') { say('Opening Prompt Studio…', true); try { await ensureStudio(); Studio.pause(false); pushStudio(); } catch (e) { say('3D needs WebGL, which this browser has turned off.'); } }
    else if (studioReady) Studio.pause(true);
    render();
  }
  document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => setMode(b.dataset.mode)));

  /* ---------- export ---------- */
  document.querySelectorAll('input[name=quality]').forEach(r => r.addEventListener('change', e => {
    if (e.target.value === 'full' && !RTBG.isPro()) { e.target.checked = false; document.querySelector('input[name=quality][value=std]').checked = true; RTBG.upgrade('HD up to ' + cfg.proMaxPx + ' px uses 1 credit per photo.'); return; }
    state.quality = e.target.value;
  }));
  $('format').addEventListener('change', e => { state.format = e.target.value; });
  const save = (blob, name) => { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); };
  const exportSize = () => (state.quality === 'full' && RTBG.isPro()) ? cfg.proMaxPx : cfg.freeMaxPx;
  const blobOf = (it, size) => new Promise(res => {
    const cv = document.createElement('canvas'); drawScene(cv, it, size);
    if (state.format === 'jpg') { const o = document.createElement('canvas'); o.width = cv.width; o.height = cv.height; const g = o.getContext('2d'); g.fillStyle = '#ffffff'; g.fillRect(0, 0, o.width, o.height); g.drawImage(cv, 0, 0); o.toBlob(res, 'image/jpeg', .92); }
    else cv.toBlob(res, 'image/png');
  });
  $('dlBtn').addEventListener('click', async () => {
    const it = current(); if (!it || !it.trimmed) return say('Add a photo first.');
    const hd = state.quality === 'full' && RTBG.isPro();
    let b, name;
    if (state.mode === 'studio') { b = await Studio.toBlob(hd ? 2048 : cfg.freeMaxPx); name = it.name + '-scene.png'; }
    else { const size = Math.min(hd ? cfg.proMaxPx : cfg.freeMaxPx, Math.max(it.cut.width, it.cut.height) * (state.ratio === 'original' ? 1 : 1.5)); b = await blobOf(it, Math.round(size)); name = it.name + '-removethebg.' + state.format; }
    if (!b) return say('Download failed, no credit used.');
    if (hd) { say('Using 1 credit…', true); const r = await RTBG.useCredit(1); if (!r.ok) return say(r.error + ' Choose Standard to download free.'); }
    save(b, name);
    say(hd ? 'Saved in HD · ' + RTBG.credits() + ' credits left' : 'Saved');
  });
  $('zipBtn').addEventListener('click', async () => {
    say('Packing ZIP…', true);
    await loadScript('https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js');
    const zip = new JSZip();
    const ready = state.items.filter(i => i.trimmed);
    let used = 0;
    if (state.quality === 'full' && RTBG.credits() > 0) { const r = await RTBG.useCredit(Math.min(ready.length, RTBG.credits())); used = r.used; }
    let hdLeft = used;
    for (const it of ready) {
      const hd = hdLeft > 0; if (hd) hdLeft--;
      zip.file(it.name + '-removethebg.' + state.format, await blobOf(it, Math.min(hd ? cfg.proMaxPx : cfg.freeMaxPx, Math.max(it.cut.width, it.cut.height))));
    }
    const blob = await zip.generateAsync({ type: 'blob' });
    save(blob, 'removethebg-batch.zip');
    say(used ? 'ZIP saved · ' + used + ' in HD · ' + RTBG.credits() + ' credits left' : 'ZIP saved');
  });

  /* ---------- inputs ---------- */
  const file = $('appFile');
  file.addEventListener('change', e => { addFiles(e.target.files); e.target.value = ''; });
  const dz = $('appDrop');
  ['dragenter', 'dragover'].forEach(t => wrapEl.addEventListener(t, e => { e.preventDefault(); wrapEl.classList.add('drag'); }));
  ['dragleave', 'drop'].forEach(t => wrapEl.addEventListener(t, e => { e.preventDefault(); wrapEl.classList.remove('drag'); }));
  wrapEl.addEventListener('drop', e => addFiles(e.dataTransfer.files));
  dz.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); file.click(); } });
  addEventListener('paste', e => { const f = [...(e.clipboardData?.items || [])].filter(i => i.type.startsWith('image/')).map(i => i.getAsFile()); if (f.length) RTBG.addFiles(f); });

  // samples
  async function sampleBottle() {
    if (!window.THREE) await loadScript(root + 'assets/vendor/three.min.js');
    if (!window.Studio) await loadScript(root + 'assets/js/studio.js');
    const cv = Studio.sampleProduct();
    $('empty').classList.add('hidden');
    addItem({ name: 'sample-serum-bottle', img: cv, cut: cv, trimmed: trim(cv) });
  }
  $('sampleBottle').addEventListener('click', () => sampleBottle().catch(e => say(e.message)));
  $('samplePhoto').addEventListener('click', async () => {
    try {
      $('empty').classList.add('hidden');
      const it = addItem({ name: 'sample-perfume-photo' }); say('Removing background…', true);
      it.img = await loadImg(root + 'assets/img/sample-product.jpg'); it.cut = await cutout(it.img); it.trimmed = trim(it.cut);
      paintStrip(); render(); if (state.mode === 'studio') pushStudio(); say('Background removed on your device');
    } catch (e) { say('Could not run the AI here: ' + e.message); }
  });

  // open mid-use: load the sample product when the editor scrolls into view
  let auto = false;
  new IntersectionObserver(es => { if (es[0].isIntersecting && !auto && !state.items.length) { auto = true; sampleBottle().catch(() => {}); } }, { rootMargin: '200px' }).observe(app);
  if (location.hash === '#studio') setMode('studio');
}
