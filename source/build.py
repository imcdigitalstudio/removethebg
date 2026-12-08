#!/usr/bin/env python3
"""Builds the RemoveTheBG site. Usage: python3 build.py <out_dir> <prod|preview>
prod: clean absolute URLs (/pricing/). preview: relative links to index.html files (for local/artifact preview)."""
import sys, os, re, json, shutil, html
SRC = os.path.dirname(os.path.abspath(__file__)) + '/src'
CONTENT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'content.json')))
OUT, MODE = sys.argv[1], sys.argv[2]
DOMAIN = 'https://removethebg.com'
TODAY = '2026-12-08'
BIZ = 'Remove The BG'
OWNER = 'Ibrahim Mohamedali Chunawala'
BIZ_FULL = f'{BIZ}, owned by {OWNER}, India'
EMAIL = 'removethebg.com@gmail.com'
PHONE = '+91 90042 50422'
WA = 'https://wa.me/919004250422'
ADS_CLIENT = 'ca-pub-5868009323790590'
GSC_TOKEN = ''  # Google Search Console: paste the content="..." value of its HTML tag here
GA_ID = 'G-Y70X0615FS'  # Google Analytics 4
GA_HEAD = ('<script async src="https://www.googletagmanager.com/gtag/js?id=' + GA_ID + '"></script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag(\'js\',new Date());gtag(\'config\',\'' + GA_ID + '\');</script>\n')
ADS_HEAD = ('<meta name="google-adsense-account" content="' + ADS_CLIENT + '">\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + ADS_CLIENT + '" crossorigin="anonymous"></script>')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from usecases import UC
from guides import GUIDES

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
    gsc = f'<meta name="google-site-verification" content="{GSC_TOKEN}">\n' if GSC_TOKEN and not path else ''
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
<script>try{{if((parseInt(localStorage.getItem('rtbg.credits'),10)||0)>0)(window.adsbygoogle=window.adsbygoogle||[]).pauseAdRequests=1}}catch(e){{}}</script>
{gsc}{"" if path.startswith("admin") else GA_HEAD + ADS_HEAD}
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
      <a href="{L(path, 'guides/')}">Guides</a>
      <a href="{L(path, 'help/')}">Help</a>
    </nav>
    <div class="head-right">
      <span class="plan-pill" data-credit-pill>0 credits</span>
      <a class="btn btn-ghost btn-sm" href="{L(path, 'account/')}">My credits</a>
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
      <div><a class="logo" href="{L(path, '')}"><span class="logo-mark checker"></span><span>removethe<b>bg</b></span></a><p style="margin-top:12px;max-width:280px">Background removal and product scenes that run on your own device. Free to start, no sign-up.</p><p style="margin-top:12px;overflow-wrap:anywhere"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{WA}" rel="noopener">WhatsApp {PHONE}</a></p></div>
      <div><h4>Use cases</h4>{tools}</div>
      <div><h4>More</h4>{more}</div>
      <div><h4>Product</h4><a href="{L(path, '#app')}">Editor</a><a href="{L(path, '#studio')}">Prompt Studio</a><a href="{L(path, 'pricing/')}">Pricing</a><a href="{L(path, 'help/')}">Help</a><a href="{L(path, 'account/')}">My credits</a><a href="{L(path, 'guides/')}">Guides</a><a href="#" class="install-btn">Install the app</a></div>
      <div><h4>Company</h4><a href="{L(path, 'about/')}">About</a><a href="{L(path, 'contact/')}">Contact</a><a href="{L(path, 'privacy/')}">Privacy</a><a href="{L(path, 'terms/')}">Terms</a><a href="{L(path, 'refunds/')}">Refunds</a><a href="{L(path, 'delivery/')}">Delivery</a></div>
    </div>
    <div class="copy"><span>© <span data-year>2026</span> {BIZ} · India</span><span>Photos are processed on your device</span></div>
  </div>
</footer>
<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="modalTitle"><div class="modal-box"><h3 id="modalTitle"></h3><p></p><div class="modal-actions" style="display:flex;gap:10px;flex-wrap:wrap"></div></div></div>
<script src="{r}assets/js/site.js"></script>
{scripts}
</body>
</html>
'''

def body_open(path): return f'<body data-root="{rootrel(path)}" data-pricing="{L(path, "pricing/")}"' + (' data-model="js"' if MODE == 'preview' else '') + '>\n'

def page(path, title, desc, main, scripts='', ld=None, noindex=False):
    return head(path, title, desc, ld, noindex) + body_open(path) + header(path) + '<main>\n' + main + '\n</main>\n' + footer(path, scripts)

PACKS = [('p50', 50, '1 month', 'For a few listings', ''), ('p500', 500, '6 months', 'For sellers who list every week', 'Most popular'), ('p1000', 1000, '12 months', 'For big catalogs and agencies', 'Best value')]
PACK_USD = {'p50': 4.99, 'p500': 29.99, 'p1000': 49.99}

def pricing_block(path, h='h2'):
    cards = ''
    for pid, n, valid, desc, badge in PACKS:
        hot = ' hot' if badge == 'Most popular' else ''
        b = f'<span class="badge">{badge}</span>' if badge else ''
        usd = PACK_USD[pid]
        cards += f'''
  <div class="plan glass{hot} reveal">{b}
    <h3>{n:,} credits</h3><p class="desc">{desc}</p>
    <div class="amt" data-pack-price="{pid}">${usd}</div><div class="per" data-pack-per="{pid}">${usd / n:.3f} per photo</div>
    <ul><li>{n:,} HD downloads or Studio scenes</li><li>Up to 4000 px; Studio at 2048 px</li><li>Batches of 100 + ZIP</li><li>No ads</li><li>Credits valid for {valid}</li></ul>
    <a class="btn {'btn-primary' if hot else 'btn-ghost'}" href="#" data-checkout="{pid}">Buy {n:,} credits</a>
  </div>'''
    return f'''<div class="center reveal">
  <div class="kicker">Pricing</div>
  <{h}>Free to use. Pay only for HD.</{h}>
  <p class="lead">No subscription. Buy a credit pack when you need full-resolution photos. 1 credit = 1 HD download or 1 HD Studio scene.</p>
  <label class="sr" for="cur-{h}">Currency</label><select class="cur" id="cur-{h}" style="margin-top:20px"><option value="USD">USD $</option><option value="INR">INR ₹</option></select>
</div>
<div class="plans plans4">
  <div class="plan glass reveal">
    <h3>Free</h3><p class="desc">For trying it and occasional listings</p>
    <div class="amt" data-price-free>$0</div><div class="per">No card, no sign-up</div>
    <ul><li>Background removal on your device</li><li>Standard downloads up to 1080 px</li><li>Prompt Studio 3D scenes</li><li>Batches of 5 photos</li><li>No watermark</li></ul>
    <a class="btn btn-ghost" href="{L(path, '#app')}">Start free</a>
  </div>{cards}
</div>
<p class="pay center reveal">One-time payment through Razorpay: UPI, cards or net banking. No auto-renew, no sign-up, same price everywhere.</p>'''

FAQ_HOME = [
  ('Is it really free?', 'Yes. Background removal, Prompt Studio and standard downloads up to 1080 px are free with no watermark. Credit packs add HD downloads up to 4000 px and batches of 100.'),
  ('Are my photos uploaded?', 'No. The AI model downloads once and runs inside your browser, so your photos stay on your device. Only account and payment details go to our servers.'),
  ('What is Prompt Studio?', 'Tap a ready scene like Diwali, Wedding or Luxury, or describe one in English, Hindi or Hinglish, such as "white marble podium, soft morning light" or "lal makhmal, sunehra, diya". Your product appears in a live 3D studio with real light and shadow. Spelling mistakes are fixed for you.'),
  ('Which photos work best?', 'A sharp photo where the product stands out from the background. Busy backgrounds, glass and very fine hair can leave rough edges; check the result before you publish it.'),
  ('Will images meet marketplace rules?', 'Presets give you pure white backgrounds, centred products and common sizes. Marketplace rules change, so check your seller dashboard before uploading in bulk.'),
  ('Does it work on my phone?', 'Yes, in current versions of Chrome, Safari, Edge and Firefox. The first load downloads the AI model once; after that it is cached.'),
]
def faq(items): return '<div class="faq">' + ''.join(f'<details class="glass reveal"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items) + '</div>'

def faq_ld(items): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

APP_LD = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "RemoveTheBG", "applicationCategory": "MultimediaApplication", "operatingSystem": "Web browser",
  "offers": [{"@type": "Offer", "name": "Free", "price": "0", "priceCurrency": "USD"}, {"@type": "Offer", "name": "50 credits", "price": "4.99", "priceCurrency": "USD"}, {"@type": "Offer", "name": "500 credits", "price": "29.99", "priceCurrency": "USD"}, {"@type": "Offer", "name": "1000 credits", "price": "49.99", "priceCurrency": "USD"}]}

def app_section(path):
    scenes = [('🤍', 'Plain white', 'pure white ecommerce background', '#ffffff,#e9e9e9'),
              ('🪔', 'Diwali', 'diwali marble podium, gold, diyas, candle light', '#6e1f2a,#d4af37'),
              ('💍', 'Wedding', 'wedding red velvet podium, gold, rose petals', '#8a1f2e,#e8b4a0'),
              ('🎨', 'Holi', 'holi bright colours, confetti, sunny', '#ffd23f,#ff3d7f'),
              ('✨', 'Luxury', 'luxury black and gold, dramatic', '#1a1a1c,#d4af37'),
              ('💎', 'Jewellery', 'jewellery navy velvet podium, gold, dramatic', '#1d2a4d,#c9a44c'),
              ('🌿', 'Ayurveda', 'ayurveda sage linen, green leaves, morning light', '#a9b8a0,#e9e1d3'),
              ('🌸', 'Pastel', 'pastel pink cylinder with spheres', '#f6d3dc,#f2b8c6'),
              ('☕', 'Wooden table', 'wooden table, warm sunset, window shadows', '#b8865a,#f6c3a1'),
              ('🕌', 'Eid', 'eid emerald, gold, jaali shadows, candle light', '#1f7a55,#d4af37'),
              ('🏖️', 'Beach', 'summer beach sand, bright sunny, pebbles', '#9fd0f2,#e2cda7'),
              ('👟', 'Street', 'shoes concrete cube, blinds shadows', '#9a9ca1,#d9d7d2'),
              ('🌃', 'Neon', 'neon cyberpunk cube', '#15132b,#e23cb4'),
              ('📐', 'Flat lay', 'top view flat lay on terrazzo', '#efe9df,#c97b5d')]
    exh = ''.join(f'<button class="scene-card" type="button" data-p="{esc(pr)}" style="--g:linear-gradient(135deg,{g})"><i>{ic}</i><span>{esc(nm)}</span></button>' for ic, nm, pr, g in scenes)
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
        <div><span class="lbl">Touch up</span>
          <div class="seg"><button type="button" data-brush="erase">Erase</button><button type="button" data-brush="restore">Restore</button><button type="button" id="undoBtn" disabled>Undo</button></div>
          <div class="field hidden" id="brushSizeRow" style="margin-top:12px"><label class="lbl" for="brushSize">Brush size</label><input type="range" id="brushSize" min="6" max="120" value="34"></div></div>
      </div>

      <div id="panelStudio" class="hidden" style="display:grid;gap:16px">
        <div><span class="lbl">One-tap scenes</span><div class="scene-grid" id="examples">{exh}</div></div>
        <div class="field"><label class="lbl" for="prompt">Or describe it in your words <small style="font-weight:500;color:var(--dim)">English, Hindi or Hinglish · spelling mistakes are OK</small></label>
          <textarea id="prompt">white marble podium, soft morning light, leaf shadows</textarea>
          <button class="btn btn-primary" id="promptGo" type="button">Create scene</button></div>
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
          <label class="radio"><input type="radio" name="quality" value="full"> Full resolution <small>up to 4000 px <span class="pro-badge">1 CREDIT</span></small></label>
        </div>
        <div class="grid2"><select id="format" aria-label="File format"><option value="png">PNG</option><option value="jpg">JPG</option></select><button class="btn btn-primary" id="dlBtn" type="button">Download</button></div>
        <button class="btn btn-ghost hidden" id="zipBtn" type="button">Download all as ZIP</button>
        <p class="note" id="creditNote">Free: batches of 5, standard size. With credits: HD and batches of 100.</p>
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
  <div class="after-dl glass hidden" id="afterDl"><div class="after-row"><div><strong>Saved ✓</strong><span>Like the result? Tell a friend who sells online.</span></div><div class="after-btns"><button class="btn btn-ghost btn-sm" id="shareFile" type="button" hidden>Share photo</button><a class="btn btn-primary btn-sm" id="shareWa" href="https://wa.me/" target="_blank" rel="noopener">Share on WhatsApp</a></div></div><div data-ad="after"></div></div>
  <div class="ad-wrap" data-ad="banner"></div>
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
      <button class="btn btn-ghost btn-sm install-btn" type="button" style="margin-top:16px">Install the app</button>
    </div>
    <div class="stage" id="stage" data-orig="{r}assets/img/hero-orig.webp" data-cut="{r}assets/img/hero-cut.webp" data-product="{r}assets/img/p-perfume-cut.webp">
      <div class="still checker"><img src="{r}assets/img/hero-cut.webp" alt="A sneaker photo with its background removed" width="1000" height="667" fetchpriority="high"></div>
      <div class="stat s1"><b>1080 px</b>free exports</div>
      <div class="stat s2"><b>0 uploads</b>runs on device</div>
      <div class="chip" id="chip"><i></i><span id="chipText">Live 3D studio</span></div>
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
      <div class="card glass reveal"><div class="ic">⇩</div><h3>No watermark</h3><p>Free exports are clean. Credits unlock HD up to 4000 px.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="split glass reveal">
      <div><div class="kicker" style="color:var(--green)">Private by design</div><h2>Your photos never leave your device</h2>
        <p class="lead">The cutout model is 4.6 MB and runs inside your browser. Unreleased products, customer photos and personal pictures stay with you.</p>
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
  ('What does Free include?', 'Background removal on your device, Prompt Studio scenes, standard downloads up to 1080 px with no watermark, and batches of 5 photos.'),
  ('What is a credit?', 'One credit is one HD download (up to 4000 px) or one HD Prompt Studio scene (2048 px). Removing backgrounds and trying scenes never uses credits; only the HD download does. Failed downloads do not use a credit.'),
  ('Do credits expire?', 'Yes. 50 credits are valid for 1 month, 500 credits for 6 months and 1,000 credits for 12 months from the day you buy. The expiry date is shown after you pay and on the My credits page.'),
  ('How do I use my credits on another phone?', 'After you pay you get a credit code like RTBG-7K2M-9XQ4. Your credits work right away on that device. To use them on another phone or computer, open My credits there and enter the code. Keep the code private: anyone with it can use your credits.'),
  ('Is this a subscription?', 'No. Each pack is a one-time payment and never renews on its own. Buy another pack when you need more.'),
  ('Which payment methods do you take?', 'Secure Razorpay checkout: UPI (Google Pay, PhonePe, Paytm and more), cards, net banking and wallets. Prices are the same in India and abroad.'),
  ('Is there a refund?', 'See the refund policy for unused credits and duplicate charges.'),
]
def pricing():
    p = 'pricing/'
    cmp = [('Background removal', 'Free', 'Free'), ('Download size', '1080 px', '4000 px'), ('Prompt Studio download', '1080 px', '2048 px'), ('Batch size', '5', '100 + ZIP'), ('Watermark', 'None', 'None'), ('Cost', '₹0 / $0', 'From ₹5 / 5¢ per photo')]
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in cmp)
    main = f'''<section class="page-hero" style="padding-bottom:60px"><div class="wrap">{pricing_block(p, 'h1')}
  <div class="reveal" style="max-width:860px;margin:40px auto 0"><table class="compare"><thead><tr><th>Compare</th><th>Free</th><th>With credits</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
<section style="padding-top:20px"><div class="wrap"><div class="center reveal"><h2>Billing questions</h2></div>{faq(FAQ_PRICING).replace('the refund policy', f'<a class="inline-link" href="{L(p, "refunds/")}">the refund policy</a>')}</div></section>'''
    return page(p, 'Pricing: Free + Credit Packs from ₹499 | RemoveTheBG', 'Remove backgrounds free. Buy HD credits when you need them: 50 for ₹499 ($4.99), 500 for ₹2,999 ($29.99), 1,000 for ₹4,999 ($49.99). No subscription.', main, '', [APP_LD, faq_ld(FAQ_PRICING)])

def simple(p, h1, lead, inner, title, desc, scripts='', noindex=False, ld=None):
    main = f'''<section class="page-hero"><div class="wrap"><div class="crumbs"><a href="{L(p, '')}">Home</a> / {esc(h1)}</div><h1 style="font-size:clamp(34px,4.4vw,52px)">{esc(h1)}</h1>{f'<p class="lead">{esc(lead)}</p>' if lead else ''}</div></section>
<section style="padding-top:24px"><div class="wrap">{inner}</div></section>'''
    return page(p, title, desc, main, scripts, ld, noindex)

def help_page():
    p = 'help/'
    groups = [('Using the editor', [('How do I remove a background?', 'Drop a photo into the editor or press Choose images. The background is removed on your device in a few seconds.'), ('How do I put my product on white?', 'In the Background tab pick the white swatch, choose Square 1:1 and set product size to around 85%.'), ('Can I edit many photos at once?', 'Yes. Add several photos together; each appears as a thumbnail you can adjust. Download all as one ZIP. Free batches hold 5 photos; with credits a batch holds 100.'), ('How do I see the original?', 'Press and hold "Hold to see original" above the image.')]),
              ('Prompt Studio', [('What can I type?', 'Tap a one-tap scene, or type in English, Hindi or Hinglish. Surfaces: marble, wood, concrete, granite, terrazzo, tiles, linen, velvet, sand, grass, brick, paper. Props: podium, hexagon, cube, steps, pillar, tray or thali, slab, arch. Light: studio, soft morning, bright daylight, golden sunset, candle glow, cool blue hour, dramatic, neon. Shadows: leaves, window, blinds, jaali. Decor: spheres, pebbles, flower petals, diyas, confetti, green leaves, little blocks. Camera: front, angle, low, top view. Plus colours and themes like Diwali, Holi, wedding, Eid, rakhi, pooja, jewellery, perfume, food and shoes.'), ('Can I type in Hindi?', 'Yes. Words like lal, gulabi, sunehra, makhmal, lakdi, diya, phool, shaadi and Diwali work, in Roman letters or Devanagari.'), ('What if I make a spelling mistake?', 'The studio corrects small mistakes, such as marbel to marble or diwli to Diwali, and shows what it understood. A word it still does not know is crossed out; the scene uses the rest, and you can fine-tune with the menus.'), ('Does it change my product?', 'No. Your real cutout is placed into the 3D scene. Only the surroundings are generated.')]),
              ('Credits and billing', FAQ_PRICING[:6]),
              ('Privacy', [('Do you upload my photos?', 'No. Editing happens in your browser. We never receive your image pixels.'), ('Do you show ads or use cookies?', 'Free pages show Google ads, and we use Google Analytics to see how the site is used. Both use cookies. People with credits see no ads. The privacy policy explains how to opt out.')])]
    inner = ''.join(f'<h2 class="reveal" style="font-size:26px;margin-top:28px">{esc(g)}</h2>' + faq(items) for g, items in groups)
    inner += '<div class="ad-wrap" data-ad="banner"></div>'
    inner += f'<p class="center reveal" style="margin-top:40px">Still stuck? <a class="inline-link" href="{L(p, "contact/")}">Contact support</a>.</p>'
    return simple(p, 'Help center', 'Answers about the editor, Prompt Studio, plans and privacy.', inner, 'Help Center | RemoveTheBG', 'How to remove backgrounds, use Prompt Studio, manage your plan and keep photos private with RemoveTheBG.')

def account_page():
    p = 'account/'
    inner = f'''<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(270px,1fr));margin-top:0">
  <div class="card glass"><h3>How credits work</h3><p>No sign-up needed. When you buy a credit pack you get a credit code like <b>RTBG-7K2M-9XQ4</b>. Your credits work right away on the device you paid on.</p><p style="margin-top:14px">To use them on another phone or computer, open this page there and add your code. Lost the code? Enter the Razorpay payment ID from your payment SMS or email and we will find it.</p><div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:18px"><a class="btn btn-primary" href="{L(p, 'pricing/')}">Buy credits</a><a class="btn btn-ghost" href="{L(p, '#app')}">Open the editor</a></div></div>
  <div class="card glass"><h3>Your credits</h3>
    <dl class="kv"><dt>Credits</dt><dd id="crLeft">0</dd><dt>Valid until</dt><dd id="crExp">–</dd><dt>Download size</dt><dd id="crSize">1080 px</dd></dl>
  </div>
