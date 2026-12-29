// Makes the site's product images:
//   p-<key>-orig.webp / p-<key>-cut.webp for each product photo (Unsplash License, see PHOTOS below),
//   hero-orig.webp / hero-cut.webp (the hero product), sample-product.jpg + sample-cut.webp (the editor's free sample), og.jpg.
// A photo that could not be downloaded reuses the sneaker images. If isnet.onnx was fetched, it makes these site images (better edges); the editor keeps using the small model.
import sharp from 'sharp';
import fs from 'fs';
import * as ort from 'onnxruntime-node';
const dir = 'site/assets/img/';
export const PHOTOS = ['shoe', 'handbag', 'skincare', 'camera', 'sunglasses', 'bottle', 'headphones', 'watch', 'mug', 'tshirt', 'backpack', 'ring', 'phonecase', 'lamp'];
const HERO = 'shoe', SAMPLE = 'handbag', HOME = 'headphones'; // HOME (square, AI-made photo in source/src/assets/img/p-headphones.jpg): the home page's before/after (the user wants no shoes or perfume on the home page)

const BIG = fs.existsSync('site/assets/models/isnet.onnx');
const session = await ort.InferenceSession.create(BIG ? 'site/assets/models/isnet.onnx' : 'site/assets/models/cutout.onnx');
console.log('cutout model for site images:', BIG ? 'isnet (1024)' : 'u2netp (320)');

async function cutout(file, width) {
  const base = sharp(file).rotate().resize({ width, withoutEnlargement: true }).removeAlpha();
  const { data: rgb, info } = await base.clone().raw().toBuffer({ resolveWithObject: true });
  const W = info.width, H = info.height;
  const mw = BIG ? 1024 : 320, mh = mw;
  const px = await sharp(rgb, { raw: { width: W, height: H, channels: 3 } }).resize(mw, mh, { fit: 'fill' }).raw().toBuffer();
  const mean = BIG ? [0.5, 0.5, 0.5] : [0.485, 0.456, 0.406], std = BIG ? [1, 1, 1] : [0.229, 0.224, 0.225], plane = mw * mh, t = new Float32Array(3 * plane);
  for (let i = 0; i < plane; i++) for (let k = 0; k < 3; k++) t[k * plane + i] = (px[i * 3 + k] / 255 - mean[k]) / std[k];
  const m = (await session.run({ [session.inputNames[0]]: new ort.Tensor('float32', t, [1, 3, mh, mw]) }))[session.outputNames[0]].data;
  let lo = Infinity, hi = -Infinity; for (const v of m) { if (v < lo) lo = v; if (v > hi) hi = v; }
  const mask8 = Buffer.alloc(mw * mh);
  for (let i = 0; i < mw * mh; i++) mask8[i] = Math.round((m[i] - lo) / (hi - lo + 1e-8) * 255);
  const mask = (await sharp(mask8, { raw: { width: mw, height: mh, channels: 1 } }).resize(W, H, { fit: 'fill' }).extractChannel(0).raw().toBuffer());
  const rgba = Buffer.alloc(W * H * 4);
  for (let i = 0; i < W * H; i++) { rgba[i * 4] = rgb[i * 3]; rgba[i * 4 + 1] = rgb[i * 3 + 1]; rgba[i * 4 + 2] = rgb[i * 3 + 2]; rgba[i * 4 + 3] = mask[i]; }
  cleanEdges(rgba, W, H);
  return { rgb, rgba, W, H };
}

// same edge cleaning as the editor (app.js): no faint halo, no background colour on the edges
function cleanEdges(d, W, H) {
  const n = W * H, a = new Uint8Array(n);
  for (let i = 0; i < n; i++) { const v = (d[i * 4 + 3] - 40) * 255 / 185; a[i] = v < 0 ? 0 : v > 255 ? 255 : v; }
  const r = Math.max(2, Math.min(8, Math.round(Math.max(W, H) / 250))), st = r > 4 ? 2 : 1;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = y * W + x, av = a[i]; d[i * 4 + 3] = av;
    if (av === 0 || av >= 250) continue;
    let R = 0, G = 0, B = 0, c = 0;
    for (let dy = -r; dy <= r; dy += st) { const yy = y + dy; if (yy < 0 || yy >= H) continue;
      for (let dx = -r; dx <= r; dx += st) { const xx = x + dx; if (xx < 0 || xx >= W) continue; const j = yy * W + xx; if (a[j] >= 250) { const k = j * 4; R += d[k]; G += d[k + 1]; B += d[k + 2]; c++; } } }
    if (c) { const k = i * 4; d[k] = R / c; d[k + 1] = G / c; d[k + 2] = B / c; }
  }
}

