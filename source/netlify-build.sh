#!/usr/bin/env bash
# Builds removethebg.com on Netlify: pages from source/, large files fetched from permanent public addresses.
set -euo pipefail
python3 source/build.py site prod
python3 source/trial.py site
python3 source/cachebust.py site
# Browser-bar colour and the night swatch: keep the neutral slate palette (the page source still carries the old values).
grep -rlE '#faf8ff|#3b2f5c' site --include=*.html | xargs -r sed -i 's/#faf8ff/#f8fafc/g;s/#3b2f5c/#475569/g;s/#1d2338/#1e293b/g'
python3 source/postfix.py site
# Dollar prices: hidden unless the Netlify setting USD_PRICES is "on" (see netlify/lib/credits.mjs)
python3 source/currency.py site
mkdir -p site/assets/models site/assets/img
LIVE="https://removethebg.com"
OLD="https://6afbf4b56f35e20ddcb4a364--jolly-cascaron-091445.netlify.app"
get() { local out="$1"; shift; for u in "$@"; do if curl -fsSL --retry 2 "$u" -o "$out"; then echo "fetched $out"; return 0; fi; done; echo "could not fetch $out"; return 1; }
# Cutouts for customers run on Replicate (netlify/functions/cutout.mjs). The models below are only used during
# this build to make the site's own sample images, and are deleted at the end so they are not published.
# Small model (4.6 MB). Same file as rembg's u2netp.onnx (Apache-2.0).
MODEL_MD5="8e83ca70e441ab06c318d82300c84806"
ok=""
for u in "$LIVE/assets/models/cutout.onnx" https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2netp.onnx; do
  if curl -fsSL --retry 2 "$u" -o site/assets/models/cutout.onnx && [ "$(md5sum site/assets/models/cutout.onnx | cut -d' ' -f1)" = "$MODEL_MD5" ]; then ok=1; echo "owner's model verified ($u)"; break; fi
done
[ -n "$ok" ] || { echo "error: could not get the owner's model with the right checksum"; exit 1; }
get site/assets/img/icon.png "$LIVE/assets/img/icon.png" "$OLD/brand-icon.png" || true
get site/assets/img/logo.png "$LIVE/assets/img/logo.png" "$OLD/brand-logo.png" || true
# Product photos (Unsplash License, free for commercial use; credits on the About page).
U="https://images.unsplash.com"
get site/assets/img/p-shoe.jpg "$U/photo-1525966222134-fcfa99b8ae77?w=1600&q=85&fm=jpg" "$LIVE/assets/img/p-shoe.jpg" || true
# Direct addresses (images.unsplash.com); the unsplash.com download links are a fallback.
D="https://images.unsplash.com"; Q="?fm=jpg&q=85&w=1600&auto=format&fit=max"
P="https://unsplash.com/photos"
# Landing-page products (Unsplash License; photographers credited on the About page). Chosen without visible brand logos,
# and checked for a clean cutout on the deploy preview (a watch and a headphones photo were dropped for messy edges).
ROWS="handbag:WNIWwZHY5gk:photo-1792334787239-0423d55192c4 skincare:Mc025PkuCRc:photo-1611080541626-4ecc5ead618d"
ROWS="$ROWS camera:F4RQJsnHs7k:photo-1537173345263-7de56a323095 sunglasses:ODhxNCO8XHY:photo-1587310311582-aa7610e90826"
ROWS="$ROWS bottle:MkuwnDkT1s0:photo-1781344116880-029945a42b75"
for row in $ROWS; do
  k="${row%%:*}"; rest="${row#*:}"; id="${rest%%:*}"; ph="${rest#*:}"
  get "site/assets/img/p-$k.jpg" "$D/$ph$Q" "$P/$id/download?force=true&w=1600" "$LIVE/assets/img/p-$k.jpg" || true
  # keep only real images
  f="site/assets/img/p-$k.jpg"; if [ -f "$f" ] && ! file "$f" | grep -qi "image"; then rm -f "$f"; fi
done
# Better cutout model for the site's own sample images (optional: if it cannot be fetched, the small model is used)
curl -fsSL --retry 2 --max-time 240 https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx -o site/assets/models/isnet.onnx || rm -f site/assets/models/isnet.onnx
if [ -f site/assets/models/isnet.onnx ] && [ "$(stat -c %s site/assets/models/isnet.onnx)" -lt 150000000 ]; then rm -f site/assets/models/isnet.onnx; fi
# Cut the product photos out: hero, editor sample, page images and og.jpg
node source/make-images.mjs
# Build-only files: not needed by visitors, so they are not published.
rm -rf site/assets/models site/assets/vendor
echo "build complete"