</div>'''
    js = '''<script>{const c=RTBG.credits(),e=RTBG.creditExpiry();document.getElementById('crLeft').textContent=c;document.getElementById('crExp').textContent=c&&e?new Date(e).toLocaleDateString():'–';document.getElementById('crSize').textContent=c?'Up to 4000 px':'1080 px';}</script>'''
    return simple(p, 'My credits', 'Your HD credits and credit codes on this device.', inner, 'My Credits | RemoveTheBG', 'See your RemoveTheBG credits, add a credit code, or find your credits from a payment ID.', js, noindex=True)

def guide_body(body):
    out = ''
    for h, parts in body:
        out += f'<h2>{esc(h)}</h2>'
        for part in parts:
            if isinstance(part, list):
                tag = 'ol' if h.lower().startswith(('step', 'how', 'shoot', 'make')) else 'ul'
                out += f'<{tag}>' + ''.join(f'<li>{esc(x)}</li>' for x in part) + f'</{tag}>'
            else:
                out += f'<p>{esc(part)}</p>'
    return out

def guides_index():
    p = 'guides/'
    cards = ''.join(f'<a class="mk glass reveal" href="{L(p, "guides/" + g["slug"] + "/")}"><h3>{esc(g["title"])}</h3><p>{esc(g["card"])}</p></a>' for g in GUIDES)
    inner = f'<div class="mk-grid" style="margin-top:0">{cards}</div><div class="ad-wrap" data-ad="banner"></div>'
    return simple(p, 'Guides', 'Short, practical guides for better product photos.', inner, 'Product Photo Guides | RemoveTheBG', 'Practical guides to product photos: removing backgrounds, white backgrounds for marketplaces, phone photography, sizes and formats.')

def guide_page(g):
    p = 'guides/' + g['slug'] + '/'
    others = ''.join(f'<a class="mk glass" href="{L(p, "guides/" + o["slug"] + "/")}"><h3>{esc(o["title"])}</h3><p>{esc(o["card"])}</p></a>' for o in GUIDES if o is not g)
    inner = f'''<div class="with-aside"><div class="prose reveal">{guide_body(g['body'])}
