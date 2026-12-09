# Rewrites site/sitemap.xml after the build: drops low-value pages, uses real last-change dates, and checks canonicals.
import sys, re, pathlib, subprocess
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'site')
DOMAIN = 'https://removethebg.com'
SKIP = {'privacy', 'terms', 'refunds', 'delivery',      # legal pages: stay live and linked, not in the sitemap
        'batch-background-remover'}                      # duplicate of /bulk-background-remover/ (301 in netlify.toml)
def last_commit(*paths):
    best = ''
    for p in paths:
        try:
            d = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', p], capture_output=True, text=True, timeout=30).stdout.strip()
        except Exception: d = ''
        best = max(best, d)
    return best
usecase_src = pathlib.Path('source/usecases.py').read_text(encoding='utf-8') if pathlib.Path('source/usecases.py').exists() else ''
def sources(slug):
    if slug.startswith('guides/') and slug != 'guides/': return ['source/guides.py']
    if slug and slug != 'guides/' and ("'" + slug.strip('/') + "'") in usecase_src: return ['source/usecases.py']
    return ['source/build.py']
xml = (out / 'sitemap.xml').read_text(encoding='utf-8')
locs = re.findall(r'<loc>([^<]+)</loc>', xml)
rows, bad, nodate = [], [], 0
for loc in locs:
    slug = loc[len(DOMAIN) + 1:]
    if slug.strip('/') in SKIP: continue
    f = out / slug / 'index.html' if slug else out / 'index.html'
    html = f.read_text(encoding='utf-8') if f.exists() else ''
    m = re.search(r'<link rel="canonical" href="([^"]*)"', html)
    if not m or m.group(1) != loc: bad.append((loc, m.group(1) if m else None))
    d = last_commit(*sources(slug))
    if not d: nodate += 1
    rows.append(f'  <url><loc>{loc}</loc>' + (f'<lastmod>{d}</lastmod>' if d else '') + '</url>\n')
(out / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(rows) + '</urlset>\n', encoding='utf-8')
print(f'sitemap: {len(rows)} URLs (from {len(locs)}), {nodate} without a date (git history unavailable)')
for loc, c in bad: print('CANONICAL MISMATCH', loc, '!=', c)
if bad: sys.exit('error: sitemap URLs differ from their canonical tags')
print('sitemap canonical check: all', len(rows), 'match')
