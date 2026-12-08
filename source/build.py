#!/usr/bin/env python3
"""Builds the RemoveTheBG site. Usage: python3 build.py <out_dir> <prod|preview>
prod: clean absolute URLs (/pricing/). preview: relative links to index.html files (for local/artifact preview)."""
import sys, os, re, json, shutil, html
SRC = os.path.dirname(os.path.abspath(__file__)) + '/src'
CONTENT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'content.json')))
OUT, MODE = sys.argv[1], sys.argv[2]
DOMAIN = 'https://removethebg.com'
TODAY = '2026-12-08'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from usecases import UC

USE_CASES = [
  ('product-photo-background-remover', 'Product photos', 'Product Photo Background Remover'),
  ('white-background-product-photos', 'White background', 'White Background Product Photos'),
  ('transparent-png-maker', 'Transparent PNG', 'Transparent PNG Maker'),
  ('amazon-product-photo-background-remover', 'Amazon listings', 'Amazon Product Photo Background Remover'),
  ('shopify-product-image-editor', 'Shopify stores', 'Shopify Product Image Editor'),
  ('etsy-listing-image-editor', 'Etsy listings', 'Etsy Listing Image Editor'),
  ('ecommerce-background-remover', 'Ecommerce catalogs', 'Ecommerce Background Remover'),
  ('product-photo-background-changer', 'Change background', 'Product Photo Background Changer'),
  ('bulk-background-remover', 'Bulk editing', 'Bulk Background Remover'),
  ('batch-background-remover', 'Batch processing', 'Batch Background Remover'),
  ('background-remover-for-agencies', 'Agencies', 'Background Remover for Agencies'),
  ('jewelry-product-photo-editor', 'Jewelry', 'Jewelry Product Photo Editor'),
  ('perfume-product-photo-editor', 'Perfume and beauty', 'Perfume Product Photo Editor'),
  ('profile-picture-background-remover', 'Profile pictures', 'Profile Picture Background Remover'),
  ('flipkart-product-image-editor', 'Flipkart sellers', 'Flipkart Product Image Editor'),
  ('meesho-product-image-editor', 'Meesho sellers', 'Meesho Product Image Editor'),
]

def depth(path): return path.count('/')
def rootrel(path): return '../' * depth(path) if depth(path) else './'
def L(path, target):
    """link from page `path` to page `target` ('' = home, 'pricing/' etc, may include #hash)"""
    t, _, h = target.partition('#'); h = ('#' + h) if h else ''
    if MODE == 'prod': return '/' + t + h
    return rootrel(path) + (t + 'index.html' if t != '404.html' else t) + h

def esc(s): return html.escape(s, quote=True)

def head(path, title, desc, extra_ld=None, noindex=False):
    r = rootrel(path)
    canon = DOMAIN + '/' + path
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "RemoveTheBG", "url": DOMAIN, "logo": DOMAIN + "/assets/img/logo.png"}]
    if path:
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}, {"@type": "ListItem", "position": 2, "name": title.split(' | ')[0], "item": canon}]
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs})
    if extra_ld: ld += extra_ld
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="claude:search" content="RemoveTheBG, a dark, premium website for an AI background remover that runs in the browser. Visitors upload a product photo, remove the background on their device, swap in a colour or a 3D studio scene from a text prompt, and download the result. Similar to an online photo editor or product photography tool.">
<meta name="description" content="{esc(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="RemoveTheBG">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#08090c">
<link rel="icon" href="{r}assets/img/icon.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/inter-tight@5.1.0/index.css">
<link rel="stylesheet" href="{r}assets/css/site.css">
<script type="application/ld+json">{json.dumps(ld if len(ld) > 1 else ld[0])}</script>
</head>
'''

def header(path):
    uc = ''.join(f'<a href="{L(path, s + "/")}">{esc(lbl)}</a>' for s, lbl, _ in USE_CASES)
    return f'''<header class="site-head">
  <div class="wrap">
    <a class="logo" href="{L(path, '')}" aria-label="RemoveTheBG home"><span class="logo-mark checker"></span><span>removethe<b>bg</b></span></a>
    <nav class="nav" aria-label="Main">
      <a href="{L(path, '#app')}">Editor</a>
      <a href="{L(path, '#studio')}">Prompt Studio</a>
      <details><summary>Use cases</summary><div class="menu">{uc}</div></details>
      <a href="{L(path, 'pricing/')}">Pricing</a>
      <a href="{L(path, 'help/')}">Help</a>
    </nav>
    <div class="head-right">
      <span class="plan-pill">PRO</span>
      <a class="btn btn-ghost btn-sm" href="{L(path, 'account/')}">Log in</a>
      <a class="btn btn-primary btn-sm" href="{L(path, '#app')}">Start free</a>
      <button class="burger" aria-label="Menu" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    </div>
  </div>
