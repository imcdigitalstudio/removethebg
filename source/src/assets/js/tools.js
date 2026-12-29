/* Free browser tools on /free-tools/: Amazon main-image checker, resizer, compressor, JPG/PNG converters.
   Everything runs on the visitor's device: no upload, no credit. Only "Fix with the background remover"
   hands the photo to the paid editor on the home page (handoff.js), where the usual credit rules apply. */
(function () {
  'use strict';
  const $ = (s, el) => (el || document).querySelector(s);
  const h = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const kb = n => n >= 1048576 ? (n / 1048576).toFixed(n >= 10485760 ? 0 : 1) + ' MB' : Math.max(1, Math.round(n / 1024)) + ' KB';
  const base = n => (n || 'image').replace(/\.[^.]+$/, '').replace(/[^\w\-]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60) || 'image';
  const track = e => { try { window.RTBG && RTBG.track && RTBG.track(e); } catch (x) {} };
  const MIME = { jpg: 'image/jpeg', png: 'image/png', webp: 'image/webp' };

  async function decode(file) {
    if (window.createImageBitmap) {
      try { return await createImageBitmap(file, { imageOrientation: 'from-image' }); } catch (e) {}
      try { return await createImageBitmap(file); } catch (e) {}
    }
    return new Promise((res, rej) => {
      const u = URL.createObjectURL(file), im = new Image();
      im.onload = () => res(im); im.onerror = () => { URL.revokeObjectURL(u); rej(new Error('decode')); }; im.src = u;
    });
  }
  const dims = b => ({ w: b.naturalWidth || b.width, h: b.naturalHeight || b.height });
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const toBlob = (c, type, q) => new Promise(r => c.toBlob(b => r(b), type, q));
  function save(blob, name) {
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000);
  }
  // JPEG colour mode: number of components in the frame header (3 = RGB/YCbCr, 4 = CMYK)
  async function jpegComponents(file) {
    try {
      const b = new Uint8Array(await file.slice(0, 262144).arrayBuffer());
      if (b[0] !== 0xFF || b[1] !== 0xD8) return 0;
      let i = 2;
      while (i + 9 < b.length) {
        if (b[i] !== 0xFF) { i++; continue; }
        const m = b[i + 1];
        if (m >= 0xC0 && m <= 0xCF && m !== 0xC4 && m !== 0xC8 && m !== 0xCC) return b[i + 9];
        if (m === 0xD8 || (m >= 0xD0 && m <= 0xD7) || m === 0x01) { i += 2; continue; }
        i += 2 + ((b[i + 2] << 8) | b[i + 3]);
      }
    } catch (e) {}
    return 0;
  }
  // Wires a drop zone (label.drop-in with an input[type=file]) to a callback that gets a list of files.
  function dropzone(zone, onFiles) {
    const input = $('input[type=file]', zone);
    input.addEventListener('change', e => { if (e.target.files.length) onFiles([...e.target.files]); e.target.value = ''; });
    ['dragenter', 'dragover'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.add('drag'); }));
    ['dragleave', 'drop'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.remove('drag'); }));
    zone.addEventListener('drop', e => { const f = [...(e.dataTransfer.files || [])]; if (f.length) onFiles(f); });
    zone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } });
    addEventListener('paste', e => { const f = [...(e.clipboardData && e.clipboardData.items || [])].filter(i => i.type.startsWith('image/')).map(i => i.getAsFile()).filter(Boolean); if (f.length) onFiles(f); });
  }
  // Hands a photo to the editor on the home page (read by handoff.js) through IndexedDB, then opens it.
  function handoff(file, preset) {
    const go = () => { location.href = '/?fix=' + encodeURIComponent(preset) + '#app'; };
    try {
      const rq = indexedDB.open('rtbg-handoff', 1);
      rq.onupgradeneeded = () => rq.result.createObjectStore('f');
      rq.onsuccess = () => { const tx = rq.result.transaction('f', 'readwrite'); tx.objectStore('f').put({ file, name: file.name, at: Date.now() }, 'photo'); tx.oncomplete = go; tx.onerror = go; };
      rq.onerror = go;
    } catch (e) { go(); }
  }

  /* ---------------- Amazon main-image checker ---------------- */
  function amazon(root) {
    const out = $('[data-out]', root);
    let current = null;
    dropzone($('.drop-in', root), files => check(files[0]));

    async function check(file) {
      current = file; track('tool_amazon_check');
      out.innerHTML = '<p class="note">Checking your photo…</p>'; out.classList.remove('hidden');
      const rows = [];
      const ext = (file.name.split('.').pop() || '').toLowerCase();
      const type = file.type || '';
      const isJpg = /jpe?g/.test(type) || /^jpe?g$/.test(ext), isPng = /png/.test(type) || ext === 'png';
      const isGif = /gif/.test(type) || ext === 'gif', isTif = /tiff?/.test(type) || /^tiff?$/.test(ext);
      if (isJpg) rows.push(['pass', 'File type', 'JPEG, the type Amazon recommends.']);
      else if (isPng || isGif) rows.push(['pass', 'File type', (isPng ? 'PNG' : 'GIF (must not be animated)') + ' is accepted. Amazon recommends JPEG.']);
      else if (isTif) rows.push(['pass', 'File type', 'TIFF is accepted. Amazon recommends JPEG.']);
      else rows.push(['fail', 'File type', 'Amazon accepts JPEG, PNG, TIFF and non-animated GIF. This file is ' + h(ext.toUpperCase() || type || 'another type') + '. Save it as JPEG.']);
      if (isJpg && await jpegComponents(file) === 4) rows.push(['warn', 'Colour mode', 'This JPEG is CMYK. Amazon prefers RGB. Save it again as an RGB JPEG.']);

      let bmp;
      try { bmp = await decode(file); } catch (e) {
        rows.push(['warn', 'Photo', 'Your browser cannot open this file, so we could not check the background, size or framing. Save it as JPEG and check again.']);
        return show(rows, null, null);
      }
      const { w, h: hh } = dims(bmp), long = Math.max(w, hh);
      if (long > 10000) rows.push(['fail', 'Size', `${w} x ${hh} px. Amazon's maximum is 10,000 px on the longest side.`]);
      else if (long >= 1000) rows.push(['pass', 'Size', `${w} x ${hh} px. 1,000 px or more on the longest side turns on Amazon's zoom.`]);
      else if (long >= 500) rows.push(['warn', 'Size', `${w} x ${hh} px. Amazon accepts it, but zoom needs 1,000 px or more on the longest side. Amazon asks you not to enlarge small images, so use a bigger original photo if you have one.`]);
      else rows.push(['fail', 'Size', `${w} x ${hh} px. Amazon does not accept images under 500 px on the longest side.`]);

      // analyse a copy up to 1500 px (fast on phones); pure white stays pure white when scaled
      const k = Math.min(1, 1500 / long), cw = Math.max(1, Math.round(w * k)), ch = Math.max(1, Math.round(hh * k));
      const c = canvas(cw, ch), x = c.getContext('2d', { willReadFrequently: true });
      x.drawImage(bmp, 0, 0, cw, ch);
      const px = x.getImageData(0, 0, cw, ch).data;
      const bg = border(px, cw, ch);
      let box = null;
      if (bg.trans > 0.05) {
        rows.push(['fail', 'Background', 'The background is transparent. Amazon main images need a pure white background (RGB 255, 255, 255). Put the product on white and save as JPEG.']);
      } else if (bg.white >= 0.97) {
        rows.push(['pass', 'Background', 'Pure white (RGB 255, 255, 255) around the edges.']);
      } else if (bg.avg >= 215 && bg.spread < 28) {
        rows.push(['fail', 'Background', `Light grey or off-white, not pure white. The edges average RGB ${bg.r}, ${bg.g}, ${bg.b}; Amazon needs 255, 255, 255. A photo on white paper or a white wall almost always comes out like this.`]);
      } else {
        rows.push(['fail', 'Background', `Not white. The edges average RGB ${bg.r}, ${bg.g}, ${bg.b}. Amazon needs a pure white background (255, 255, 255).`]);
      }
      if (bg.trans <= 0.05 && bg.white >= 0.97) {
        box = bbox(px, cw, ch);
        if (!box) rows.push(['fail', 'Product size', 'We could not find a product: the photo looks completely white.']);
        else {
          const fill = Math.max(box.w / cw, box.h / ch), pct = Math.round(fill * 100);
          const edge = box.x <= 1 || box.y <= 1 || box.x + box.w >= cw - 1 || box.y + box.h >= ch - 1;
          if (edge) rows.push(['warn', 'Whole product', 'The product touches the edge of the photo. Amazon wants the entire product in the frame, so check that no part is cut off.']);
          if (pct >= 85) rows.push(['pass', 'Product size', `The product fills about ${pct}% of the photo. Amazon asks for 85%.`]);
          else if (pct >= 78) rows.push(['warn', 'Product size', `The product fills about ${pct}% of the photo. Amazon asks for 85%, so crop a little closer.`]);
          else rows.push(['fail', 'Product size', `The product fills only about ${pct}% of the photo. Amazon asks for 85%. Crop closer, or use Fix framing below.`]);
        }
      } else rows.push(['info', 'Product size', 'We measure how much of the photo the product fills once the background is pure white.']);
      show(rows, c, box, { bmp, w, hh, k, bgOk: bg.white >= 0.97 && bg.trans <= 0.05 });
    }

    // edge ring: share of pure-white and transparent pixels, and the average colour
    function border(px, w, h) {
      const t = Math.max(2, Math.round(Math.min(w, h) * 0.01));
      let n = 0, white = 0, trans = 0, r = 0, g = 0, b = 0, lo = 255, hi = 0;
      const at = (X, Y) => {
        const i = (Y * w + X) * 4, R = px[i], G = px[i + 1], B = px[i + 2], A = px[i + 3]; n++;
        if (A < 250) { trans++; return; }
        if (R >= 254 && G >= 254 && B >= 254) white++;
        r += R; g += G; b += B; const m = Math.min(R, G, B), M = Math.max(R, G, B); if (M - m > hi) hi = M - m; lo = Math.min(lo, m);
      };
      const step = Math.max(1, Math.floor(Math.max(w, h) / 600));
      for (let X = 0; X < w; X += step) for (let k = 0; k < t; k++) { at(X, k); at(X, h - 1 - k); }
      for (let Y = t; Y < h - t; Y += step) for (let k = 0; k < t; k++) { at(k, Y); at(w - 1 - k, Y); }
      const opaque = Math.max(1, n - trans);
      r = Math.round(r / opaque); g = Math.round(g / opaque); b = Math.round(b / opaque);
      return { white: white / Math.max(1, n), trans: trans / Math.max(1, n), r, g, b, avg: (r + g + b) / 3, spread: Math.max(r, g, b) - Math.min(r, g, b) };
    }
    // bounding box of everything that is not pure white (ignores specks: a row or column needs a few such pixels)
    function bbox(px, w, h) {
      const rows = new Uint32Array(h), cols = new Uint32Array(w);
      for (let y = 0; y < h; y++) for (let X = 0; X < w; X++) {
        const i = (y * w + X) * 4;
        if (px[i + 3] > 20 && (px[i] < 246 || px[i + 1] < 246 || px[i + 2] < 246)) { rows[y]++; cols[X]++; }
      }
      const mr = Math.max(2, Math.round(w * 0.002)), mc = Math.max(2, Math.round(h * 0.002));
      let y0 = 0, y1 = h - 1, x0 = 0, x1 = w - 1;
      while (y0 < h && rows[y0] < mr) y0++; while (y1 > y0 && rows[y1] < mr) y1--;
      while (x0 < w && cols[x0] < mc) x0++; while (x1 > x0 && cols[x1] < mc) x1--;
      if (y0 >= h || x0 >= w) return null;
      return { x: x0, y: y0, w: x1 - x0 + 1, h: y1 - y0 + 1 };
    }

    function show(rows, c, box, img) {
      const bad = rows.some(r => r[0] === 'fail'), warn = rows.some(r => r[0] === 'warn');
      const verdict = bad ? ['fail', 'Not ready for Amazon yet', 'Fix the red items below, then check again.']
        : warn ? ['warn', 'Almost ready', 'It meets the main rules. Look at the yellow items before you upload.']
        : ['pass', 'Ready for Amazon', 'It meets every rule we can measure. Check the list below by eye too.'];
      const ic = { pass: '✓', warn: '!', fail: '✕', info: 'i' };
      out.innerHTML = `<div class="tool-verdict ${verdict[0]}"><strong>${verdict[1]}</strong><span>${verdict[2]}</span></div>
        <div class="tool-split"><div class="tool-preview checker"></div><ul class="tool-checks">${rows.map(r => `<li class="${r[0]}"><b aria-hidden="true">${ic[r[0]]}</b><div><strong>${h(r[1])}</strong><span>${r[2]}</span></div></li>`).join('')}</ul></div>
        <div class="tool-actions"></div>
        <details class="tool-eye"><summary>Also check by eye (we cannot measure these)</summary><ul>
          <li>No text, logos, prices, badges such as "Best seller", star ratings or claims such as "free shipping".</li>
          <li>The product is shown once, one unit only, with only accessories that come with it.</li>
          <li>No props that are not included, no mannequin, and no packaging unless it is an important part of the product.</li>
          <li>Shoes: a single shoe, facing left, at a 45 degree angle.</li>
          <li>It is a real photo of the product, sharp, with true colours and no jagged edges.</li></ul></details>`;
      if (c) {
        const pv = $('.tool-preview', out), v = canvas(c.width, c.height), x = v.getContext('2d');
        x.drawImage(c, 0, 0);
        if (box) {
          const lw = Math.max(2, Math.round(Math.max(c.width, c.height) / 300));
          x.setLineDash([lw * 4, lw * 3]); x.lineWidth = lw; x.strokeStyle = '#2563eb'; x.strokeRect(box.x + lw / 2, box.y + lw / 2, box.w - lw, box.h - lw);
        }
        v.setAttribute('aria-label', 'Your photo' + (box ? ', with the product outlined' : '')); pv.appendChild(v);
      }
      const act = $('.tool-actions', out);
      const fixBtn = (label, primary, fn) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'btn ' + (primary ? 'btn-primary' : 'btn-ghost'); b.textContent = label; b.addEventListener('click', fn); act.appendChild(b); return b; };
      const bgBad = rows.some(r => r[1] === 'Background' && r[0] === 'fail');
      if (bgBad) {
        fixBtn('Make the background pure white', true, () => { track('tool_amazon_fix_editor'); handoff(current, 'amazon'); });
        act.insertAdjacentHTML('beforeend', '<p class="note">Opens our background remover with white, square and 85% already set. Your first 3 photos are free, then from ₹5 a photo.</p>');
      } else if (img && img.bgOk && box) {
        const need = rows.some(r => r[1] === 'Product size' && r[0] !== 'pass') || rows.some(r => r[1] === 'Whole product');
        fixBtn(need ? 'Fix framing for free' : 'Download as a square at 85%', need, () => { track('tool_amazon_reframe'); reframe(img, box); });
        act.insertAdjacentHTML('beforeend', '<p class="note">Makes a square JPEG on pure white with the product at 85%, on your device. Free, no upload.</p>');
      }
      fixBtn('Check another photo', false, () => { $('input[type=file]', root).click(); });
      out.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }

    // square JPEG on pure white, product (from the full-size photo) at 85% of the side; never enlarged
    async function reframe(img, box) {
      const s = 1 / img.k, bx = box.x * s, by = box.y * s, bw = box.w * s, bh = box.h * s;
      const side = Math.min(10000, Math.round(Math.max(bw, bh) / 0.85));
      const c = canvas(side, side), x = c.getContext('2d');
      x.fillStyle = '#fff'; x.fillRect(0, 0, side, side);
      x.imageSmoothingQuality = 'high';
      x.drawImage(img.bmp, bx, by, bw, bh, Math.round((side - bw) / 2), Math.round((side - bh) / 2), bw, bh);
      save(await toBlob(c, 'image/jpeg', 0.92), base(current.name) + '-amazon.jpg');
      if (side < 1000) act(`Saved at ${side} x ${side} px. That is under 1,000 px, so Amazon's zoom stays off. A bigger original photo fixes that.`);
      else act(`Saved: ${side} x ${side} px JPEG on pure white.`);
    }
    function act(msg) { const n = $('.tool-actions .note', out); if (n) n.textContent = msg; }
  }

  /* ---------------- batch tools: resize, compress, convert ---------------- */
  function batch(root, kind) {
    const list = $('[data-list]', root), opts = root;
    let items = [];
    dropzone($('.drop-in', root), files => add(files));
    const get = n => $('[name="' + n + '"]', opts);
    const val = n => { const e = get(n); if (!e) return null; if (e.type === 'radio') { const c = $('[name="' + n + '"]:checked', opts); return c ? c.value : null; } return e.type === 'checkbox' ? e.checked : e.value; };

    // resizer: presets fill width and height
    const preset = get('preset');
    if (preset) preset.addEventListener('change', () => { const [a, b] = preset.value.split('x'); if (a) { get('w').value = a; get('h').value = b; } refresh(); });
    ['w', 'h'].forEach(n => get(n) && get(n).addEventListener('input', () => { preset.value = ''; }));
    const q = get('q'), qv = $('[data-qv]', root);
    if (q && qv) q.addEventListener('input', () => { qv.textContent = q.value + '%'; });
    opts.addEventListener('change', e => { if (e.target.closest('[data-opts]')) refresh(); });
    const runBtn = $('[data-run]', root), allBtn = $('[data-all]', root);
    runBtn.addEventListener('click', () => run());
    allBtn.addEventListener('click', () => items.filter(i => i.out).forEach((i, n) => setTimeout(() => save(i.out, i.outName), n * 350)));

    function refresh() {
      const fmt = val('fmt'), bgRow = $('[data-bgrow]', root);
      if (bgRow) bgRow.classList.toggle('hidden', kind === 'resize' ? !(val('mode') === 'fit' || fmt === 'jpg') : false);
      const qRow = $('[data-qrow]', root); if (qRow) qRow.classList.toggle('hidden', fmt === 'png');
      items.forEach(i => { i.out = null; paint(i); }); allBtn.classList.add('hidden');
    }
    async function add(files) {
      const imgs = files.filter(f => /^image\//.test(f.type) || /\.(jpe?g|png|webp|gif|bmp|avif)$/i.test(f.name)).slice(0, 50 - items.length);
      if (!imgs.length) { list.insertAdjacentHTML('afterbegin', '<p class="note tool-err">Choose a JPG, PNG or WebP image.</p>'); return; }
      $('.tool-err', list) && $('.tool-err', list).remove();
      for (const f of imgs) {
        const it = { file: f, el: document.createElement('div') }; it.el.className = 'tool-item glass'; list.appendChild(it.el); items.push(it);
        try { it.bmp = await decode(f); const d = dims(it.bmp); it.w = d.w; it.h = d.h; } catch (e) { it.err = 'Your browser cannot open this file.'; }
        paint(it);
      }
      root.classList.add('has-files'); track('tool_' + kind + '_add');
      if (kind !== 'resize' || items.length) run();
    }
    function paint(it) {
      const info = it.err ? `<span class="bad">${h(it.err)}</span>` : `${it.w} x ${it.h} px · ${kb(it.file.size)}`;
      const res = it.out ? `<span class="ok">→ ${it.ow} x ${it.oh} px · ${kb(it.out.size)}${it.note ? ' · ' + h(it.note) : ''}</span>` : (it.busy ? '<span>Working…</span>' : '');
      it.el.innerHTML = `<div class="tool-thumb checker"></div><div class="tool-meta"><strong>${h(it.file.name)}</strong><span>${info}</span>${res}</div>`;
      if (it.bmp) { const t = canvas(96, 96), x = t.getContext('2d'), s = Math.min(96 / it.w, 96 / it.h); x.drawImage(it.bmp, (96 - it.w * s) / 2, (96 - it.h * s) / 2, it.w * s, it.h * s); $('.tool-thumb', it.el).appendChild(t); }
      if (it.out) { const b = document.createElement('button'); b.type = 'button'; b.className = 'btn btn-primary btn-sm'; b.textContent = 'Download'; b.addEventListener('click', () => { save(it.out, it.outName); track('tool_' + kind + '_download'); }); it.el.appendChild(b); }
    }
    async function run() {
      for (const it of items) {
        if (it.err || !it.bmp) continue;
        it.busy = true; paint(it);
        try { await (kind === 'resize' ? doResize(it) : kind === 'compress' ? doCompress(it) : doConvert(it)); } catch (e) { it.err = 'Could not process this image.'; }
        it.busy = false; paint(it);
      }
      allBtn.classList.toggle('hidden', items.filter(i => i.out).length < 2);
    }
    const fill = (x, w, h, color) => { if (color) { x.fillStyle = color; x.fillRect(0, 0, w, h); } };

    async function doResize(it) {
      let W = Math.round(+val('w')), H = Math.round(+val('h'));
      const mode = val('mode'), fmt = val('fmt'), bgv = val('bg');
      if (!(W > 0) && !(H > 0)) { W = it.w; H = it.h; }
      if (!(W > 0)) W = Math.round(H * it.w / it.h); if (!(H > 0)) H = Math.round(W * it.h / it.w);
      W = Math.min(W, 8000); H = Math.min(H, 8000);
      const c = canvas(W, H), x = c.getContext('2d'); x.imageSmoothingQuality = 'high';
      const color = fmt === 'jpg' ? (bgv === 'transparent' ? '#ffffff' : bgv) : (bgv === 'transparent' ? null : bgv);
      if (mode === 'stretch') { fill(x, W, H, fmt === 'jpg' ? '#ffffff' : null); x.drawImage(it.bmp, 0, 0, W, H); }
      else if (mode === 'crop') { fill(x, W, H, fmt === 'jpg' ? '#ffffff' : null); const s = Math.max(W / it.w, H / it.h), sw = W / s, sh = H / s; x.drawImage(it.bmp, (it.w - sw) / 2, (it.h - sh) / 2, sw, sh, 0, 0, W, H); }
      else { fill(x, W, H, color); const s = Math.min(W / it.w, H / it.h), dw = it.w * s, dh = it.h * s; x.drawImage(it.bmp, (W - dw) / 2, (H - dh) / 2, dw, dh); }
      it.out = await toBlob(c, MIME[fmt], fmt === 'png' ? undefined : (+val('q') || 90) / 100);
      it.ow = W; it.oh = H; it.outName = `${base(it.file.name)}-${W}x${H}.${fmt}`;
      const up = mode === 'crop' ? Math.max(W / it.w, H / it.h) : mode === 'stretch' ? Math.max(W / it.w, H / it.h) : Math.min(W / it.w, H / it.h);
      it.note = up > 1.05 ? 'enlarged, may look soft' : '';
    }
    async function doCompress(it) {
      const fmt = val('fmt') === 'same' ? (/png/.test(it.file.type) ? 'png' : /webp/.test(it.file.type) ? 'webp' : 'jpg') : val('fmt');
      const maxW = +val('maxw') || 0, target = (+val('target') || 0) * 1024;
      let s = maxW && Math.max(it.w, it.h) > maxW ? maxW / Math.max(it.w, it.h) : 1;
      const draw = sc => { const W = Math.max(1, Math.round(it.w * sc)), H = Math.max(1, Math.round(it.h * sc)), c = canvas(W, H), x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; if (fmt === 'jpg') fill(x, W, H, '#ffffff'); x.drawImage(it.bmp, 0, 0, W, H); return c; };
      let c = draw(s), blob, qq = (+val('q') || 80) / 100;
      if (fmt === 'png') blob = await toBlob(c, 'image/png');
      else if (target) {
        for (let round = 0; round < 6; round++) {
          let lo = 0.35, hi = 0.95, best = null;
          for (let k = 0; k < 7; k++) { const m = (lo + hi) / 2, b = await toBlob(c, MIME[fmt], m); if (b.size <= target) { best = b; lo = m; } else hi = m; }
          if (best) { blob = best; break; }
          s *= 0.8; c = draw(s);
        }
        if (!blob) blob = await toBlob(c, MIME[fmt], 0.35);
      } else blob = await toBlob(c, MIME[fmt], qq);
      // never hand back a bigger file than the original in the same format and size
      const sameFmt = (fmt === 'jpg' && /jpe?g/.test(it.file.type)) || (fmt === 'png' && /png/.test(it.file.type)) || (fmt === 'webp' && /webp/.test(it.file.type));
      if (sameFmt && s === 1 && blob.size >= it.file.size) { blob = it.file; it.note = 'already small, kept as it was'; }
      else it.note = Math.round(100 - blob.size / it.file.size * 100) + '% smaller';
      if (blob.size > it.file.size) it.note = 'bigger than before: try JPG or WebP';
      it.out = blob; it.ow = c.width; it.oh = c.height; it.outName = `${base(it.file.name)}-small.${fmt}`;
    }
    async function doConvert(it) {
      const fmt = root.dataset.to, c = canvas(it.w, it.h), x = c.getContext('2d');
      if (fmt === 'jpg') fill(x, it.w, it.h, val('bg') || '#ffffff');
      x.drawImage(it.bmp, 0, 0);
      it.out = await toBlob(c, MIME[fmt], fmt === 'png' ? undefined : (+val('q') || 92) / 100);
      it.ow = it.w; it.oh = it.h; it.outName = `${base(it.file.name)}.${fmt}`; it.note = '';
    }
    refresh();
  }

  document.querySelectorAll('[data-tool]').forEach(el => {
    const t = el.dataset.tool;
    if (t === 'amazon') amazon(el); else batch(el, t);
  });
})();