<p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, '#app')}" style="text-decoration:none;color:#fff">Open the free editor</a></p>
<div class="ad-wrap" data-ad="banner"></div></div>
<aside class="aside glass"><h3>Try it free</h3><p>Remove the background on your device, then put your product on white or in a 3D scene. No sign-up, no watermark.</p><a class="btn btn-primary" href="{L(p, '#app')}" style="width:100%">Start free</a></aside></div>
<div class="center" style="margin-top:56px"><h2 style="font-size:28px">More guides</h2></div><div class="mk-grid">{others}</div>'''
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": g['title'], "description": g['desc'], "datePublished": TODAY, "author": {"@type": "Organization", "name": "RemoveTheBG"}, "publisher": {"@type": "Organization", "name": "RemoveTheBG", "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/img/icon-512.png"}}, "mainEntityOfPage": DOMAIN + "/" + p}]
    return simple(p, g['title'], g['desc'], inner, g['title'] + ' | RemoveTheBG', g['desc'], '', ld=ld)

def admin_page():
    p = 'admin/'
    inner = '''<p class="note" id="adMsg" style="margin-bottom:16px"></p>
<form class="card glass" id="adLoginF" style="max-width:420px"><div id="adLogin" style="display:grid;gap:12px"><label class="lbl" for="adPw">Admin password</label><input type="password" id="adPw" autocomplete="current-password" required><button class="btn btn-primary">Open admin</button><p class="note">This is the ADMIN_PASSWORD you saved in Netlify.</p></div></form>
<div id="adMain" class="hidden">
  <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:18px"><select id="adDays" aria-label="Days"><option value="7">Last 7 days</option><option value="14" selected>Last 14 days</option><option value="30">Last 30 days</option><option value="60">Last 60 days</option></select><button class="btn btn-ghost btn-sm" id="adRefresh" type="button">Refresh</button><button class="btn btn-ghost btn-sm" id="adCsv" type="button">Download all codes (CSV)</button><button class="btn btn-ghost btn-sm" id="adOut" type="button">Log out</button></div>
  <div class="cards" id="adTotals" style="grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin-top:0"></div>
  <h2 class="sec">Every day</h2><div class="tbl"><table class="compare" id="adDaysT"></table></div>
  <div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
    <form class="card glass" id="adFindF" style="display:grid;gap:10px"><h3>Find a customer</h3><input type="text" id="adQ" placeholder="RTBG-XXXX-XXXX or pay_XXXX" required><button class="btn btn-primary">Find</button><div id="adFound"></div></form>
    <form class="card glass" id="adGiftF" style="display:grid;gap:10px"><h3>Give free credits</h3><label class="lbl" for="adCr">Credits</label><input type="number" id="adCr" min="1" max="5000" value="10" required><label class="lbl" for="adMo">Valid for</label><select id="adMo"><option value="1">1 month</option><option value="3">3 months</option><option value="6">6 months</option><option value="12">12 months</option></select><label class="lbl" for="adNote">Note (only you see it)</label><input type="text" id="adNote" maxlength="120" placeholder="e.g. refund for Priya"><button class="btn btn-primary">Create code</button><div id="adGift"></div></form>
  </div>
  <h2 class="sec">Credit codes (newest first)</h2><div class="tbl"><table class="compare" id="adCodes"></table></div>