</header>
'''

def footer(path, scripts=''):
    r = rootrel(path)
    tools = ''.join(f'<a href="{L(path, s + "/")}">{esc(lbl)}</a>' for s, lbl, _ in USE_CASES[:6])
    more = ''.join(f'<a href="{L(path, s + "/")}">{esc(lbl)}</a>' for s, lbl, _ in USE_CASES[6:12])
    return f'''<footer class="site-foot">
  <div class="wrap">
    <div class="foot">
      <div><a class="logo" href="{L(path, '')}"><span class="logo-mark checker"></span><span>removethe<b>bg</b></span></a><p style="margin-top:12px;max-width:280px">Background removal and product scenes that run on your own device. Free to start, no sign-up.</p></div>
      <div><h4>Use cases</h4>{tools}</div>
      <div><h4>More</h4>{more}</div>
      <div><h4>Product</h4><a href="{L(path, '#app')}">Editor</a><a href="{L(path, '#studio')}">Prompt Studio</a><a href="{L(path, 'pricing/')}">Pricing</a><a href="{L(path, 'help/')}">Help</a><a href="{L(path, 'account/')}">Account</a></div>
      <div><h4>Company</h4><a href="{L(path, 'about/')}">About</a><a href="{L(path, 'contact/')}">Contact</a><a href="{L(path, 'privacy/')}">Privacy</a><a href="{L(path, 'terms/')}">Terms</a><a href="{L(path, 'refunds/')}">Refunds</a></div>
    </div>
    <div class="copy"><span>© <span data-year>2026</span> RemoveTheBG</span><span>Photos are processed on your device</span></div>
  </div>
</footer>
<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="modalTitle"><div class="modal-box"><h3 id="modalTitle"></h3><p></p><div class="modal-actions" style="display:flex;gap:10px;flex-wrap:wrap"></div></div></div>
<div class="consent" id="consent" role="region" aria-label="Privacy choices"><p>We use optional cookies for ads and anonymous usage stats. Your photos are never uploaded either way.</p><button class="btn btn-ghost btn-sm" data-consent="essential">Essential only</button><button class="btn btn-primary btn-sm" data-consent="all">Accept all</button></div>
<script src="{r}assets/js/site.js"></script>
{scripts}
</body>
</html>
'''

def body_open(path): return f'<body data-root="{rootrel(path)}" data-pricing="{L(path, "pricing/")}"' + (' data-model="js"' if MODE == 'preview' else '') + '>\n'

def page(path, title, desc, main, scripts='', ld=None, noindex=False):
    return head(path, title, desc, ld, noindex) + body_open(path) + header(path) + '<main>\n' + main + '\n</main>\n' + footer(path, scripts)

def pricing_block(path, h='h2'):
    return f'''<div class="center reveal">
  <div class="kicker">Pricing</div>
  <{h}>Free for everyday use. Pro when you sell at scale.</{h}>
  <p class="lead">One simple paid plan. Cancel anytime.</p>
  <div style="display:flex;justify-content:center;flex-wrap:wrap;gap:10px;align-items:center">
    <div class="period" role="group" aria-label="Billing period"><button data-period="month">Monthly</button><button data-period="year">Yearly <em data-save>save 25%</em></button></div>
    <label class="sr" for="cur-{h}">Currency</label><select class="cur" id="cur-{h}" style="margin-top:24px"><option value="USD">USD $</option><option value="INR">INR ₹</option></select>
  </div>
</div>
<div class="plans">
  <div class="plan glass reveal">
    <h3>Free</h3><p class="desc">For trying it and occasional listings</p>
    <div class="amt" data-price-free>$0 <small>forever</small></div><div class="per">No card, no sign-up</div>
    <ul><li>Unlimited background removal</li><li>Export up to 1080 px, no watermark</li><li>Prompt Studio 3D scenes</li><li>Batch of 5 photos</li><li>All backgrounds and size presets</li><li class="no">Ads on the page</li></ul>
    <a class="btn btn-ghost" href="{L(path, '#app')}" data-plan-free>Start free</a>
  </div>
  <div class="plan glass hot reveal">
    <span class="badge">Pro</span>
    <h3>Pro</h3><p class="desc">For sellers who list every week</p>
    <div class="amt" data-price="pro">$62.99 <small>/year</small></div><div class="per" data-per="pro">About $5.25 a month, billed yearly</div>
    <ul><li>Everything in Free</li><li>Full resolution up to 4000 px</li><li>Prompt Studio exports at 2048 px</li><li>Batch of 100 photos + ZIP</li><li>No ads</li><li>Priority email support</li></ul>
    <a class="btn btn-primary" href="#" data-checkout>Get Pro</a>
  </div>
