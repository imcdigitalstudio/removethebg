# Small fixes applied to the built pages (run by netlify-build.sh after build.py). Prints what it changed; never stops the build. Ends by running sitemap.py.
import sys, pathlib
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'site')
def patch(rel, pairs):
    p = out / rel
    if not p.exists(): print('skip (missing):', rel); return
    t = p.read_text(encoding='utf-8'); n = 0
    for a, b in pairs:
        if a in t: t = t.replace(a, b); n += 1
        else: print('not found in', rel, ':', a[:50])
    p.write_text(t, encoding='utf-8'); print('patched', rel, n, 'of', len(pairs))
# Buy buttons: a real address behind each one (the script still opens the Razorpay checkout)
for rel in [str(f.relative_to(out)) for f in out.rglob('*.html')]:
    p = out / rel; t = p.read_text(encoding='utf-8')
    t2 = t.replace('href="#" data-checkout=', 'href="/pricing/" data-checkout=').replace('<a href="/batch-background-remover/">Batch processing</a>', '')
    # footer column titles: h3 instead of h4 so headings do not skip a level
    if '<div class="foot">' in t2:
        a = t2.index('<div class="foot">'); b = t2.index('</footer>', a)
        t2 = t2[:a] + t2[a:b].replace('<h4>', '<h3>').replace('</h4>', '</h3>') + t2[b:]
    if t2 != t: p.write_text(t2, encoding='utf-8')
patch('privacy/index.html', [
    ('on to a cutout service that works for us,', 'on to Replicate, the cloud cutout service we use,'),
    ('We do not store your photos or the cutouts, and the service deletes its temporary copies automatically shortly afterwards.', 'We do not keep your photos or the cutouts. The cutout service holds a temporary copy while it works and deletes it automatically after a short time.'),
    ('without cookies.</p>', 'without cookies (this is separate from Google Analytics, which does use cookies).</p>'),
])
# Last step: tidy the sitemap (separate script so it can be read on its own)
import subprocess
subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name('sitemap.py')), str(out)], check=True)