</div>'''
    return simple(p, 'Admin', 'Sales, credit codes and daily counts. Only you can open this.', inner, 'Admin | RemoveTheBG', 'Admin.', f'<script src="{rootrel(p)}assets/js/admin.js"></script>', noindex=True)

def contact_page():
    p = 'contact/'
    inner = f'''<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(270px,1fr));margin-top:0">
  <div class="card glass"><h3>Email</h3><p>For help with the editor, Prompt Studio, credits, refunds or privacy.</p><a class="btn btn-primary" href="mailto:{EMAIL}" style="margin-top:18px">{EMAIL}</a></div>
  <div class="card glass"><h3>WhatsApp</h3><p>Quick questions, in English or Hindi.</p><a class="btn btn-primary" href="{WA}" rel="noopener" style="margin-top:18px">{PHONE}</a></div>
</div>
<div class="prose reveal" style="margin-top:32px"><p>We usually reply within one working day. Please don't send card numbers, UPI PINs or private photos. For a payment issue, include the email you used and the Razorpay payment ID.</p>
<p>{BIZ_FULL} · removethebg.com</p>
<p>Most answers are in the <a href="{L(p, 'help/')}">help center</a>.</p></div>'''
    return simple(p, 'Contact', 'Email or WhatsApp us. We usually reply within one working day.', inner, 'Contact Support | RemoveTheBG', 'Contact RemoveTheBG by email or WhatsApp about the editor, Prompt Studio, credits or privacy.')

def about_page():
    p = 'about/'
    inner = f'''<div class="prose reveal"><p>RemoveTheBG is a background remover and product photo studio that runs in your browser. We built it for people who sell online and need clean, consistent images without a studio, a designer or an upload to someone else's server.</p>