async function make(key, src, wide) {
  let { rgb, rgba, W, H } = await cutout(src, 1000);
  if (wide && Math.abs(W / H - 1.5) > .02) {
    let x0 = W, y0 = H, x1 = 0, y1 = 0;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (rgba[(y * W + x) * 4 + 3] > 128) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    let cw = W, ch = Math.round(W / 1.5); if (ch > H) { ch = H; cw = Math.round(H * 1.5); }
    const cx = Math.round(Math.min(W - cw, Math.max(0, (x0 + x1) / 2 - cw / 2))), cy = Math.round(Math.min(H - ch, Math.max(0, (y0 + y1) / 2 - ch / 2)));
    const crop = (buf, c) => { const o = Buffer.alloc(cw * ch * c); for (let y = 0; y < ch; y++) buf.copy(o, y * cw * c, ((cy + y) * W + cx) * c, ((cy + y) * W + cx + cw) * c); return o; };
    rgb = crop(rgb, 3); rgba = crop(rgba, 4); W = cw; H = ch;
  }
  await sharp(rgb, { raw: { width: W, height: H, channels: 3 } }).webp({ quality: 68 }).toFile(`${dir}p-${key}-orig.webp`);
  { // square thumbnail centred on the product
    let x0 = W, y0 = H, x1 = 0, y1 = 0;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (rgba[(y * W + x) * 4 + 3] > 128) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    const side = Math.max(1, Math.min(Math.min(W, H), Math.round(Math.max(x1 - x0, y1 - y0) * 1.25)));
    const left = Math.round(Math.min(W - side, Math.max(0, (x0 + x1) / 2 - side / 2))), top = Math.round(Math.min(H - side, Math.max(0, (y0 + y1) / 2 - side / 2)));
    await sharp(rgb, { raw: { width: W, height: H, channels: 3 } }).extract({ left, top, width: side, height: side }).resize(160, 160).webp({ quality: 74 }).toFile(`${dir}t-${key}.webp`);
  }
  // trim the transparent border so the product fills its frame
  const cut = await sharp(rgba, { raw: { width: W, height: H, channels: 4 } }).png().toBuffer();
  const trimmed = await sharp(cut).trim({ threshold: 1 }).extend({ top: 24, bottom: 24, left: 24, right: 24, background: { r: 0, g: 0, b: 0, alpha: 0 } }).webp({ quality: 84, alphaQuality: 90 }).toBuffer();
  await sharp(cut).webp({ quality: 76, alphaQuality: 85 }).toFile(`${dir}p-${key}-cut.webp`);
  await sharp(trimmed).toFile(`${dir}p-${key}-trim.webp`);
  return { W, H, cut };
}

const have = PHOTOS.filter(k => fs.existsSync(`${dir}p-${k}.jpg`));
if (!have.includes(HERO)) { console.error('error: the hero product photo is missing'); process.exit(1); }
let hero;
for (const k of have) { const r = await make(k, `${dir}p-${k}.jpg`, k === HERO); if (k === HERO) hero = r; console.log('made product images for', k); }
for (const k of PHOTOS.filter(k => !have.includes(k))) for (const s of ['orig', 'cut', 'trim']) fs.copyFileSync(`${dir}p-${HERO}-${s}.webp`, `${dir}p-${k}-${s}.webp`);
// thumbnails of a missing photo reuse the sneaker's
for (const k of PHOTOS.filter(k => !have.includes(k))) fs.copyFileSync(`${dir}t-${HERO}.webp`, `${dir}t-${k}.webp`);
// the editor's free sample: the photo plus a ready-made cutout (no model run in the visitor's browser)
{ const sk = have.includes(SAMPLE) ? SAMPLE : HERO, src = `${dir}p-${sk}.jpg`;
  await sharp(src).rotate().resize({ width: 1400, withoutEnlargement: true }).jpeg({ quality: 88 }).toFile(dir + 'sample-product.jpg');
  const sc = await cutout(dir + 'sample-product.jpg', 1400);
  await sharp(sc.rgba, { raw: { width: sc.W, height: sc.H, channels: 4 } }).webp({ quality: 88, alphaQuality: 92 }).toFile(dir + 'sample-cut.webp'); }

fs.copyFileSync(`${dir}p-${HERO}-orig.webp`, dir + 'hero-orig.webp'); fs.copyFileSync(`${dir}p-${HERO}-cut.webp`, dir + 'hero-cut.webp');
const homeKey = have.includes(HOME) ? HOME : HERO;
fs.copyFileSync(`${dir}p-${homeKey}-orig.webp`, dir + 'home-orig.webp'); fs.copyFileSync(`${dir}p-${homeKey}-cut.webp`, dir + 'home-cut.webp');
const cut = await sharp(`${dir}p-${homeKey}-trim.webp`).png().toBuffer();
const text = Buffer.from(`<svg width="1200" height="630" xmlns="http://www.w3.org/2000/svg"><style>.t{font:800 58px sans-serif;fill:#0b0b0c}.b{fill:#16a34a}.s{font:28px sans-serif;fill:#3f3f46}</style>
<text x="60" y="230" class="t">Remove the</text><text x="60" y="300" class="t">background from</text><text x="60" y="370" class="t b">product photos.</text>
<text x="60" y="450" class="s">Background remover for product photos</text><text x="60" y="492" class="s">removethebg.com</text></svg>`);
const cutSmall = await sharp(cut).resize({ width: 560, height: 560, fit: 'inside' }).png().toBuffer();
const cm = await sharp(cutSmall).metadata();
await sharp({ create: { width: 1200, height: 630, channels: 3, background: '#ffffff' } })
  .composite([{ input: cutSmall, left: 610, top: Math.round((630 - cm.height) / 2) }, { input: text, left: 0, top: 0 }])
  .jpeg({ quality: 84 }).toFile(dir + 'og.jpg');
