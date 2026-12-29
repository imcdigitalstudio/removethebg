#!/usr/bin/env python3
"""Adds ?v=<content hash> to the site's own scripts and styles after build.py has run.
Usage: python3 source/cachebust.py <built_site_dir>
Assets are cached by browsers for a year, so a changed file must get a new address to reach visitors."""
import os, sys, hashlib

OUT = sys.argv[1]

def ver(rel):
    return hashlib.sha1(open(os.path.join(OUT, 'assets', rel), 'rb').read()).hexdigest()[:8]

VER = {rel: ver(rel) for rel in ('css/site.css', 'js/site.js', 'js/app.js', 'js/slider.js', 'css/theme.css', 'js/tools.js', 'js/handoff.js', 'css/tools.css')}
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
print('cache-busted', count, 'pages', VER)
