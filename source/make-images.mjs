// Makes hero-orig.webp, hero-cut.webp and og.jpg from the sample photo using the same cutout model as the site.
import sharp from 'sharp';
import * as ort from 'onnxruntime-node';
const dir = 'site/assets/img/';
const src = sharp(dir + 'sample-dog.jpg').resize({ width: 1000 }).removeAlpha();
const { data: rgb, info } = await src.clone().raw().toBuffer({ resolveWithObject: true });
const W = info.width, H = info.height;
await sharp(rgb, { raw: { width: W, height: H, channels: 3 } }).webp({ quality: 78 }).toFile(dir + 'hero-orig.webp');
const N = 320;
const small = await sharp(dir + 'sample-dog.jpg').resize(N, N, { fit: 'fill' }).removeAlpha().raw().toBuffer();
const mean = [0.485, 0.456, 0.406], std = [0.229, 0.224, 0.225], plane = N * N, t = new Float32Array(3 * plane);
for (let i = 0; i < plane; i++) for (let k = 0; k < 3; k++) t[k * plane + i] = (small[i * 3 + k] / 255 - mean[k]) / std[k];
const s = await ort.InferenceSession.create('site/assets/models/cutout.onnx');
const out = await s.run({ [s.inputNames[0]]: new ort.Tensor('float32', t, [1, 3, N, N]) });
const m = out[s.outputNames[0]].data;
let lo = Infinity, hi = -Infinity; for (const v of m) { if (v < lo) lo = v; if (v > hi) hi = v; }
const mask8 = Buffer.alloc(plane); for (let i = 0; i < plane; i++) mask8[i] = Math.round((m[i] - lo) / (hi - lo + 1e-8) * 255);
const mk = await sharp(mask8, { raw: { width: N, height: N, channels: 1 } }).resize(W, H, { fit: 'fill' }).blur(0.8).extractChannel(0).raw().toBuffer({ resolveWithObject: true });
if (mk.info.channels !== 1 || info.channels !== 3) throw new Error('unexpected channels ' + mk.info.channels + '/' + info.channels);
const mask = mk.data;
const rgba = Buffer.alloc(W * H * 4);
for (let i = 0; i < W * H; i++) { rgba[i * 4] = rgb[i * 3]; rgba[i * 4 + 1] = rgb[i * 3 + 1]; rgba[i * 4 + 2] = rgb[i * 3 + 2]; rgba[i * 4 + 3] = mask[i]; }
const cut = await sharp(rgba, { raw: { width: W, height: H, channels: 4 } }).webp({ quality: 82 }).toBuffer();
await sharp(cut).toFile(dir + 'hero-cut.webp');
const text = Buffer.from(`<svg width="1200" height="630" xmlns="http://www.w3.org/2000/svg"><style>.t{font:700 58px sans-serif;fill:#f3f4f7}.b{fill:#6aa2ff}.s{font:28px sans-serif;fill:#a3a8b5}</style>
<text x="60" y="230" class="t">Product photos</text><text x="60" y="300" class="t">that sell, in</text><text x="60" y="370" class="t b">seconds.</text>
<text x="60" y="450" class="s">Free background remover + 3D scenes</text><text x="60" y="492" class="s">removethebg.com</text></svg>`);
const cutSmall = await sharp(cut).resize({ width: 560 }).png().toBuffer();
await sharp({ create: { width: 1200, height: 630, channels: 3, background: '#08090c' } })
  .composite([{ input: cutSmall, left: 610, top: Math.round((630 - Math.round(560 * H / W)) / 2) }, { input: text, left: 0, top: 0 }])
  .jpeg({ quality: 84 }).toFile(dir + 'og.jpg');
console.log('made hero-orig.webp, hero-cut.webp, og.jpg');