</div>
<p class="pay center reveal">Cards, UPI in India and other local methods at checkout. Prices shown before tax; tax is added where required.</p>'''

FAQ_HOME = [
  ('Is it really free?', 'Yes. Background removal is unlimited and exports up to 1080 px with no watermark. Pro adds full resolution, bigger batches and no ads.'),
  ('Are my photos uploaded?', 'No. The AI model downloads once and runs inside your browser, so your photos stay on your device. Only account and payment details go to our servers.'),
  ('What is Prompt Studio?', 'Describe a scene, like "white marble podium, soft morning light", and your product appears in a live 3D studio with real light and shadow. It builds the scene on your device in seconds, with no large download.'),
  ('Which photos work best?', 'A sharp photo where the product stands out from the background. Busy backgrounds, glass and very fine hair can leave rough edges; check the result before you publish it.'),
  ('Will images meet marketplace rules?', 'Presets give you pure white backgrounds, centred products and common sizes. Marketplace rules change, so check your seller dashboard before uploading in bulk.'),
  ('Does it work on my phone?', 'Yes, in current versions of Chrome, Safari, Edge and Firefox. The first load downloads the AI model once; after that it is cached.'),
]
def faq(items): return '<div class="faq">' + ''.join(f'<details class="glass reveal"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items) + '</div>'

def faq_ld(items): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

APP_LD = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "RemoveTheBG", "applicationCategory": "MultimediaApplication", "operatingSystem": "Web browser",
  "offers": [{"@type": "Offer", "name": "Free", "price": "0", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Pro monthly", "price": "6.99", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Pro yearly", "price": "62.99", "priceCurrency": "USD"}]}

def app_section(path):
    ex = ['white marble podium, soft morning light, leaf shadows', 'luxury black and gold, dramatic', 'pastel pink cylinder with spheres', 'wooden table, warm sunset, window shadows', 'sage linen with pebbles, spa', 'summer beach sand, bright sunny', 'neon cyberpunk cube', 'top view flat lay on terrazzo', 'pure white ecommerce background']
    exh = ''.join(f'<button class="ex" type="button">{esc(e)}</button>' for e in ex)
    return f'''<section id="app" style="padding-top:40px">
<div class="wrap">
  <div class="center">
    <div class="kicker" id="studio">Editor</div>
    <h2>Remove the background. Then stage the shot.</h2>
    <p class="lead">Clean cutouts on a colour of your choice, or type a scene and place your product in a live 3D studio.</p>
  </div>
  <div class="app">
    <aside class="side glass">
      <label class="drop-in small" id="appDrop" tabindex="0" for="appFile">
        <span class="drop-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#8fb4ff" stroke-width="2" stroke-linecap="round"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg></span>
        <span class="drop-t"><strong>Add photos</strong><span>Drop, paste or choose · JPG, PNG, WebP</span></span>
        <input type="file" id="appFile" accept="image/*" multiple hidden>
      </label>
      <div class="strip hidden" id="strip" aria-label="Your photos"></div>
      <div class="tabs" role="tablist"><button class="on" data-mode="clean" role="tab" aria-selected="true">Background</button><button data-mode="studio" role="tab" aria-selected="false">Prompt Studio</button></div>

      <div id="panelClean" style="display:grid;gap:18px">
        <div><span class="lbl">Background</span>
          <div class="sw-row">
            <button class="sw trans on" data-bg="transparent" aria-label="Transparent"></button>
            <button class="sw" data-bg="white" style="background:#fff" aria-label="White"></button>
            <button class="sw" data-bg="gradSky" style="background:linear-gradient(135deg,#dbe8ff,#9cc1ff)" aria-label="Sky gradient"></button>
            <button class="sw" data-bg="gradPeach" style="background:linear-gradient(135deg,#fde3d3,#f3a98d)" aria-label="Peach gradient"></button>
            <button class="sw" data-bg="gradMint" style="background:linear-gradient(135deg,#e2f6ec,#9fd9bd)" aria-label="Mint gradient"></button>
            <button class="sw" data-bg="gradNight" style="background:linear-gradient(135deg,#1d2338,#3b2f5c)" aria-label="Night gradient"></button>
            <span class="sw pick" data-bg="color" title="Custom colour"><input type="color" id="bgColor" value="#f3e7d9" aria-label="Custom colour"></span>
          </div></div>
        <div class="field"><label class="lbl" for="ratio">Size</label>
          <select id="ratio"><option value="original">Original shape</option><option value="square">Square 1:1 (marketplaces)</option><option value="portrait">Portrait 4:5 (social, catalogs)</option><option value="story">Story 9:16</option><option value="landscape">Landscape 16:9</option></select></div>
        <div class="field hidden" id="fillRow"><label class="lbl" for="fill">Product size <span id="fillVal" style="float:right">85%</span></label><input type="range" id="fill" min="50" max="98" value="85"></div>
        <label class="toggle-row"><span>Soft shadow under product</span><input type="checkbox" id="shadow" checked></label>
      </div>

      <div id="panelStudio" class="hidden" style="display:grid;gap:16px">
        <div class="field"><label class="lbl" for="prompt">Describe the scene</label>
          <textarea id="prompt">white marble podium, soft morning light, leaf shadows</textarea>
          <button class="btn btn-primary" id="promptGo" type="button">Create scene</button></div>
        <div><span class="lbl">Try</span><div class="sw-row" id="examples">{exh}</div></div>
        <div><span class="lbl">Understood</span><div class="chips" id="understood"></div></div>
        <div class="grid2">
          <div class="field"><label class="lbl" for="sSurface">Surface</label><select id="sSurface"></select></div>
          <div class="field"><label class="lbl" for="sProp">Prop</label><select id="sProp"></select></div>
          <div class="field"><label class="lbl" for="sLight">Light</label><select id="sLight"></select></div>
          <div class="field"><label class="lbl" for="sGobo">Shadow pattern</label><select id="sGobo"></select></div>
          <div class="field"><label class="lbl" for="sCam">Camera</label><select id="sCam"></select></div>
          <div class="field"><label class="lbl" for="sDecor">Decor</label><select id="sDecor"></select></div>
          <div class="field"><label class="lbl" for="sBack">Backdrop</label><input type="color" id="sBack" value="#ece7df" style="min-height:44px;border-radius:12px;border:1px solid var(--line2);background:#090a0e;padding:3px;width:100%"></div>
          <div class="field"><label class="lbl" for="sMain">Surface colour</label><input type="color" id="sMain" value="#f2f0ec" style="min-height:44px;border-radius:12px;border:1px solid var(--line2);background:#090a0e;padding:3px;width:100%"></div>
        </div>
      </div>

      <div style="display:grid;gap:10px">
        <span class="lbl">Export</span>
        <div class="radio-row">
          <label class="radio"><input type="radio" name="quality" value="std" checked> Standard <small>up to 1080 px</small></label>
          <label class="radio"><input type="radio" name="quality" value="full"> Full resolution <small>up to 4000 px <span class="pro-badge">PRO</span></small></label>
        </div>
        <div class="grid2"><select id="format" aria-label="File format"><option value="png">PNG</option><option value="jpg">JPG</option></select><button class="btn btn-primary" id="dlBtn" type="button">Download</button></div>
        <button class="btn btn-ghost hidden" id="zipBtn" type="button">Download all as ZIP</button>
        <p class="note">Free: batches of 5. Pro: batches of 100.</p>
      </div>
    </aside>
    <div class="canvas-wrap checker" id="stageWrap">
      <canvas id="cleanCanvas" class="hidden" aria-label="Edited image"></canvas>
      <canvas id="studioCanvas" class="full hidden" aria-label="3D product scene, drag to look around" style="touch-action:none;cursor:grab"></canvas>
      <div class="empty" id="empty"><strong>Drop a product photo here</strong>or try a sample:<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:14px"><button class="ex" id="sampleBottle" type="button">Serum bottle</button><button class="ex" id="samplePhoto" type="button">Perfume photo (runs the AI)</button></div></div>
      <div class="toolbar"><button class="btn btn-ghost btn-sm" id="peekBtn" type="button" style="background:rgba(8,9,12,.7)">Hold to see original</button></div>
      <div class="status" id="appStatus" style="opacity:0"></div>
    </div>
  </div>
  <div class="ad-slot">Advertisement (free plan only)</div>