console.log('made hero-orig.webp, hero-cut.webp, sample-product.jpg, og.jpg');

// Product images change when a photo changes, but browsers keep /assets/ files for a year: give every product image a new address from a hash of the images.
{
  const crypto = await import('crypto');
  const h = crypto.createHash('sha1');
  for (const k of PHOTOS) for (const s of ['orig', 'cut']) h.update(fs.readFileSync(`${dir}p-${k}-${s}.webp`));
  const iv = h.digest('hex').slice(0, 8);
  const walk0 = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk0(d + '/' + e.name) : [d + '/' + e.name]);
  const jsFile = 'site/assets/js/app.js';
  let js = fs.readFileSync(jsFile, 'utf8').replace(/\.webp\?v=\w+/g, `.webp?v=${iv}`);
  fs.writeFileSync(jsFile, js);
  const jv = crypto.createHash('sha1').update(js).digest('hex').slice(0, 8);
  let n0 = 0;
  for (const f of walk0('site').filter(f => f.endsWith('.html'))) {
    const html = fs.readFileSync(f, 'utf8').replace(/(assets\/img\/[\w-]+\.webp)\?v=\w+/g, `$1?v=${iv}`).replace(/(assets\/js\/app\.js)\?v=\w+/g, `$1?v=${jv}`);
    fs.writeFileSync(f, html); n0++;
  }
  console.log('product images versioned', iv, 'in', n0, 'pages');
}

// Favicon from the logo mark (black square with a peeled green corner showing a see-through checkerboard): PNG sizes, favicon.ico, and links in every page.
{
  const svg = fs.readFileSync('site/assets/img/favicon.svg');
  const png = s => sharp(svg, { density: 72 * s / 64 * 4 }).resize(s, s).png().toBuffer();
  fs.writeFileSync(dir + 'icon.png', await png(192));
  fs.writeFileSync(dir + 'apple-touch-icon.png', await png(180));
  fs.writeFileSync(dir + 'icon-512.png', await png(512));
  // favicon.ico holding 16, 32 and 48 px PNG images
  const imgs = await Promise.all([16, 32, 48].map(png));
  const head = Buffer.alloc(6 + 16 * imgs.length); head.writeUInt16LE(0, 0); head.writeUInt16LE(1, 2); head.writeUInt16LE(imgs.length, 4);
  let off = head.length;
  imgs.forEach((b, i) => { const s = [16, 32, 48][i], e = 6 + 16 * i; head[e] = s; head[e + 1] = s; head.writeUInt16LE(1, e + 4); head.writeUInt16LE(32, e + 6); head.writeUInt32LE(b.length, e + 8); head.writeUInt32LE(off, e + 12); off += b.length; });
  fs.writeFileSync('site/favicon.ico', Buffer.concat([head, ...imgs]));
  fs.writeFileSync('site/site.webmanifest', JSON.stringify({ name: 'RemoveTheBG', short_name: 'RemoveTheBG', icons: [{ src: '/assets/img/icon.png', sizes: '192x192', type: 'image/png' }, { src: '/assets/img/icon-512.png', sizes: '512x512', type: 'image/png' }], theme_color: '#ffffff', background_color: '#ffffff', display: 'standalone', start_url: '/' }));
  // new file contents need new addresses: browsers keep /assets/ files for a year
  const v = (await import('crypto')).createHash('sha1').update(svg).digest('hex').slice(0, 8);
  const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(d + '/' + e.name) : [d + '/' + e.name]);
  let n = 0;
  for (const f of walk('site').filter(f => f.endsWith('.html'))) {
    const html = fs.readFileSync(f, 'utf8').replace(/<link rel="icon" href="([^"]*?)assets\/img\/icon\.png">/, (m, r) =>
      `<link rel="icon" href="${r}assets/img/favicon.svg?v=${v}" type="image/svg+xml"><link rel="icon" href="${r}assets/img/icon.png?v=${v}" sizes="192x192"><link rel="apple-touch-icon" href="${r}assets/img/apple-touch-icon.png?v=${v}"><link rel="manifest" href="/site.webmanifest">`);
    fs.writeFileSync(f, html); n++;
  }
  console.log('made favicon from the logo, linked in', n, 'pages');
}