<h2>How it is different</h2><ul><li><strong>On-device AI.</strong> A compact 4.6 MB model removes backgrounds inside your browser, so your photos stay private.</li><li><strong>Prompt Studio.</strong> Describe a scene and your real product is placed in a live 3D set with real light and shadow, without a heavy AI download.</li><li><strong>Fair pricing.</strong> Free covers everyday use with no watermark. Credit packs from ₹5 (5¢) a photo add HD downloads and big batches, with no subscription.</li></ul>
<h2>Our principles</h2><p>Show the result before asking for money. Never redraw the customer's product. Keep photos on the customer's device.</p>
<h2>Photo credits</h2><p>Sample product photos on this site are from Unsplash, used under the Unsplash License: sneaker by Paul Gaudriault, perfume bottles by Fulvio Ciccolo.</p>
<p><a class="btn btn-primary" href="{L(p, '#app')}" style="text-decoration:none;color:#fff">Open the editor</a></p></div>'''
    return simple(p, 'About RemoveTheBG', 'Private, fast product photos for sellers everywhere.', inner, 'About | RemoveTheBG', 'RemoveTheBG removes image backgrounds on your device and builds 3D product scenes from a text prompt.')

EFFECTIVE = '8 December 2026'
LEGAL = {
'privacy': ('Privacy policy', f'''<p><strong>Effective {EFFECTIVE}.</strong> This policy explains what {BIZ_FULL} (removethebg.com) collects when you use the website.</p>
<h2>Your photos</h2><p>Background removal and Prompt Studio run inside your own browser. Your photos are not uploaded to our servers, and we never see them. They stay in your browser's memory and are cleared when you close the page.</p>
<h2>What we collect</h2><ul><li><strong>Website hosting.</strong> Our host, Netlify, keeps standard server logs (such as IP address, browser type and the pages requested) to run and protect the site.</li><li><strong>Files from other services.</strong> Fonts and some code libraries load from jsDelivr and cdnjs, which see your IP address when your browser fetches them.</li><li><strong>Things you send us.</strong> If you email or WhatsApp us, we receive your message and contact details and use them only to reply.</li><li><strong>Usage counts.</strong> We count page visits, background removals and downloads per day, without cookies and without storing your IP address or anything else that identifies you.</li><li><strong>On your device.</strong> Your credit codes, credit balance and currency choice are saved in your browser's local storage.</li></ul>
<h2>Payments and credits</h2><p>Payments are processed by Razorpay. We receive the payment ID, amount, status, and the email address and phone number you give Razorpay, and use them to deliver your credits and to help you with any problem. We never receive your card, UPI or bank details. We store each credit code with its balance, expiry date and the payment it came from. Your browser also saves your credit codes so your credits work on that device.</p>
<h2>Cookies and ads</h2><p>Free pages show ads from Google AdSense. People with credits do not see ads. Google and its partners may use cookies and similar technology to show ads based on your visits to this and other websites. You can turn off personalised ads at <a href=\"https://adssettings.google.com\">Google Ad Settings</a>, and read how Google uses this data at <a href=\"https://policies.google.com/technologies/partner-sites\">policies.google.com/technologies/partner-sites</a>. Visitors in the European Economic Area, the UK and Switzerland are asked for consent first. </p>
<h2>Analytics</h2><p>We use Google Analytics to understand how the site is used, such as which pages are visited, the type of device and the approximate country. It uses cookies. You can opt out with the <a href=\"https://tools.google.com/dlpage/gaoptout\">Google Analytics opt-out add-on</a>. We also count page visits, background removals and downloads ourselves, without cookies.</p>
<h2>Sharing</h2><p>We do not sell your personal data. We share it only with the service providers above, to run the website, or when the law requires it.</p>
<h2>Retention and your rights</h2><p>We keep messages and payment records only as long as needed to help you and to meet legal and tax requirements. You can ask us to see, correct or delete your personal data by writing to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Children</h2><p>The service is not intended for children under 18 without a parent or guardian.</p>
<h2>Grievances and contact</h2><p>For any privacy question or complaint, contact {OWNER} ({BIZ}) at <a href="mailto:{EMAIL}">{EMAIL}</a> or WhatsApp {PHONE}. We aim to respond within 7 days.</p>
<h2>Changes</h2><p>We will post any changes on this page with a new effective date.</p>'''),
'terms': ('Terms of service', f'''<p><strong>Effective {EFFECTIVE}.</strong> These terms apply to your use of removethebg.com, run by {BIZ_FULL}. By using the website you agree to them.</p>
<h2>Using the service</h2><p>You may use the editor and Prompt Studio for images you own or have permission to use, for lawful purposes. You are responsible for your images and for checking results before you publish them. Results depend on the photo, and we do not promise a perfect cutout every time. Do not use the service to break the law, infringe anyone's rights, or disrupt the website.</p>
<h2>Free use</h2><p>Background removal, Prompt Studio and standard downloads up to 1080 px are free, with no watermark. We may change free limits in future and will show them on the pricing page.</p>
<h2>Credits</h2><p>Credits are linked to a credit code that you receive after paying. Keep it private: anyone who has the code can use its credits. One credit gives one HD download: an editor image up to 4000 px or a Prompt Studio scene at 2048 px. Failed downloads do not use a credit, and packing images you have already downloaded into a ZIP does not use extra credits.</p>
<h2>Credit packs, prices and expiry</h2><p>Credit packs are one-time purchases at the same price worldwide: 50 credits for ₹499 or US$4.99, valid 1 month; 500 credits for ₹2,999 or US$29.99, valid 6 months; 1,000 credits for ₹4,999 or US$49.99, valid 12 months. Validity starts on the date of purchase and is shown at checkout. Unused credits expire at the end of that period. Packs do not renew automatically.</p>
<h2>Your content</h2><p>Your images remain yours. Because they are processed on your device, we do not receive, store or claim any rights to them.</p>
<h2>Availability and liability</h2><p>We work to keep the site running but it may sometimes change or be unavailable. To the extent the law allows, our total liability to you is limited to the amount you paid us in the 12 months before the claim. Nothing in these terms removes rights you have under Indian consumer law.</p>
<h2>Law</h2><p>These terms are governed by the laws of India.</p>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a> · WhatsApp {PHONE}</p>'''),
'refunds': ('Refund and cancellation policy', f'''<p><strong>Effective {EFFECTIVE}.</strong> This policy applies to credit packs bought on removethebg.com from {BIZ_FULL}.</p>
<h2>Try before you buy</h2><p>You can remove backgrounds, build Prompt Studio scenes and download standard-size images for free, so please check that the results suit your photos before buying credits.</p>
<h2>Refunds</h2><ul><li><strong>Charged but no credits:</strong> if your payment succeeded but credits were not added, write to us within 7 days and we will add the credits or refund you in full.</li><li><strong>Duplicate payment:</strong> refunded in full.</li><li><strong>Unused pack:</strong> if you have not used any credits from a pack, you can ask for a full refund within 7 days of purchase.</li><li><strong>Used credits:</strong> credits that have been used for downloads are not refundable.</li><li><strong>Expired credits:</strong> credits that expire unused are not refundable.</li></ul>
<h2>Cancellation</h2><p>Credit packs are one-time payments, not subscriptions, so there is nothing to cancel and you are never charged again automatically.</p>
<h2>How to ask for a refund</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or WhatsApp {PHONE} with your Razorpay payment ID (it is in the payment SMS or email from Razorpay). Please do not send card numbers or UPI PINs. Approved refunds go back to the original payment method, usually within 5 to 7 working days, depending on your bank.</p>'''),
'delivery': ('Delivery policy', f'''<p><strong>Effective {EFFECTIVE}.</strong> {BIZ_FULL} sells digital credits only. Nothing is shipped.</p>
<h2>How credits are delivered</h2><p>Right after a successful payment, your credit code is shown on screen and your credits are ready to use for HD downloads on that device. You can copy the code or send it to your own WhatsApp, and add it on the My credits page of any other device. Razorpay also sends you a payment receipt.</p>
<h2>If credits don't arrive</h2><p>If your credits do not appear within 30 minutes of a successful payment, contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> or WhatsApp {PHONE} with your payment ID and we will fix it, or refund you as described in the <a href="/refunds/">refund policy</a>.</p>'''),
}