</div>
</section>'''

def results_html(r):
    items = [('hero', 'Sneaker on a yellow backdrop'), ('p-perfume', 'Glass perfume bottles outdoors')]
    return ''.join(f'<figure class="result reveal"><div class="result-img checker"><img class="cut" src="{r}assets/img/{k}-cut.webp" alt="{esc(t)}, background removed" loading="lazy"><img class="orig" src="{r}assets/img/{k}-orig.webp" alt="" loading="lazy"></div><figcaption>{esc(t)}</figcaption></figure>' for k, t in items)

def home():
    p = ''
    r = rootrel(p)
    cases = ''.join(f'<a class="mk glass reveal" href="{L(p, s + "/")}"><h3>{esc(lbl)}</h3><p>{esc(UC[s]["card"])}</p></a>' for s, lbl, t in USE_CASES[:8])
    gal = [('studio-marble.webp', 'white marble podium, soft morning light, leaf shadows'), ('studio-luxury.webp', 'luxury black and gold, dramatic'), ('studio-spa.webp', 'sage linen with pebbles, spa'), ('studio-wood.webp', 'wooden table, warm sunset, window shadows')]
    galh = ''.join(f'<figure class="reveal"><img data-scene="{esc(c)}" alt="Product scene made from the prompt: {esc(c)}" width="640" height="640" src="data:image/gif;base64,R0lGODlhAQABAAAAACw="><figcaption><b>Prompt:</b> {esc(c)}</figcaption></figure>' for f, c in gal)
    main = f'''<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow"><i></i>AI runs on your device · nothing is uploaded</span>
      <h1><span class="grad">Product photos that sell,</span> made in seconds.</h1>
      <p class="sub">Remove the background, then drop your product on pure white or into a 3D studio scene you describe in words. Free, private, no sign-up.</p>
      <div class="drop"><label class="drop-in" id="heroDrop" tabindex="0">
        <span class="drop-ic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#8fb4ff" stroke-width="2" stroke-linecap="round"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg></span>
        <span class="drop-t"><strong>Drop a photo here</strong><span>JPG, PNG or WebP · one or many</span></span>
        <span class="drop-a"><span class="btn btn-primary">Choose images</span><small>or paste with Ctrl + V</small></span>
        <input type="file" id="heroFile" accept="image/*" multiple hidden>
      </label></div>
      <div class="trust"><span>Photos never leave your device</span><span>No watermark</span><span>Works on phones</span></div>
    </div>
    <div class="stage" id="stage" data-orig="{r}assets/img/hero-orig.webp" data-cut="{r}assets/img/hero-cut.webp">
      <div class="still checker"><img src="{r}assets/img/hero-cut.webp" alt="A sneaker photo with its background removed" width="1000" height="667" fetchpriority="high"></div>
      <div class="stat s1"><b>1080 px</b>free exports</div>
      <div class="stat s2"><b>0 uploads</b>runs on device</div>
      <div class="chip" id="chip"><i></i><span id="chipText">Original photo</span></div>
    </div>
  </div>
