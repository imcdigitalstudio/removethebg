"""Preview only (branch new-look-options): copies the built home page to /look/a/, /look/b/ and /look/c/,
each with its own colours, fonts and logo, plus /look/ with the three logos side by side. Not for the live site."""
import os, re, shutil, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'site'
HERE = os.path.dirname(os.path.abspath(__file__)) + '/looks'
os.makedirs(OUT + '/assets/looks', exist_ok=True)
for f in os.listdir(HERE):
    if f.endswith(('.css', '.svg')): shutil.copy(HERE + '/' + f, OUT + '/assets/looks/' + f)
home = open(OUT + '/index.html', encoding='utf8').read()
FONTS = {'a': 'inter-tight', 'b': 'bricolage-grotesque', 'c': 'space-grotesk'}
WORD = {'a': 'removethe<b>bg</b>', 'b': 'removethe<b>bg</b>', 'c': 'removethe<b>bg</b>'}
NAMES = {'a': 'Studio White', 'b': 'Seller Pop', 'c': 'Midnight Pro'}
for k in 'abc':
    h = home.replace('="./', '="/')
    h = h.replace('<meta name="viewport"', '<meta name="robots" content="noindex"><meta name="viewport"', 1)
    font = f'<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/{FONTS[k]}@5/index.css">'
    h = re.sub(r'(<link rel="stylesheet" href="/assets/css/theme\.css[^"]*">)', r'\1' + font + f'<link rel="stylesheet" href="/assets/looks/look-{k}.css?v=2">', h, count=1)
    h = h.replace('<title>', f'<title>Option {k.upper()} ({NAMES[k]}) preview · ', 1)
    os.makedirs(f'{OUT}/look/{k}', exist_ok=True)
    open(f'{OUT}/look/{k}/index.html', 'w', encoding='utf8').write(h)
cards = ''.join(f'''<div class="opt o{k}"><h2>Option {k.upper()}: {NAMES[k]}</h2>
<div class="big"><img src="/assets/looks/logo-{k}.svg" width="160" height="160" alt=""></div>
<div class="bar"><img src="/assets/looks/logo-{k}.svg" width="34" height="34" alt=""><span>removethe<b>bg</b></span></div>
<div class="tiny"><img src="/assets/looks/logo-{k}.svg" width="16" height="16" alt=""> <img src="/assets/looks/logo-{k}.svg" width="32" height="32" alt=""> <img src="/assets/looks/logo-{k}.svg" width="64" height="64" alt=""></div>
<a href="/look/{k}/">See the home page</a></div>''' for k in 'abc')
open(f'{OUT}/look/index.html', 'w', encoding='utf8').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>RemoveTheBG logo options</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/inter-tight@5/index.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/bricolage-grotesque@5/index.css"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/space-grotesk@5/index.css">
<style>body{{margin:0;font-family:system-ui;background:#eee}}.row{{display:grid;grid-template-columns:repeat(3,1fr);min-height:100vh}}.opt{{padding:36px 28px;display:flex;flex-direction:column;align-items:center;gap:26px}}
h2{{margin:0;font-size:22px}}.big{{width:220px;height:220px;display:grid;place-items:center;border-radius:28px}}.bar{{display:flex;align-items:center;gap:10px;font-size:26px;letter-spacing:-.03em;font-weight:800;padding:12px 18px;border-radius:14px}}
.tiny{{display:flex;align-items:end;gap:14px}}a{{font-weight:700}}
.oa{{background:#fff;color:#0b0b0c;font-family:"Inter Tight Variable"}}.oa .big{{background:#f5f5f3}}.oa .bar b{{color:#16a34a}}.oa a{{color:#15803d}}
.ob{{background:#fffaf3;color:#1f1300;font-family:"Bricolage Grotesque Variable"}}.ob .big{{background:#fff1e0;border:2px solid #1f1300;box-shadow:5px 5px 0 #1f1300}}.ob .bar b{{color:#fff;background:#ff5a1f;border:2px solid #1f1300;border-radius:8px;padding:0 6px;box-shadow:2px 2px 0 #1f1300}}.ob a{{color:#d8400c}}
.oc{{background:#070b18;color:#f1f4ff;font-family:"Space Grotesk Variable"}}.oc .big{{background:#10172e}}.oc .bar b{{background:linear-gradient(90deg,#a78bfa,#22d3ee);-webkit-background-clip:text;background-clip:text;color:transparent}}.oc a{{color:#67e8f9}}
@media(max-width:800px){{.row{{grid-template-columns:1fr}}}}</style></head><body><div class="row">{cards}</div></body></html>''')
print('made look previews a, b, c')
