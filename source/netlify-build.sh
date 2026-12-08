#!/usr/bin/env bash
# Builds removethebg.com on Netlify: pages from source/, large files fetched from permanent public addresses.
set -euo pipefail
python3 source/build.py site prod
python3 source/cachebust.py site
mkdir -p site/assets/vendor site/assets/models site/assets/img
LIVE="https://removethebg.com"
OLD="https://6afbf4b56f35e20ddcb4a364--jolly-cascaron-091445.netlify.app"
get() { local out="$1"; shift; for u in "$@"; do if curl -fsSL --retry 2 "$u" -o "$out"; then echo "fetched $out"; return 0; fi; done; echo "could not fetch $out"; return 1; }
get site/assets/vendor/three.min.js https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js
for f in ort.min.js ort-wasm-simd-threaded.wasm ort-wasm-simd-threaded.mjs; do
  get "site/assets/vendor/$f" "https://cdn.jsdelivr.net/npm/onnxruntime-web@1.20.1/dist/$f"
done
# U2-Net-p (Apache-2.0), identical to the model the site used before
get site/assets/models/cutout.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2netp.onnx "$LIVE/assets/models/cutout.onnx"
# v3: same U2-Net-p weights, any input size, 16-bit weights (2.4 MB). New file name so browsers fetch it fresh.
V3_MD5="df4c0ddf708d625ddadfb9bcb0964a2b"
if pip install --quiet --disable-pip-version-check onnx==1.23.2 && python3 source/make-model.py site/assets/models/cutout.onnx site/assets/models/cutout-v3.onnx; then
  sum=$(md5sum site/assets/models/cutout-v3.onnx | cut -d' ' -f1)
  [ "$sum" = "$V3_MD5" ] && echo "v3 model verified" || echo "warning: v3 model checksum $sum differs from the tested one"
else
  echo "warning: could not build the v3 model; using the original (the editor falls back to 320x320)"
  cp site/assets/models/cutout.onnx site/assets/models/cutout-v3.onnx
fi
get site/assets/img/icon.png "$LIVE/assets/img/icon.png" "$OLD/brand-icon.png"
get site/assets/img/logo.png "$LIVE/assets/img/logo.png" "$OLD/brand-logo.png"
# Product photos (Unsplash License, free for commercial use; credits on the About page).
U="https://images.unsplash.com"
get site/assets/img/p-shoe.jpg "$U/photo-1525966222134-fcfa99b8ae77?w=1600&q=85&fm=jpg" || true
get site/assets/img/p-perfume.jpg "$U/photo-1594125311687-3b1b3eafa9f4?w=1600&q=85&fm=jpg" || true
get site/assets/img/sample-dog.jpg "$LIVE/assets/img/sample-dog.jpg" "$OLD/samples/long-haired-dog.jpg" || true
# Cut the product photos out with the v3 model: hero, editor sample, page images and og.jpg
node source/make-images.mjs
echo "build complete"