</section>
{app_section(p)}
<section>
  <div class="wrap">
    <div class="center reveal"><div class="kicker">Prompt Studio</div><h2>Type a scene. Get a studio shot.</h2>
      <p class="lead">Surfaces, podiums, light and shadow patterns are built live in 3D around your real product, so the product itself is never redrawn or changed. No large AI download: scenes appear in a second, even on a phone.</p></div>
    <div class="gallery">{galh}</div>
    <p class="center reveal" style="margin-top:28px"><a class="btn btn-primary" href="#studio" id="openStudio">Open Prompt Studio</a></p>
  </div>
</section>
<section style="padding-top:20px">
  <div class="wrap">
    <div class="center reveal"><div class="kicker">Real results</div><h2>Real product photos, cut out on your device</h2><p class="lead">These are ordinary photos run through the same on-device AI you get in the editor. Hover or tap to see the original.</p></div>
    <div class="results">{results_html(r)}</div>
  </div>
</section>
<section style="padding-top:20px">
  <div class="wrap">
    <div class="center reveal"><div class="kicker">How it works</div><h2>Three steps, all on your device</h2></div>
    <div class="steps">
      <div class="card glass reveal"><h3>Add your photo</h3><p>Drop one photo or a batch. The AI model loads once and runs in your browser.</p></div>
      <div class="card glass reveal"><h3>Pick the look</h3><p>Transparent, pure white, a brand colour, or a 3D scene from a short prompt.</p></div>
      <div class="card glass reveal"><h3>Download</h3><p>PNG or JPG in the size your store or social post needs, or all at once as a ZIP.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="center reveal"><div class="kicker">Use cases</div><h2>Ready for where you sell</h2><p class="lead">Square, portrait and story sizes with the product centred and filling the frame. Always check your marketplace's current image rules.</p></div>
    <div class="mk-grid">{cases}</div>
  </div>
</section>
<section style="padding-top:20px">
  <div class="wrap">
    <div class="cards">
      <div class="card glass reveal"><div class="ic">◐</div><h3>Clean cutouts</h3><p>Hair, fur and product edges separated in seconds, at your photo's own resolution.</p></div>
      <div class="card glass reveal"><div class="ic">▦</div><h3>Batch + ZIP</h3><p>Process a whole catalog with one setting and download everything together.</p></div>
      <div class="card glass reveal"><div class="ic">◍</div><h3>Soft shadows</h3><p>Ground the product so it looks photographed, not pasted.</p></div>
      <div class="card glass reveal"><div class="ic">⬚</div><h3>Smart sizing</h3><p>Square, 4:5, 9:16 and 16:9 with the product centred and scaled to fill.</p></div>
      <div class="card glass reveal"><div class="ic">✦</div><h3>3D scenes</h3><p>Marble, wood, linen, terrazzo, sand; podiums, arches, leaf and window shadows.</p></div>
      <div class="card glass reveal"><div class="ic">⇩</div><h3>No watermark</h3><p>Free exports are clean. Pro unlocks full resolution up to 4000 px.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="split glass reveal">
      <div><div class="kicker" style="color:var(--green)">Private by design</div><h2>Your photos never leave your device</h2>
        <p class="lead">The cutout model is 2.4 MB and runs inside your browser. Unreleased products, customer photos and personal pictures stay with you.</p>
        <ul class="checks"><li>No image upload for editing</li><li>Works on slow connections after the first load</li><li>No sign-up needed</li></ul></div>
      <div class="still checker" style="border-radius:24px;overflow:hidden;aspect-ratio:3/2"><img src="{r}assets/img/hero-cut.webp" alt="" loading="lazy" style="width:100%;height:100%;object-fit:contain"></div>
    </div>
  </div>
</section>
<section id="pricing">
  <div class="wrap">{pricing_block(p)}</div>
</section>
<section style="padding-top:20px">
  <div class="wrap"><div class="center reveal"><div class="kicker">FAQ</div><h2>Questions people ask</h2></div>{faq(FAQ_HOME)}</div>
</section>
<section style="padding-top:20px">
  <div class="wrap"><div class="cta glass reveal"><h2>Your next product photo is seconds away</h2><p class="lead" style="margin:0 auto 26px">No sign-up. No upload. No watermark.</p><a class="btn btn-primary btn-lg" href="#app">Remove a background free</a></div></div>
</section>'''
    scripts = f'''<script src="{r}assets/vendor/three.min.js" defer></script>