def legal(slug, h1, title):
    h, body = LEGAL[slug]
    p = slug + '/'
    body = body.replace('href="/refunds/"', f'href="{L(p, "refunds/")}"')
    return simple(p, h, '', f'<div class="prose">{body}</div>', title, f'{h} for RemoveTheBG (removethebg.com).')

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
  <div class="ad-wrap" data-ad="banner"></div>
</div>
<aside class="aside glass"><h3>{esc(short)}</h3><p>Remove the background on your device, then export in the size you need. Free downloads up to 1080 px, no watermark. HD from ₹5 (5¢) a photo.</p><a class="btn btn-primary" href="{L(p, '#app')}" style="width:100%">Start free</a><p style="margin-top:16px"><a class="inline-link" href="{L(p, 'pricing/')}">See credit packs</a></p></aside></div>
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
write('contact/', contact_page()); write('admin/', admin_page()); write('guides/', guides_index())
write('about/', about_page())
for g in GUIDES: write('guides/' + g['slug'] + '/', guide_page(g))
write('privacy/', legal('privacy', 'Privacy policy', 'Privacy Policy | RemoveTheBG'))
write('terms/', legal('terms', 'Terms of service', 'Terms of Service | RemoveTheBG'))
write('refunds/', legal('refunds', 'Refund policy', 'Refund Policy | RemoveTheBG'))
write('delivery/', legal('delivery', 'Delivery policy', 'Delivery Policy | RemoveTheBG'))
for s, short, t in USE_CASES: write(s + '/', use_case(s, short, t))
write('404.html', notfound())
pages = ['', 'pricing/', 'help/', 'guides/', 'about/', 'contact/', 'privacy/', 'terms/', 'refunds/', 'delivery/'] + ['guides/' + g['slug'] + '/' for g in GUIDES] + [s + '/' for s, _, _ in USE_CASES]
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMAIN}/{p}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in pages) + '</urlset>\n')
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /account/\nDisallow: /admin/\nSitemap: {DOMAIN}/sitemap.xml\n')
open(OUT + '/_redirects', 'w').write('/api/*  /.netlify/functions/:splat  200!\n/pricing.html  /pricing/  301\n/help.html  /help/  301\n/about.html  /about/  301\n/contact.html  /contact/  301\n/privacy.html  /privacy/  301\n/terms.html  /terms/  301\n/refunds.html  /refunds/  301\n/shipping/  /delivery/  301\n/account.html  /account/  301\n/subscriptions.html  /pricing/  301\n/api.html  /contact/  301\n')
open(OUT + '/ads.txt', 'w').write('google.com, ' + ADS_CLIENT.replace('ca-', '') + ', DIRECT, f08c47fec0942fa0\n')
open(OUT + '/google41285e326e833fb2.html', 'w').write('google-site-verification: google41285e326e833fb2.html')
SW = '''const C = 'rtbg-v1';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== C).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/api/') || u.pathname.startsWith('/admin') || u.pathname.startsWith('/.netlify/')) return;
  if (u.pathname.startsWith('/assets/')) { e.respondWith(caches.open(C).then(c => c.match(r).then(m => m || fetch(r).then(res => { if (res.ok) c.put(r, res.clone()); return res; })))); return; }
  if (r.mode === 'navigate') e.respondWith(fetch(r).then(res => { const cl = res.clone(); caches.open(C).then(c => c.put(r, cl)); return res; }).catch(() => caches.match(r).then(m => m || caches.match('/'))));
});
'''
open(OUT + '/sw.js', 'w').write(SW)
open(OUT + '/_headers', 'w').write('/sw.js\n  Cache-Control: no-cache\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/models/*\n  Content-Type: application/octet-stream\n/*.wasm\n  Content-Type: application/wasm\n')
print('built', MODE, OUT)
