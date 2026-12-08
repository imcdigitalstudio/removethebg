#!/usr/bin/env python3
"""Adds ?v=<content hash> to the site's own scripts and styles after build.py has run.
Usage: python3 source/cachebust.py <built_site_dir>
Assets are cached by browsers for a year, so a changed file must get a new address to reach visitors."""
import os, sys, hashlib

OUT = sys.argv[1]

def ver(rel):
    return hashlib.sha1(open(os.path.join(OUT, 'assets', rel), 'rb').read()).hexdigest()[:8]

# studio.js is loaded from inside app.js and gallery.js, so version it there first
sv = ver('js/studio.js')
for js in ('js/app.js', 'js/gallery.js', 'js/hero3d.js'):
    fp = os.path.join(OUT, 'assets', js)
    text = open(fp).read().replace("assets/js/studio.js'", f"assets/js/studio.js?v={sv}'")
    open(fp, 'w').write(text)

VER = {rel: ver(rel) for rel in ('css/site.css', 'js/site.js', 'js/app.js', 'js/gallery.js', 'js/hero3d.js')}
count = 0
for dp, _, files in os.walk(OUT):
    for fn in files:
        if not fn.endswith('.html'):
            continue
        fp = os.path.join(dp, fn)
        html = open(fp).read()
        for rel, v in VER.items():
            html = html.replace(f'assets/{rel}"', f'assets/{rel}?v={v}"')
        open(fp, 'w').write(html)
        count += 1
print('cache-busted', count, 'pages', VER, 'studio', sv)