<script src="{r}assets/js/hero3d.js" defer></script>
<script src="{r}assets/js/app.js"></script>
<script src="{r}assets/js/gallery.js" defer></script>
<script>
{{const f=document.getElementById('heroFile'),d=document.getElementById('heroDrop');
f.addEventListener('change',e=>{{RTBG.addFiles(e.target.files);e.target.value='';}});
d.addEventListener('keydown',e=>{{if(e.key==='Enter'||e.key===' '){{e.preventDefault();f.click();}}}});
['dragenter','dragover'].forEach(t=>d.addEventListener(t,e=>{{e.preventDefault();d.classList.add('drag');}}));
['dragleave','drop'].forEach(t=>d.addEventListener(t,e=>{{e.preventDefault();d.classList.remove('drag');}}));
d.addEventListener('drop',e=>RTBG.addFiles(e.dataTransfer.files));
document.querySelectorAll('a[href$="#studio"]').forEach(a=>a.addEventListener('click',()=>setTimeout(()=>document.querySelector('[data-mode=studio]').click(),300)));}}
</script>'''
    return page(p, 'Remove Background from Image Free, HD Product Photos | RemoveTheBG',
                'Remove image backgrounds free in your browser, then place products on white or in 3D studio scenes from a text prompt. No upload, no sign-up, no watermark.',
                main, scripts, [{"@context": "https://schema.org", "@type": "WebSite", "name": "RemoveTheBG", "url": DOMAIN}, APP_LD, faq_ld(FAQ_HOME)])

FAQ_PRICING = [
  ('What does Free include?', 'Unlimited background removal, Prompt Studio scenes, exports up to 1080 px with no watermark, and batches of 5 photos. Free pages show ads.'),
  ('What does Pro add?', 'Full-resolution exports up to 4000 px, Prompt Studio exports at 2048 px, batches of 100 with ZIP download, no ads, and priority email support.'),
  ('Can I cancel anytime?', 'Yes. Cancel from your account and Pro stays active until the end of the period you paid for.'),
  ('Which payment methods do you take?', 'Major cards worldwide. In India you can also pay with UPI. Tax is added at checkout where the law requires it.'),
  ('Is there a refund?', 'See the refund policy for details on first-time subscriptions and duplicate charges.'),
]
def pricing():
    p = 'pricing/'
    cmp = [('Background removal', 'Unlimited', 'Unlimited'), ('Export size', '1080 px', '4000 px'), ('Prompt Studio export', '1080 px', '2048 px'), ('Batch size', '5', '100 + ZIP'), ('Watermark', 'None', 'None'), ('Ads', 'Yes', 'No'), ('Support', 'Help center', 'Priority email')]
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in cmp)
    main = f'''<section class="page-hero" style="padding-bottom:60px"><div class="wrap">{pricing_block(p, 'h1')}
  <div class="reveal" style="max-width:860px;margin:40px auto 0"><table class="compare"><thead><tr><th>Compare</th><th>Free</th><th>Pro</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
<section style="padding-top:20px"><div class="wrap"><div class="center reveal"><h2>Billing questions</h2></div>{faq(FAQ_PRICING).replace('the refund policy', f'<a class="inline-link" href="{L(p, "refunds/")}">the refund policy</a>')}</div></section>'''
    return page(p, 'Pricing: Free and Pro Plans | RemoveTheBG', 'Remove backgrounds free with no watermark. Pro adds 4000 px exports, batches of 100 and no ads for $6.99 a month or $62.99 a year.', main, '', [APP_LD, faq_ld(FAQ_PRICING)])

def simple(p, h1, lead, inner, title, desc, scripts='', noindex=False, ld=None):
    main = f'''<section class="page-hero"><div class="wrap"><div class="crumbs"><a href="{L(p, '')}">Home</a> / {esc(h1)}</div><h1 style="font-size:clamp(34px,4.4vw,52px)">{esc(h1)}</h1>{f'<p class="lead">{esc(lead)}</p>' if lead else ''}</div></section>
<section style="padding-top:24px"><div class="wrap">{inner}</div></section>'''
    return page(p, title, desc, main, scripts, ld, noindex)

def help_page():
    p = 'help/'
    groups = [('Using the editor', [('How do I remove a background?', 'Drop a photo into the editor or press Choose images. The background is removed on your device in a few seconds.'), ('How do I put my product on white?', 'In the Background tab pick the white swatch, choose Square 1:1 and set product size to around 85%.'), ('Can I edit many photos at once?', 'Yes. Add several photos together; each appears as a thumbnail you can adjust. Download all as one ZIP. Free batches hold 5 photos, Pro holds 100.'), ('How do I see the original?', 'Press and hold "Hold to see original" above the image.')]),
              ('Prompt Studio', [('What can I type?', 'Surfaces (marble, wood, concrete, terrazzo, linen, sand, paper), props (podium, cube, steps, arch), light (studio, soft morning, bright daylight, golden sunset, dramatic, neon), shadow patterns (leaves, window, blinds), decor (spheres, pebbles), camera (front, angle, low, top view) and colours.'), ('Why is a word crossed out?', 'It is not in the studio vocabulary yet. The scene uses the words it understood; you can fine-tune with the menus.'), ('Does it change my product?', 'No. Your real cutout is placed into the 3D scene. Only the surroundings are generated.')]),
              ('Plans and billing', FAQ_PRICING[:4]),
              ('Privacy', [('Do you upload my photos?', 'No. Editing happens in your browser. We never receive your image pixels.'), ('What does the cookie choice control?', 'Optional ads and anonymous usage statistics. Essential only turns both off.')])]
    inner = ''.join(f'<h2 class="reveal" style="font-size:26px;margin-top:28px">{esc(g)}</h2>' + faq(items) for g, items in groups)
    inner += f'<p class="center reveal" style="margin-top:40px">Still stuck? <a class="inline-link" href="{L(p, "contact/")}">Contact support</a>.</p>'
    return simple(p, 'Help center', 'Answers about the editor, Prompt Studio, plans and privacy.', inner, 'Help Center | RemoveTheBG', 'How to remove backgrounds, use Prompt Studio, manage your plan and keep photos private with RemoveTheBG.')

def account_page():
    p = 'account/'
    inner = f'''<div class="cards" style="grid-template-columns:repeat(2,minmax(0,1fr));margin-top:0">
  <div class="card glass"><h3>Sign in</h3><p>We email you a secure link. No password to remember.</p>
    <form data-preview="Sign-in by email link is switched on when the account system is connected." data-title="Almost there" style="display:grid;gap:12px;margin-top:18px">
      <label class="lbl" for="email">Email</label><input type="email" id="email" required placeholder="you@example.com" autocomplete="email"><button class="btn btn-primary">Email me a sign-in link</button></form></div>
  <div class="card glass"><h3>Your plan</h3>
    <dl class="kv"><dt>Plan</dt><dd id="planName">Free</dd><dt>Export size</dt><dd id="planSize">1080 px</dd><dt>Batch</dt><dd id="planBatch">5 photos</dd></dl>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:22px"><a class="btn btn-primary" href="{L(p, 'pricing/')}" id="upBtn">Upgrade to Pro</a><button class="btn btn-ghost" data-plan-free id="freeBtn">Switch preview back to Free</button></div>
    <p class="note" style="margin-top:14px">Invoices and subscription management appear here after sign-in.</p></div>
</div>'''
    js = '''<script>{const pro=RTBG.isPro();document.getElementById('planName').textContent=pro?'Pro':'Free';document.getElementById('planSize').textContent=pro?'4000 px':'1080 px';document.getElementById('planBatch').textContent=pro?'100 photos':'5 photos';document.getElementById('upBtn').classList.toggle('hidden',pro);document.getElementById('freeBtn').classList.toggle('hidden',!pro);document.getElementById('freeBtn').addEventListener('click',()=>location.reload());}</script>'''
    return simple(p, 'Account', 'Sign in to manage Pro, invoices and your settings.', inner, 'Account | RemoveTheBG', 'Sign in to RemoveTheBG to manage your plan and invoices.', js, noindex=True)

def contact_page():
    p = 'contact/'
    inner = '''<div class="with-aside" style="padding-bottom:0"><form class="glass card" data-preview="Support messages are delivered once the support inbox is connected." data-title="Message ready" style="display:grid;gap:14px">
  <label class="lbl" for="cn">Name</label><input type="text" id="cn" autocomplete="name">
  <label class="lbl" for="ce">Email</label><input type="email" id="ce" required autocomplete="email">
  <label class="lbl" for="ct">Topic</label><select id="ct"><option>Editor or Prompt Studio</option><option>Billing and Pro</option><option>Privacy</option><option>Something else</option></select>
  <label class="lbl" for="cm">Message</label><textarea id="cm" required rows="6"></textarea>
  <p class="note">Please don't attach private photos or card details.</p>
  <button class="btn btn-primary">Send message</button></form>
<aside class="aside glass"><h3>Before you write</h3><p>Most answers are in the help center, including Prompt Studio words and billing.</p><a class="btn btn-ghost" href="HELP">Open help center</a></aside></div>'''.replace('HELP', L(p, 'help/'))
    return simple(p, 'Contact', 'We usually reply within two working days.', inner, 'Contact Support | RemoveTheBG', 'Contact RemoveTheBG support about the editor, Prompt Studio, billing or privacy.')

def about_page():
    p = 'about/'
    inner = f'''<div class="prose reveal"><p>RemoveTheBG is a background remover and product photo studio that runs in your browser. We built it for people who sell online and need clean, consistent images without a studio, a designer or an upload to someone else's server.</p>
<h2>How it is different</h2><ul><li><strong>On-device AI.</strong> A compact 2.4 MB model removes backgrounds inside your browser, so your photos stay private.</li><li><strong>Prompt Studio.</strong> Describe a scene and your real product is placed in a live 3D set with real light and shadow, without a heavy AI download.</li><li><strong>Fair pricing.</strong> Free covers everyday use with no watermark. One Pro plan adds full resolution and big batches.</li></ul>
<h2>Our principles</h2><p>Show the result before asking for money. Never redraw the customer's product. Keep photos on the customer's device.</p>
<h2>Photo credits</h2><p>Sample product photos on this site are from Unsplash, used under the Unsplash License: sneaker by Paul Gaudriault, perfume bottles by Fulvio Ciccolo.</p>
<p><a class="btn btn-primary" href="{L(p, '#app')}" style="text-decoration:none;color:#fff">Open the editor</a></p></div>'''
    return simple(p, 'About RemoveTheBG', 'Private, fast product photos for sellers everywhere.', inner, 'About | RemoveTheBG', 'RemoveTheBG removes image backgrounds on your device and builds 3D product scenes from a text prompt.')

def legal(slug, h1, title):
    m = CONTENT[slug]
    m = re.sub(r'<a href="/">RemoveTheBG</a>', '', m, count=1)
    m = re.sub(r'(?s)<h1>.*?</h1>', '', m, count=1)
    m = m.replace('href="/refunds.html"', f'href="{L(slug + "/", "refunds/")}"').replace('href="/privacy.html"', f'href="{L(slug + "/", "privacy/")}"').replace('href="/terms.html"', f'href="{L(slug + "/", "terms/")}"').replace('href="/contact.html"', f'href="{L(slug + "/", "contact/")}"').replace('href="/pricing.html"', f'href="{L(slug + "/", "pricing/")}"')
    return simple(slug + '/', h1, '', f'<div class="prose">{m}</div>', title, f'{h1} for RemoveTheBG.')

def use_case(slug, short, title):
    p = slug + '/'
    u = UC[slug]; r = rootrel(p)
    steps = ''.join(f'<div class="card glass reveal"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for i, (a, b) in enumerate(u['steps'], 1))
    tips = ''.join(f'<li>{esc(t)}</li>' for t in u['tips'])
    related = ''.join(f'<a class="mk glass" href="{L(p, s2 + "/")}"><h3>{esc(lbl)}</h3><p>{esc(UC[s2]["card"])}</p></a>' for s2, lbl, _ in USE_CASES if s2 != slug)
    rel = [x for x in related.split('</a>') if x][:4]
    k = 'hero' if u['img'] == 'shoe' else 'p-' + u['img']
    inner = f'''<div class="with-aside"><div class="reveal">
  <figure class="ba"><div class="ba-img"><img src="{r}assets/img/{k}-orig.webp" alt="Original product photo" loading="lazy"><span>Before</span></div><div class="ba-img checker"><img src="{r}assets/img/{k}-cut.webp" alt="Product with the background removed" loading="lazy"><span>After</span></div></figure>
  <h2 class="sec">How to do it</h2><div class="steps steps-uc">{steps}</div>
  <h2 class="sec">Tips</h2><ul class="checks">{tips}</ul>
  <h2 class="sec">Questions</h2>{faq(u['faq'])}
  <p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, '#app')}">Open the editor free</a></p>
</div>
<aside class="aside glass"><h3>{esc(short)}</h3><p>Remove the background on your device, then export in the size you need. Free exports up to 1080 px, no watermark.</p><a class="btn btn-primary" href="{L(p, '#app')}" style="width:100%">Start free</a><p style="margin-top:16px"><a class="inline-link" href="{L(p, 'pricing/')}">See Pro</a></p></aside></div>
<div class="center" style="margin-top:56px"><h2 style="font-size:28px">Related</h2></div><div class="mk-grid">{'</a>'.join(rel)}</a></div>'''
    return simple(p, u['h1'], u['lead'], inner, f'{title}: Free Online Tool | RemoveTheBG', u['lead'][:155], '', ld=[faq_ld(u['faq'])])

def notfound():
    inner = f'<div class="center"><p class="lead" style="margin:0 auto 24px">That page moved or never existed.</p><a class="btn btn-primary" href="{L("", "")}">Go to the editor</a></div>'
    return simple('', 'Page not found', '', inner, 'Page not found | RemoveTheBG', 'Page not found.', noindex=True).replace('rel="canonical" href="https://removethebg.com/"', 'rel="canonical" href="https://removethebg.com/404.html"')

def write(path, content):
    fp = os.path.join(OUT, path, 'index.html') if not path.endswith('.html') else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fp), exist_ok=True); open(fp, 'w').write(content)

if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(SRC + '/assets', OUT + '/assets')
if MODE == 'preview':
    import base64
    open(OUT + '/assets/models/cutout-model.js', 'w').write('window.RTBG_MODEL_B64="' + base64.b64encode(open(OUT + '/assets/models/cutout.onnx', 'rb').read()).decode() + '";')
    os.remove(OUT + '/assets/models/cutout.onnx')
write('', home()); write('pricing/', pricing()); write('help/', help_page()); write('account/', account_page())
write('contact/', contact_page()); write('about/', about_page())
write('privacy/', legal('privacy', 'Privacy policy', 'Privacy Policy | RemoveTheBG'))
write('terms/', legal('terms', 'Terms of service', 'Terms of Service | RemoveTheBG'))
write('refunds/', legal('refunds', 'Refund policy', 'Refund Policy | RemoveTheBG'))
for s, short, t in USE_CASES: write(s + '/', use_case(s, short, t))
write('404.html', notfound())
pages = ['', 'pricing/', 'help/', 'about/', 'contact/', 'privacy/', 'terms/', 'refunds/'] + [s + '/' for s, _, _ in USE_CASES]
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMAIN}/{p}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in pages) + '</urlset>\n')
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /account/\nDisallow: /admin/\nSitemap: {DOMAIN}/sitemap.xml\n')
open(OUT + '/_redirects', 'w').write('/api/*  /.netlify/functions/:splat  200!\n/pricing.html  /pricing/  301\n/help.html  /help/  301\n/about.html  /about/  301\n/contact.html  /contact/  301\n/privacy.html  /privacy/  301\n/terms.html  /terms/  301\n/refunds.html  /refunds/  301\n/account.html  /account/  301\n/subscriptions.html  /pricing/  301\n/api.html  /contact/  301\n')
open(OUT + '/_headers', 'w').write('/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/models/*\n  Content-Type: application/octet-stream\n/*.wasm\n  Content-Type: application/wasm\n')
print('built', MODE, OUT)
