#!/usr/bin/env python3
"""Builds the RemoveTheBG site. Usage: python3 build.py <out_dir> <prod|preview>
prod: clean absolute URLs (/pricing/). preview: relative links to index.html files (for local/artifact preview)."""
import sys, os, re, json, shutil, html
SRC = os.path.dirname(os.path.abspath(__file__)) + '/src'
CONTENT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'content.json')))
OUT, MODE = sys.argv[1], sys.argv[2]
DOMAIN = 'https://removethebg.com'
TODAY = '2026-12-09'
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
from guides_more import MORE_GUIDES
from guides_more2 import MORE_GUIDES2
from seo_batch6 import PLATFORMS3, HUB3, PRODUCTS3, MORE_GUIDES3
GUIDES = GUIDES + MORE_GUIDES + MORE_GUIDES2 + MORE_GUIDES3
from usecase_more import MORE, CHECKED
from seo_platforms import PLATFORMS, EXISTING, HUB, CHECKED as PCHECKED
from seo_products import PRODUCTS
from seo_platforms2 import PLATFORMS2, HUB2
from seo_products2 import PRODUCTS2
from seo_combos import COMBOS
PLATFORMS = PLATFORMS + PLATFORMS2 + PLATFORMS3
HUB = HUB + HUB2 + HUB3
PRODUCTS = PRODUCTS + PRODUCTS2 + PRODUCTS3
from seo_more import TOOLS, COMPARE, OURS, OURS_ROW
from free_tools import FREE_TOOLS, PRESETS, AMZ_SRC, AMZ_CHECKED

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
  ('perfume-product-photo-editor', 'Perfume and beauty', 'Perfume and Skincare Product Photo Editor'),
  ('profile-picture-background-remover', 'Profile pictures', 'Profile Picture Background Remover'),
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
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "RemoveTheBG", "url": DOMAIN, "logo": DOMAIN + "/assets/img/icon-512.png"}]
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
<meta name="description" content="{esc(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="RemoveTheBG">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{r}assets/img/icon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/inter-tight@5.3.1/index.css" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource-variable/inter-tight@5.3.1/index.css"></noscript>
<link rel="stylesheet" href="{r}assets/css/site.css">
<link rel="stylesheet" href="{r}assets/css/theme.css">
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
      <details><summary>Use cases</summary><div class="menu">{uc}</div></details>
      <a href="{L(path, 'free-tools/')}">Free tools</a>
      <a href="{L(path, 'pricing/')}">Pricing</a>
      <a href="{L(path, 'guides/')}">Guides</a>
      <a href="{L(path, 'help/')}">Help</a>
    </nav>
    <div class="head-right">
      <span class="plan-pill" data-credit-pill>0 credits</span>
      <a class="btn btn-ghost btn-sm" href="{L(path, 'account/')}">My credits</a>
      <a class="btn btn-primary btn-sm" href="{L(path, 'pricing/')}">Buy credits</a>
      <button class="burger" aria-label="Menu" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    </div>
  </div>
</header>
'''

def footer(path, scripts=''):
    r = rootrel(path)
    tools = ''.join(f'<a href="{L(path, s + "/")}">{esc(lbl)}</a>' for s, lbl, _ in USE_CASES[:6])
    more = ''.join(f'<a href="{L(path, s + "/")}">{esc(lbl)}</a>' for s, lbl, _ in USE_CASES[6:])
    return f'''<footer class="site-foot">
  <div class="wrap">
    <div class="foot">
      <div><a class="logo" href="{L(path, '')}"><span class="logo-mark checker"></span><span>removethe<b>bg</b></span></a><p style="margin-top:12px;max-width:280px">Clean background removal for product photos. Pay per photo, no subscription, no account.</p><p style="margin-top:12px;overflow-wrap:anywhere"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{WA}" rel="noopener">WhatsApp {PHONE}</a></p></div>
      <div><h4>Use cases</h4>{tools}</div>
      <div><h4>More</h4>{more}</div>
      <div><h4>Product</h4><a href="{L(path, '#app')}">Editor</a><a href="{L(path, 'pricing/')}">Pricing</a><a href="{L(path, 'help/')}">Help</a><a href="{L(path, 'account/')}">My credits</a><a href="{L(path, 'guides/')}">Guides</a><a href="{L(path, 'image-requirements/')}">Image requirements</a><a href="{L(path, 'product-photos/')}">Product photo tips</a><a href="{L(path, 'tools/')}">Sizes and backgrounds</a><a href="{L(path, 'compare/')}">Compare</a><a href="{L(path, 'free-tools/')}">Free tools</a><a href="{L(path, 'free-tools/amazon-image-checker/')}">Amazon image checker</a><a href="{L(path, 'help/')}" class="install-btn">Install the app</a></div>
      <div><h4>Company</h4><a href="{L(path, 'about/')}">About</a><a href="{L(path, 'contact/')}">Contact</a><a href="{L(path, 'privacy/')}">Privacy</a><a href="{L(path, 'terms/')}">Terms</a><a href="{L(path, 'refunds/')}">Refunds</a><a href="{L(path, 'delivery/')}">Delivery</a></div>
    </div>
    <div class="copy"><span>© <span data-year>2026</span> {BIZ} · India</span><span>Secure processing · photos are not kept</span></div>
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

PACKS = [('p5', 5, '1 month', 'To try it on a few photos', ''), ('p50', 50, '1 month', 'For a few listings', ''), ('p500', 500, '6 months', 'For sellers who list every week', 'Most popular'), ('p1000', 1000, '12 months', 'For big catalogs and agencies', 'Best value')]
PACK_INR = {'p5': 99, 'p50': 499, 'p500': 2999, 'p1000': 4999}

def pricing_block(path, h='h2'):
    cards = ''
    for pid, n, valid, desc, badge in PACKS:
        hot = ' hot' if badge == 'Most popular' else ''
        b = f'<span class="badge">{badge}</span>' if badge else ''
        inr = PACK_INR[pid]
        cards += f'''
  <div class="plan glass{hot} reveal">{b}
    <h3>{n:,} photos</h3><p class="desc">{desc}</p>
    <div class="amt">₹{inr:,}</div><div class="per">₹{inr / n:.2f} per photo</div>
    <ul><li>{n:,} background removals</li><li>Downloads up to 4000 px, PNG or JPG</li><li>Batches of up to 100 + ZIP</li><li>Unlimited colours, sizes and touch-ups</li><li>No ads, no watermark</li><li>Valid for {valid}</li></ul>
    <a class="btn {'btn-primary' if hot else 'btn-ghost'}" href="#" data-checkout="{pid}">Buy {n:,} credits</a>
  </div>'''
    return f'''<div class="center reveal">
  <div class="kicker">Pricing</div>
  <{h}>Pay per photo. No subscription.</{h}>
  <p class="lead">1 credit = 1 photo with its background removed. Everything after that, such as colours, sizes, touch-ups and downloads, is included.</p>
</div>
<div class="plans plans4">{cards}
</div>
<p class="pay center reveal">Prices are in Indian rupees (₹). Paying from another country with a foreign card? At checkout you can choose to pay in your own currency; the exact amount is shown before you pay. One-time payment through Razorpay: cards, UPI or net banking. No auto-renew, no account. Want to see the quality first? Open the free sample in the editor.</p>
<p class="pay center reveal"><strong>No login needed.</strong> After you pay you get a credit code. Credits work at once on your device; save the code (copy it or send it to your WhatsApp) to use them on another phone or computer. Lost it? Enter your Razorpay payment ID on the My credits page and your credits come back.</p>'''

FAQ_HOME = [
  ('How much does it cost?', 'Each photo costs 1 credit. Packs start at ₹99 for 5 photos, and the biggest pack works out to ₹5 a photo. There is no subscription, and everything after the cutout (colours, sizes, touch-ups, downloads) is included.'),
  ('Can I try it first?', 'Yes. Use the free sample in the editor to see a real result before you buy anything.'),
  ('Are my photos kept?', 'No. Your photo is sent over a secure connection to be processed and the result comes straight back. We do not store your photos, and the processing service deletes its temporary copies automatically.'),
  ('Which photos work best?', 'A sharp photo where the product stands out from the background. Glass, very fine hair and thin chains can leave rough edges, so check the result before you publish it. The Erase and Restore brushes let you fix small areas.'),
  ('Will images meet marketplace rules?', 'Presets give you pure white backgrounds, centred products and common sizes. Marketplace rules change, so check your seller dashboard before uploading in bulk.'),
  ('Does it work on my phone?', 'Yes, in current versions of Chrome, Safari, Edge and Firefox. Nothing to install.'),
]
def faq(items): return '<div class="faq">' + ''.join(f'<details class="glass reveal"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items) + '</div>'

def faq_ld(items): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

APP_LD = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "RemoveTheBG", "applicationCategory": "MultimediaApplication", "operatingSystem": "Web browser",
  "offers": [{"@type": "Offer", "name": "5 credits", "price": "99", "priceCurrency": "INR"}, {"@type": "Offer", "name": "50 credits", "price": "499", "priceCurrency": "INR"}, {"@type": "Offer", "name": "500 credits", "price": "2999", "priceCurrency": "INR"}, {"@type": "Offer", "name": "1000 credits", "price": "4999", "priceCurrency": "INR"}]}

def app_section(path):
    return f'''<section id="app" style="padding-top:40px">
<div class="wrap">
  <div class="center">
    <div class="kicker">Editor</div>
    <h2>Remove the background. Finish the shot.</h2>
    <p class="lead">Clean cutouts on a colour of your choice, in the size your store needs. 1 credit per photo; everything after that is included.</p>
  </div>
  <div class="app">
    <aside class="side glass">
      <label class="drop-in small" id="appDrop" tabindex="0" for="appFile">
        <span class="drop-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg></span>
        <span class="drop-t"><strong>Add photos</strong><span>Drop, paste or choose · JPG, PNG, WebP</span></span>
        <input type="file" id="appFile" accept="image/*" multiple hidden>
      </label>
      <div class="strip hidden" id="strip" aria-label="Your photos"></div>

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

      <div style="display:grid;gap:10px">
        <span class="lbl">Download</span>
        <div class="grid2"><select id="format" aria-label="File format"><option value="png">PNG</option><option value="jpg">JPG</option></select><button class="btn btn-primary" id="dlBtn" type="button">Download</button></div>
        <button class="btn btn-ghost hidden" id="zipBtn" type="button">Download all as ZIP</button>
        <p class="note" id="creditNote">1 credit per photo, up to 4000 px. Batches of up to 100.</p>
      </div>
    </aside>
    <div class="canvas-wrap checker" id="stageWrap">
      <canvas id="cleanCanvas" class="hidden" aria-label="Edited image"></canvas>
      <div class="empty" id="empty"><strong>Add a product photo</strong>Each photo uses 1 credit. Not sure yet? See a real result first:<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:14px"><button class="ex" id="samplePhoto" type="button">Free sample</button><a class="ex" href="{L(path, 'pricing/')}">See credit packs</a></div></div>
      <div class="toolbar"><button class="btn btn-ghost btn-sm" id="peekBtn" type="button" style="background:rgba(255,255,255,.92)">Hold to see original</button></div>
      <div class="status" id="appStatus" style="opacity:0"></div>
    </div>
  </div>
  <div class="after-dl glass hidden" id="afterDl"><div class="after-row"><div><strong>Saved ✓</strong><span>Like the result? Tell a friend who sells online.</span></div><div class="after-btns"><button class="btn btn-ghost btn-sm" id="shareFile" type="button" hidden>Share photo</button><a class="btn btn-primary btn-sm" id="shareWa" href="https://wa.me/" target="_blank" rel="noopener">Share on WhatsApp</a></div></div><div data-ad="after"></div></div>
  <div class="ad-wrap" data-ad="banner"></div>
</div>
</section>'''

def results_html(r):
    items = [('p-watch', 'Watch'), ('p-handbag', 'Leather handbag'), ('p-backpack', 'Backpack')]
    return ''.join(f'<figure class="result reveal"><div class="result-img checker"><img class="cut" src="{r}assets/img/{k}-cut.webp?v=3" alt="{esc(t)}, background removed" loading="lazy"><img class="orig" src="{r}assets/img/{k}-orig.webp?v=3" alt="{esc(t)}, original photo" loading="lazy"></div><figcaption>{esc(t)}</figcaption></figure>' for k, t in items)

def home():
    p = ''
    r = rootrel(p)
    cases = ''.join(f'<a class="mk glass reveal" href="{L(p, s + "/")}"><h3>{esc(lbl)}</h3><p>{esc(UC[s]["card"])}</p></a>' for s, lbl, t in USE_CASES[:8])
    main = f'''<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow"><i></i>Made for online sellers</span>
      <h1><span class="grad">Product photos that sell,</span> cut out in seconds.</h1>
      <p class="sub">Remove the background from product photos and put them on white, a colour or transparent, in the exact size every marketplace asks for. Pay per photo. No subscription, no watermark.</p>
      <div class="drop"><label class="drop-in" id="heroDrop" for="heroFile">
        <span class="drop-ic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg></span>
        <span class="drop-t"><strong>Drop a product photo, or tap to choose</strong><span>JPG, PNG or WebP · 1 credit per photo</span></span>
        <span class="drop-a"><span class="btn btn-primary">Upload photo</span></span>
        <input type="file" id="heroFile" accept="image/*" multiple hidden>
      </label></div>
      <div class="try"><span>Free sample, no credit needed:</span>
        <button type="button" data-sample="headphones" aria-label="Try the headphones sample"><img src="{r}assets/img/t-headphones.webp?v=4" alt="" width="52" height="52"></button>
        <button type="button" data-sample="watch" aria-label="Try the watch sample"><img src="{r}assets/img/t-watch.webp?v=4" alt="" width="52" height="52"></button>
        <button type="button" data-sample="handbag" aria-label="Try the leather handbag sample"><img src="{r}assets/img/t-handbag.webp?v=4" alt="" width="52" height="52"></button>
      </div>
      <div class="trust"><span>3 photos free</span><span>No subscription</span><span>No account</span><span>No watermark</span><span>Photos are not kept</span></div>
    </div>
    <div class="stage" id="stage">
      <div class="ba-slider" id="baSlider" style="--p:50%">
        <div class="ba-layer checker"><img src="{r}assets/img/home-cut.webp?v=3" alt="Headphones with the background removed" width="1000" height="1000" fetchpriority="high"></div>
        <div class="ba-layer ba-before"><img src="{r}assets/img/home-orig.webp?v=3" alt="Original headphones photo on a wooden table" width="1000" height="1000"></div>
        <span class="ba-tag l">Before</span><span class="ba-tag r">After</span>
        <div class="ba-handle"><i>&#8596;</i></div>
        <input type="range" min="0" max="100" value="50" id="baRange" aria-label="Drag to compare the original photo with the cutout">
      </div>
      <span class="fchip c1">Sharp edges</span><span class="fchip c2">Soft shadow</span>
      <p class="ba-hint">Drag to compare</p>
    </div>
  </div>
</section>
<section class="why-strip" style="padding:8px 0 40px">
  <div class="wrap"><div class="why"><div class="card glass reveal"><h3>3 free photos in full size</h3><p>Up to 4000 px with no watermark. Not a small blurry preview.</p></div><div class="card glass reveal"><h3>No subscription</h3><p>Pay once for a pack of photos. Nothing renews by itself.</p></div><div class="card glass reveal"><h3>No account to buy</h3><p>No sign-up and no password. You get a credit code you can use on any device.</p></div><div class="card glass reveal"><h3>Made for sellers</h3><p>Pure white, square sizes and soft shadows for Amazon, Etsy and Shopify listings.</p></div></div></div>
</section>
{app_section(p)}
<section style="padding-top:20px">
  <div class="wrap">
    <div class="center reveal"><div class="kicker">Results</div><h2>Product photos, cut out</h2><p class="lead">These sample photos were run through the same cutout you get in the editor. Hover or tap to see the original.</p></div>
    <div class="results">{results_html(r)}</div>
  </div>
</section>
<section style="padding-top:20px">
  <div class="wrap">
    <div class="center reveal"><div class="kicker">How it works</div><h2>Three steps</h2></div>
    <div class="steps">
      <div class="card glass reveal"><h3>Add your photo</h3><p>Drop one photo or a whole batch. The background is removed in a few seconds.</p></div>
      <div class="card glass reveal"><h3>Pick the look</h3><p>Transparent, pure white or a brand colour, in the right size. Fix small spots with the brushes.</p></div>
      <div class="card glass reveal"><h3>Download</h3><p>PNG or JPG up to 4000 px, or everything at once as a ZIP.</p></div>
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
      <div class="card glass reveal"><div class="ic">◐</div><h3>Clean cutouts</h3><p>Product edges, hair and fur separated cleanly, at your photo's own resolution.</p></div>
      <div class="card glass reveal"><div class="ic">▦</div><h3>Batch + ZIP</h3><p>Process up to 100 photos with one setting and download them together.</p></div>
      <div class="card glass reveal"><div class="ic">◍</div><h3>Soft shadows</h3><p>Ground the product so it looks photographed, not pasted.</p></div>
      <div class="card glass reveal"><div class="ic">⬚</div><h3>Smart sizing</h3><p>Square, 4:5, 9:16 and 16:9 with the product centred and scaled to fill.</p></div>
      <div class="card glass reveal"><div class="ic">✎</div><h3>Touch-up brushes</h3><p>Erase leftovers or restore missing parts with Undo, before you download.</p></div>
      <div class="card glass reveal"><div class="ic">⇩</div><h3>No watermark</h3><p>Every download is clean, up to 4000 px, with no extra charge.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="split glass reveal">
      <div><div class="kicker" style="color:var(--green)">Your photos stay yours</div><h2>Processed securely, never kept</h2>
        <p class="lead">Your photo travels over an encrypted connection, is processed and comes straight back. We do not store it, and the processing service deletes its temporary copies automatically.</p>
        <ul class="checks"><li>No account or password needed</li><li>Nothing is posted or shared</li><li>Pay once, no subscription</li></ul></div>
      <div class="still checker" style="border-radius:24px;overflow:hidden;aspect-ratio:3/2"><img src="{r}assets/img/p-mug-cut.webp?v=3" alt="Coffee mug cut out on a transparent background" loading="lazy" style="width:100%;height:100%;object-fit:contain"></div>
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
  <div class="wrap"><div class="cta glass reveal"><h2>Your next product photo is seconds away</h2><p class="lead" style="margin:0 auto 26px">No account. No subscription. No watermark.</p><a class="btn btn-primary btn-lg" href="#app">Free sample</a></div></div>
</section>'''
    scripts = f'''<script src="{r}assets/js/app.js"></script>
<script src="{r}assets/js/slider.js" defer></script>
<script src="{r}assets/js/handoff.js" defer></script>
<script>(function(){{var f=document.getElementById('heroFile'),d=document.getElementById('heroDrop');
f.addEventListener('change',function(e){{RTBG.addFiles(e.target.files);e.target.value='';}});
['dragenter','dragover'].forEach(function(t){{d.addEventListener(t,function(e){{e.preventDefault();d.classList.add('drag');}});}});
['dragleave','drop'].forEach(function(t){{d.addEventListener(t,function(e){{e.preventDefault();d.classList.remove('drag');}});}});
d.addEventListener('drop',function(e){{RTBG.addFiles(e.dataTransfer.files);}});}})();</script>'''
    return page(p, 'Remove Background from Image, HD Product Photos | RemoveTheBG',
                'Clean background removal for product photos. Add a photo, get a sharp cutout on white, a colour or transparent, up to 4000 px. Pay per photo, no subscription.',
                main, scripts, [{"@context": "https://schema.org", "@type": "WebSite", "name": "RemoveTheBG", "url": DOMAIN}, APP_LD, faq_ld(FAQ_HOME)])

FAQ_PRICING = [
  ('What is a credit?', 'One credit removes the background from one photo. Changing the background colour, size or shadow, using the brushes and downloading as many times as you like cost nothing extra. If a photo cannot be processed, the credit is given back.'),
  ('Do credits expire?', 'Yes. 5 and 50 credits are valid for 1 month, 500 credits for 6 months and 1,000 credits for 12 months from the day you buy. The expiry date is shown after you pay and on the My credits page.'),
  ('How do I use my credits on another phone?', 'After you pay you get a credit code like RTBG-7K2M-9XQ4. Your credits work right away on that device. To use them on another phone or computer, open My credits there and enter the code. Keep the code private: anyone with it can use your credits.'),
  ('Is this a subscription?', 'No. Each pack is a one-time payment and never renews on its own. Buy another pack when you need more.'),
  ('Which payment methods do you take?', 'Secure Razorpay checkout: cards, UPI, net banking and wallets. Prices are in Indian rupees. If you pay with a card from another country you can choose to pay in your own currency at checkout.'),
  ('Is there a refund?', 'See the refund policy for unused credits and duplicate charges.'),
]
def pricing():
    p = 'pricing/'
    inr = PACK_INR
    rows = ''.join(f'<tr><td>{n:,} photos</td><td>₹{inr[pid]:,}</td><td>₹{inr[pid] / n:.2f}</td><td>{valid}</td></tr>' for pid, n, valid, d, b in PACKS)
    main = f'''<section class="page-hero" style="padding-bottom:60px"><div class="wrap">{pricing_block(p, 'h1')}
  <div class="reveal" style="max-width:860px;margin:40px auto 0"><table class="compare"><thead><tr><th>Pack</th><th>Price</th><th>Per photo</th><th>Valid for</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
<section style="padding-top:20px"><div class="wrap"><div class="center reveal"><h2>Billing questions</h2></div>{faq(FAQ_PRICING).replace('the refund policy', f'<a class="inline-link" href="{L(p, "refunds/")}">the refund policy</a>')}</div></section>'''
    return page(p, 'Pricing: Pay Per Photo from ₹99 | RemoveTheBG', 'Pay per photo, no subscription: 5 photos for ₹99, 50 photos for ₹499, 500 for ₹2,999, 1,000 for ₹4,999. Downloads up to 4000 px, no watermark.', main, '', [APP_LD, faq_ld(FAQ_PRICING)])

def simple(p, h1, lead, inner, title, desc, scripts='', noindex=False, ld=None):
    main = f'''<section class="page-hero"><div class="wrap"><div class="crumbs"><a href="{L(p, '')}">Home</a> / {esc(h1)}</div><h1 style="font-size:clamp(34px,4.4vw,52px)">{esc(h1)}</h1>{f'<p class="lead">{esc(lead)}</p>' if lead else ''}</div></section>
<section style="padding-top:24px"><div class="wrap">{inner}</div></section>'''
    return page(p, title, desc, main, scripts, ld, noindex)

def help_page():
    p = 'help/'
    groups = [('Using the editor', [('How do I remove a background?', 'Drop a photo into the editor or press Add photos. The background is removed in a few seconds and uses 1 credit.'), ('Can I see a result before I buy?', 'Yes. Open the free sample in the editor to see a real cutout first.'), ('How do I put my product on white?', 'In the editor pick the white swatch, choose Square 1:1 and set product size to around 85%.'), ('Can I edit many photos at once?', 'Yes. Add up to 100 photos together; each uses 1 credit and appears as a thumbnail you can adjust. Download all as one ZIP.'), ('How do I fix small mistakes?', 'Under Touch up, use Erase to remove leftover background and Restore to bring back parts that were cut away. Undo reverses your last strokes. This is free.'), ('How do I see the original?', 'Press and hold Hold to see original above the image.')]),
              ('Credits and billing', FAQ_PRICING[:5]),
              ('Privacy', [('Do you keep my photos?', 'No. Your photo is sent over a secure connection to be processed and the result comes straight back. We do not store it, and the processing service deletes its temporary copies automatically.'), ('Do you show ads or use cookies?', 'Pages show Google ads to visitors without credits, and we use Google Analytics to see how the site is used. Both use cookies. People with credits see no ads. The privacy policy explains how to opt out.')])]
    inner = ''.join(f'<h2 class="reveal" style="font-size:26px;margin-top:28px">{esc(g)}</h2>' + faq(items) for g, items in groups)
    inner += '<div class="ad-wrap" data-ad="banner"></div>'
    inner += f'<p class="center reveal" style="margin-top:40px">Still stuck? <a class="inline-link" href="{L(p, "contact/")}">Contact support</a>.</p>'
    return simple(p, 'Help center', 'Answers about the editor, credits and privacy.', inner, 'Help Center | RemoveTheBG', 'How to remove backgrounds, buy and use credits and keep photos private with RemoveTheBG.')

def account_page():
    p = 'account/'
    inner = f'''<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(270px,1fr));margin-top:0">
  <div class="card glass"><h3>How credits work</h3><p>No sign-up needed. When you buy a credit pack you get a credit code like <b>RTBG-7K2M-9XQ4</b>. Your credits work right away on the device you paid on.</p><p style="margin-top:14px">To use them on another phone or computer, open this page there and add your code. Lost the code? Enter the Razorpay payment ID from your payment SMS or email and we will find it.</p><div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:18px"><a class="btn btn-primary" href="{L(p, 'pricing/')}">Buy credits</a><a class="btn btn-ghost" href="{L(p, '#app')}">Open the editor</a></div></div>
  <div class="card glass"><h3>Your credits</h3>
    <dl class="kv"><dt>Credits</dt><dd id="crLeft">0</dd><dt>Valid until</dt><dd id="crExp">–</dd><dt>Download size</dt><dd id="crSize">Up to 4000 px</dd></dl>
  </div>
</div>'''
    js = '''<script>{const c=RTBG.credits(),e=RTBG.creditExpiry();document.getElementById('crLeft').textContent=c;document.getElementById('crExp').textContent=c&&e?new Date(e).toLocaleDateString():'–';}</script>'''
    return simple(p, 'My credits', 'Your credits and credit codes on this device.', inner, 'My Credits | RemoveTheBG', 'See your RemoveTheBG credits, add a credit code, or find your credits from a payment ID.', js, noindex=True)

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
    hubs = f'<a class="mk glass reveal" href="{L(p, "image-requirements/")}"><h3>Image requirements by marketplace</h3><p>Background, size and shape rules for Walmart, eBay, Google, TikTok Shop and more.</p></a><a class="mk glass reveal" href="{L(p, "product-photos/")}"><h3>Product photo tips by product type</h3><p>Jewelry, shoes, clothing, glass, electronics, furniture and more.</p></a>'
    inner = f'<div class="mk-grid" style="margin-top:0">{hubs}{cards}</div><div class="ad-wrap" data-ad="banner"></div>'
    return simple(p, 'Guides', 'Short, practical guides for better product photos.', inner, 'Product Photo Guides | RemoveTheBG', 'Practical guides to product photos: removing backgrounds, white backgrounds for marketplaces, phone photography, sizes and formats.')

def guide_page(g):
    p = 'guides/' + g['slug'] + '/'
    i0 = GUIDES.index(g); near = [GUIDES[(i0 + k) % len(GUIDES)] for k in range(1, 7)]
    others = ''.join(f'<a class="mk glass" href="{L(p, "guides/" + o["slug"] + "/")}"><h3>{esc(o["title"])}</h3><p>{esc(o["card"])}</p></a>' for o in near)
    upd = g.get('updated', '2026-12-09')
    import datetime as _dt
    upd_txt = _dt.date.fromisoformat(upd).strftime('%-d %B %Y')
    tool = g.get('tool')
    tool_html = f'<p>Ready to make one? Use the <a href="{L(p, tool[0] + "/")}">{esc(tool[1])}</a>.</p>' if tool else ''
    inner = f'''<div class="with-aside"><div class="prose reveal"><p class="note">By the RemoveTheBG team · Updated {upd_txt}</p>{guide_body(g['body'])}{tool_html}
<p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, '#app')}">Open the editor</a></p>
<div class="ad-wrap" data-ad="banner"></div></div>
<aside class="aside glass"><h3>Free sample</h3><p>See a real cutout first, then remove the background from your own photos. 1 credit per photo, no watermark, no subscription.</p><a class="btn btn-primary" href="{L(p, '#app')}" style="width:100%">Open the editor</a></aside></div>
<div class="center" style="margin-top:56px"><h2 style="font-size:28px">More guides</h2></div><div class="mk-grid">{others}</div>'''
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": g['title'], "description": g['desc'], "datePublished": TODAY, "dateModified": upd, "author": {"@type": "Organization", "name": "RemoveTheBG"}, "publisher": {"@type": "Organization", "name": "RemoveTheBG", "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/img/icon-512.png"}}, "mainEntityOfPage": DOMAIN + "/" + p}]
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
  <div class="card glass"><h3>Email</h3><p>For help with the editor, credits, refunds or privacy.</p><a class="btn btn-primary" href="mailto:{EMAIL}" style="margin-top:18px">{EMAIL}</a></div>
  <div class="card glass"><h3>WhatsApp</h3><p>Quick questions, in English.</p><a class="btn btn-primary" href="{WA}" rel="noopener" style="margin-top:18px">{PHONE}</a></div>
</div>
<div class="prose reveal" style="margin-top:32px"><p>We usually reply within one working day. Please don't send card numbers, UPI PINs or private photos. For a payment issue, include the email you used and the Razorpay payment ID.</p>
<p>{BIZ_FULL} · removethebg.com</p>
<p>Most answers are in the <a href="{L(p, 'help/')}">help center</a>.</p></div>'''
    return simple(p, 'Contact', 'Email or WhatsApp us. We usually reply within one working day.', inner, 'Contact Support | RemoveTheBG', 'Contact RemoveTheBG by email or WhatsApp about the editor, credits or privacy.')

def about_page():
    p = 'about/'
    inner = f'''<div class="prose reveal"><p>RemoveTheBG is a background remover for product photos. We built it for people who sell online and need clean, consistent images without a studio or a designer.</p>
<h2>How it is different</h2><ul><li><strong>Clean cutouts.</strong> Sharp edges and no halo, at your photo's own resolution, with brushes to fix small spots.</li><li><strong>Ready for marketplaces.</strong> Pure white, a brand colour or transparent, in the sizes stores and social feeds ask for.</li><li><strong>Fair pricing.</strong> Pay per photo from ₹5. No subscription, no account, no watermark.</li></ul>
<h2>Our principles</h2><p>Never redraw the customer's product. Never keep the customer's photos. Charge only for work that is delivered: if a photo cannot be processed, the credit is given back.</p>
<h2>Photo credits</h2><p>Sample product photos on this site are from Unsplash, used under the Unsplash License, with thanks to the photographers who shared them. The headphones, watch, handbag, cream jar, mug, T-shirt, backpack, ring, phone case and lamp photos were made with AI.</p>
<p><a class="btn btn-primary" href="{L(p, '#app')}">Open the editor</a></p></div>'''
    return simple(p, 'About RemoveTheBG', 'Clean product photos for sellers everywhere.', inner, 'About | RemoveTheBG', 'RemoveTheBG removes image backgrounds from product photos: sharp cutouts on white, a colour or transparent, up to 4000 px, pay per photo.')

EFFECTIVE = '8 December 2026'
LEGAL = {
'privacy': ('Privacy policy', f'''<p><strong>Effective {EFFECTIVE}.</strong> This policy explains what {BIZ_FULL} (removethebg.com) collects when you use the website.</p>
<h2>Your photos</h2><p>To remove a background, your photo is sent over an encrypted connection to our server and on to a cutout service that works for us, and the finished cutout comes straight back to your browser. We do not store your photos or the cutouts, and the service deletes its temporary copies automatically shortly afterwards. We do not use your photos to train models, and we do not share them with anyone else. If the cutout service is unavailable, your photo is processed inside your own browser instead and is not uploaded. Editing after that (colours, sizes, brushes) always happens in your browser.</p>
<h2>What we collect</h2><ul><li><strong>Website hosting.</strong> Our host, Netlify, keeps standard server logs (such as IP address, browser type and the pages requested) to run and protect the site.</li><li><strong>Files from other services.</strong> Fonts and some code libraries load from jsDelivr and cdnjs, which see your IP address when your browser fetches them.</li><li><strong>Cutout processing.</strong> The photos you submit are processed by our cutout service provider as described above, and by our hosting provider while they pass through our server.</li><li><strong>Things you send us.</strong> If you email or WhatsApp us, we receive your message and contact details and use them only to reply.</li><li><strong>Usage counts.</strong> We count page visits, background removals and downloads per day, without cookies and without storing your IP address or anything else that identifies you.</li><li><strong>On your device.</strong> Your credit codes and credit balance are saved in your browser's local storage.</li></ul>
<h2>Payments and credits</h2><p>Payments are processed by Razorpay. We receive the payment ID, amount, status, and the email address and phone number you give Razorpay, and use them to deliver your credits and to help you with any problem. We never receive your card, UPI or bank details. We store each credit code with its balance, expiry date and the payment it came from. Your browser also saves your credit codes so your credits work on that device.</p>
<h2>The iPhone app</h2><p>The RemoveTheBG iPhone app sends your photo to the same server and cutout service, in the same way as the website, and makes the finished picture on your iPhone. It does not ask for your email address or phone number. To give 3 free photos once per iPhone, it keeps a random number in the iPhone's keychain and may use Apple's DeviceCheck, which lets us mark that this iPhone has used its free photos without telling us who you are. Credit packs in the app are bought through Apple: we receive Apple's purchase record (the pack, a transaction number, the price and currency), never your card details or Apple Account. Your credit codes are saved in the iPhone's keychain. Pictures you save go only to your own Photos.</p>
<h2>Cookies and ads</h2><p>Pages show ads from Google AdSense to visitors who have no credits. People with credits do not see ads. Google and its partners may use cookies and similar technology to show ads based on your visits to this and other websites. You can turn off personalised ads at <a href=\"https://adssettings.google.com\">Google Ad Settings</a>, and read how Google uses this data at <a href=\"https://policies.google.com/technologies/partner-sites\">policies.google.com/technologies/partner-sites</a>. Visitors in the European Economic Area, the UK and Switzerland are asked for consent first. </p>
<h2>Analytics</h2><p>We use Google Analytics to understand how the site is used, such as which pages are visited, the type of device and the approximate country. It uses cookies. You can opt out with the <a href=\"https://tools.google.com/dlpage/gaoptout\">Google Analytics opt-out add-on</a>. We also count page visits, background removals and downloads ourselves, without cookies.</p>
<h2>Sharing</h2><p>We do not sell your personal data. We share it only with the service providers above (hosting, payments, cutout processing, analytics and ads), to run the website, or when the law requires it.</p>
<h2>Retention and your rights</h2><p>We keep messages and payment records only as long as needed to help you and to meet legal and tax requirements. You can ask us to see, correct or delete your personal data by writing to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Children</h2><p>The service is not intended for children under 18 without a parent or guardian.</p>
<h2>Grievances and contact</h2><p>For any privacy question or complaint, contact {OWNER} ({BIZ}) at <a href="mailto:{EMAIL}">{EMAIL}</a> or WhatsApp {PHONE}. We aim to respond within 7 days.</p>
<h2>Changes</h2><p>We will post any changes on this page with a new effective date.</p>'''),
'terms': ('Terms of service', f'''<p><strong>Effective {EFFECTIVE}.</strong> These terms apply to your use of removethebg.com, run by {BIZ_FULL}. By using the website you agree to them.</p>
<h2>Using the service</h2><p>You may use the editor for images you own or have permission to use, for lawful purposes. You are responsible for your images and for checking results before you publish them. Results depend on the photo, and we do not promise a perfect cutout every time. Do not use the service to break the law, infringe anyone's rights, or disrupt the website.</p>
<h2>Free sample</h2><p>The editor includes a free sample photo so you can see a real result. Processing your own photos requires credits.</p>
<h2>Credits</h2><p>Credits are linked to a credit code that you receive after paying. Keep it private: anyone who has the code can use its credits. One credit removes the background from one photo. Changing colours and sizes, using the brushes, and downloading the result (up to 4000 px, as often as you like, including as a ZIP) do not use extra credits. If a photo cannot be processed, the credit is given back automatically.</p>
<h2>Credit packs, prices and expiry</h2><p>Credit packs are one-time purchases priced in Indian rupees: 5 credits for ₹99, valid 1 month; 50 credits for ₹499, valid 1 month; 500 credits for ₹2,999, valid 6 months; 1,000 credits for ₹4,999, valid 12 months. If you pay with a card issued outside India, the payment page may offer to charge you in your own currency; the exact amount is shown before you pay. Validity starts on the date of purchase and is shown at checkout. Unused credits expire at the end of that period. Packs do not renew automatically.</p>
<h2>The iPhone app</h2><p>Credit packs bought in the RemoveTheBG iPhone app are paid through Apple and are priced in your App Store currency. Credits bought in the app never expire. Each iPhone gets 3 free photos once (a free credit code valid for 30 days). Apple handles payments and refunds for purchases made in the app; you can ask Apple for a refund at reportaproblem.apple.com. Credit codes from the app also work on this website, and website codes work in the app.</p>
<h2>Your content</h2><p>Your images remain yours. We process them only to deliver your cutout, we do not keep them, and we claim no rights to them.</p>
<h2>Availability and liability</h2><p>We work to keep the site running but it may sometimes change or be unavailable. To the extent the law allows, our total liability to you is limited to the amount you paid us in the 12 months before the claim. Nothing in these terms removes rights you have under Indian consumer law.</p>
<h2>Law</h2><p>These terms are governed by the laws of India.</p>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a> · WhatsApp {PHONE}</p>'''),
'refunds': ('Refund and cancellation policy', f'''<p><strong>Effective {EFFECTIVE}.</strong> This policy applies to credit packs bought on removethebg.com from {BIZ_FULL}.</p>
<h2>Try before you buy</h2><p>The editor has a free sample so you can see the quality before buying. Please check that it suits your kind of photos first.</p>
<h2>Refunds</h2><ul><li><strong>Charged but no credits:</strong> if your payment succeeded but credits were not added, write to us within 7 days and we will add the credits or refund you in full.</li><li><strong>Duplicate payment:</strong> refunded in full.</li><li><strong>Unused pack:</strong> if you have not used any credits from a pack, you can ask for a full refund within 7 days of purchase.</li><li><strong>Used credits:</strong> credits that have been used to process photos are not refundable. If a photo fails to process, the credit is returned automatically.</li><li><strong>Expired credits:</strong> credits that expire unused are not refundable.</li></ul>
<h2>Cancellation</h2><p>Credit packs are one-time payments, not subscriptions, so there is nothing to cancel and you are never charged again automatically.</p>
<h2>How to ask for a refund</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or WhatsApp {PHONE} with your Razorpay payment ID (it is in the payment SMS or email from Razorpay). Please do not send card numbers or UPI PINs. Approved refunds go back to the original payment method, usually within 5 to 7 working days, depending on your bank.</p>'''),
'delivery': ('Delivery policy', f'''<p><strong>Effective {EFFECTIVE}.</strong> {BIZ_FULL} sells digital credits only. Nothing is shipped.</p>
<h2>How credits are delivered</h2><p>Right after a successful payment, your credit code is shown on screen and your credits are ready to use on that device. You can copy the code or send it to your own WhatsApp, and add it on the My credits page of any other device. Razorpay also sends you a payment receipt.</p>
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
    tips = ''.join(f'<li>{esc(t)}</li>' for t in u['tips'])
    related = ''.join(f'<a class="mk glass" href="{L(p, s2 + "/")}"><h3>{esc(lbl)}</h3><p>{esc(UC[s2]["card"])}</p></a>' for s2, lbl, _ in USE_CASES if s2 != slug)
    rel = [x for x in related.split('</a>') if x][:4]
    img = {'camera': 'shoe', 'sunglasses': 'handbag', 'bottle': 'skincare'}.get(u['img'], u['img'])
    k = 'hero' if img == 'shoe' else 'p-' + img
    # the product actually shown (trial.py swaps camera, sunglasses and bottle pages to their own photo)
    shown = u['img'] if u['img'] in ('camera', 'sunglasses', 'bottle') else img
    pname = PHOTO_NAMES.get(shown, 'Product')
    m = MORE.get(slug, {})
    stp = list(u['steps']); [stp.__setitem__(i, v) for i, v in m.get('step_fix', {}).items()]
    fq = list(u['faq']); [fq.__setitem__(i, v) for i, v in m.get('faq_fix', {}).items()]
    fq += m.get('faq_add', [])
    more = f'<div class="prose uc-more">{guide_body(m["more"])}</div>' if m.get('more') else ''
    inner = f'''<div class="with-aside"><div class="reveal">
  <figure class="ba"><div class="ba-img"><img src="{r}assets/img/{k}-orig.webp?v=3" alt="{esc(pname)}, original photo with its background" loading="lazy"><span>Before</span></div><div class="ba-img checker"><img src="{r}assets/img/{k}-cut.webp?v=3" alt="{esc(pname)} with the background removed" loading="lazy"><span>After</span></div></figure>
  <h2 class="sec">How to do it</h2><div class="steps steps-uc">{''.join(f'<div class="card glass reveal"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in stp)}</div>
  <h2 class="sec">Tips</h2><ul class="checks">{tips}</ul>
  {more}
  <h2 class="sec">Questions</h2>{faq(fq)}
  <p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, '#app')}">Open the editor</a></p>
  <div class="ad-wrap" data-ad="banner"></div>
</div>
<aside class="aside glass"><h3>{esc(short)}</h3><p>Remove the background, then export in the size you need. Up to 4000 px, no watermark. From ₹5 a photo.</p><a class="btn btn-primary" href="{L(p, '#app')}" style="width:100%">Open the editor</a><p style="margin-top:16px"><a class="inline-link" href="{L(p, 'pricing/')}">See credit packs</a></p></aside></div>
<div class="center" style="margin-top:56px"><h2 style="font-size:28px">Related</h2></div><div class="mk-grid">{'</a>'.join(rel)}</a></div>'''
    return simple(p, u['h1'], u['lead'], inner, f'{title} | RemoveTheBG', m.get('desc', u['lead']), '', ld=[faq_ld(fq)])


# ---- Image requirement pages and product-type pages (added Dec 2026; content in seo_platforms.py and seo_products.py)
PLAT = {x['slug']: x for x in PLATFORMS}
PROD = {x['slug']: x for x in PRODUCTS}
MODIFIED = '2026-12-29'

def plat_link(path, key):
    if key in PLAT: return L(path, 'image-requirements/' + key + '/'), PLAT[key]['short']
    if key in EXISTING: return L(path, EXISTING[key][0]), EXISTING[key][1]
    return None, None

def first_sentence(t): return t.split('. ')[0].rstrip('.') + '.'

def crumbs3(path, mid_path, mid_label, h1):
    return f'<div class="crumbs"><a href="{L(path, "")}">Home</a> / <a href="{L(path, mid_path)}">{esc(mid_label)}</a> / {esc(h1)}</div>'

PHOTO_NAMES = {'shoe': 'Sneaker', 'handbag': 'Leather handbag', 'skincare': 'Skincare jar', 'camera': 'Camera', 'sunglasses': 'Sunglasses', 'bottle': 'Bottle', 'headphones': 'Headphones', 'watch': 'Watch', 'mug': 'Coffee mug', 'tshirt': 'T-shirt', 'backpack': 'Backpack', 'ring': 'Gold ring', 'phonecase': 'Phone case', 'lamp': 'Table lamp'}

def sample_fig(path, img, label):
    if not img: return ''
    r = rootrel(path); k = 'hero' if img == 'shoe' else 'p-' + img
    name = PHOTO_NAMES[img]
    return (f'<figure class="ba"><div class="ba-img"><img src="{r}assets/img/{k}-orig.webp?v=3" alt="{esc(name)}, original photo with its background" loading="lazy"><span>Before</span></div>'
            f'<div class="ba-img checker"><img src="{r}assets/img/{k}-cut.webp?v=3" alt="{esc(name)} with the background removed" loading="lazy"><span>After</span></div></figure>'
            f'<p class="note" style="margin-top:8px">{esc(label)}</p>')

def article_ld(path, title, desc):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "datePublished": MODIFIED, "dateModified": MODIFIED,
            "author": {"@type": "Organization", "name": "RemoveTheBG"},
            "publisher": {"@type": "Organization", "name": "RemoveTheBG", "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/img/icon-512.png"}},
            "mainEntityOfPage": DOMAIN + "/" + path}

def aside_cta(path, h):
    return (f'<aside class="aside glass"><h3>{esc(h)}</h3><p>Remove the background, then export in the size you need. Up to 4000 px, no watermark. From ₹5 a photo.</p>'
            f'<a class="btn btn-primary" href="{L(path, "#app")}" style="width:100%">Open the editor</a><p style="margin-top:16px"><a class="inline-link" href="{L(path, "pricing/")}">See credit packs</a></p></aside>')

def card_grid(items, style=''):
    return f'<div class="mk-grid"{style}>' + ''.join(f'<a class="mk glass" href="{href}"><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for href, t, d in items) + '</div>'

def ul(items, tag='ul'): return f'<{tag}>' + ''.join(f'<li>{esc(i)}</li>' for i in items) + f'</{tag}>'

def hero(path, mid_path, mid_label, h1, lead):
    return (f'<section class="page-hero"><div class="wrap">{crumbs3(path, mid_path, mid_label, h1)}<h1 style="font-size:clamp(34px,4.4vw,52px)">{esc(h1)}</h1>'
            f'<p class="lead">{esc(lead)}</p></div></section>')

def platform_page(x):
    p = 'image-requirements/' + x['slug'] + '/'
    h1 = x['name'] + ' image requirements'
    rows = ''.join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(b)}</td></tr>' for a, b in x['rules'])
    srcs = ''.join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in x['sources'])
    rel = []
    for k in x['related']:
        href, lbl = plat_link(p, k)
        if not href: continue
        if k in PLAT: rel.append((href, lbl + ' image requirements', first_sentence(PLAT[k]['lead'])))
        else: rel.append((href, lbl + ' photos', 'Our ' + lbl + ' page, with its checked image rules.'))
    prods = [q for q in PRODUCTS if x['slug'] in q['platforms']][:5]
    prod_html = ('<p>Photo tips for what you sell: ' + ', '.join(f'<a href="{L(p, "product-photos/" + q["slug"] + "/")}">{esc(q["name"].lower())}</a>' for q in prods) + '.</p>') if prods else ''
    fig = sample_fig(p, x['img'], 'Example: a product photo before and after, made in the RemoveTheBG editor.')
    body = (f'<p class="note">By the RemoveTheBG team · Rules checked on {PCHECKED} on {esc(x["short"])}\'s own help pages</p>{fig}'
            f'<h2>The rules at a glance</h2><table class="compare rules"><tbody>{rows}</tbody></table>'
            f'<h2>What is not allowed</h2>{ul(x["bans"])}'
            f'<h2>How to make {"an" if x["short"][0].lower() in "aeiou" else "a"} {esc(x["short"])}-ready image</h2>{ul(x["how"], "ol")}'
            f'<h2>Tips for {esc(x["short"])}</h2>{ul(x["tips"])}{prod_html}{combo_links(p, x["slug"], "platform")}<h2>Questions</h2>')
    after = (f'<h2>Sources</h2><p>We read these pages on {PCHECKED}. Rules change, and some categories have extra rules, so check them again before you upload many listings.</p><ul>{srcs}</ul>'
             f'<p><a href="{L(p, "image-requirements/")}">Compare image rules for every marketplace</a></p>')
    inner = (f'<div class="prose reveal">{body}</div>{faq(x["faq"])}<div class="prose reveal">{after}</div>'
             f'<p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, "#app")}">Open the editor</a></p>')
    main = (hero(p, 'image-requirements/', 'Image requirements', h1, x['lead']) +
            f'<section style="padding-top:24px"><div class="wrap"><div class="with-aside"><div>{inner}</div>{aside_cta(p, x["short"] + " images")}</div>'
            f'<div class="center" style="margin-top:56px"><h2 style="font-size:28px">Related</h2></div>{card_grid(rel)}</div></section>')
    return page(p, (x['title'] if len(x['title']) > 48 else x['title'] + ' | RemoveTheBG'), x['desc'], main, '', [article_ld(p, x['title'], x['desc']), faq_ld(x['faq'])])

def platforms_index():
    p = 'image-requirements/'
    rows = ''
    for k, bg, size, shape in HUB:
        href, lbl = plat_link(p, k)
        rows += f'<tr><th scope="row"><a href="{href}">{esc(lbl)}</a></th><td>{esc(bg)}</td><td>{esc(size)}</td><td>{esc(shape)}</td></tr>'
    inner = (f'<div class="prose reveal" style="max-width:none"><p class="note">Checked on {PCHECKED} on each platform\'s own help pages. Open a platform for its full rules and sources.</p>'
             f'<div style="overflow-x:auto"><table class="compare rules rules4"><thead><tr><th>Platform</th><th>Background</th><th>Size</th><th>Shape and fill</th></tr></thead><tbody>{rows}</tbody></table></div>'
             '<h2>Can one photo work everywhere?</h2><p>Mostly, yes. A square cutout on pure white, with the product filling about 85% of the frame, at 2000 px or more, meets the main-image rules of Amazon, Walmart, Google Shopping and TikTok Shop, and looks right on eBay and the resale apps.</p>'
             '<p>The exceptions: Walmart wants the product cropped closer, Google wants it to fill 75 to 90%, Etsy shows transparent PNGs on black and asks for one unedited photo of most items, Newegg\'s feed takes JPG but not PNG, and Pinterest favors tall images.</p>'
             '<p>In the editor you can make each version from the same cutout: change the size, background and product size, and download again. Changes after the cutout cost no extra credit.</p></div>')
    return simple(p, 'Product image requirements by marketplace', 'Background, size and shape rules for the big marketplaces and store builders, checked on their own help pages.', inner,
                  'Product Image Requirements for Every Marketplace (2026) | RemoveTheBG',
                  'Compare product image rules for Amazon, Walmart, eBay, Google Shopping, TikTok Shop, Etsy, Poshmark, Wayfair, Newegg and more: background, size and shape.',
                  ld=[article_ld(p, 'Product image requirements by marketplace', 'Background, size and shape rules for the big marketplaces and store builders.')])

def product_page(x):
    p = 'product-photos/' + x['slug'] + '/'
    fig = sample_fig(p, x['img'], 'A photo from our sample set, before and after the background removal.')
    plinks = []
    for k in x['platforms']:
        href, lbl = plat_link(p, k)
        if href: plinks.append(f'<a href="{href}">{esc(lbl)}</a>')
    others = [(L(p, 'product-photos/' + q['slug'] + '/'), q['name'], first_sentence(q['lead'])) for q in PRODUCTS if q is not x][:8]
    inner = (f'<div class="prose reveal"><p class="note">By the RemoveTheBG team · Updated 29 December 2026</p>{fig}{guide_body(x["body"])}'
             f'<p>Image rules for where you sell: {", ".join(plinks)}. Or <a href="{L(p, "image-requirements/")}">compare every marketplace</a>.</p>{combo_links(p, x["slug"], "product")}<h2>Questions</h2></div>'
             f'{faq(x["faq"])}<p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, "#app")}">Open the editor</a></p>')
    main = (hero(p, 'product-photos/', 'Product photo tips', x['h1'], x['lead']) +
            f'<section style="padding-top:24px"><div class="wrap"><div class="with-aside"><div>{inner}</div>{aside_cta(p, x["name"])}</div>'
            f'<div class="center" style="margin-top:56px"><h2 style="font-size:28px">More product photo tips</h2></div>{card_grid(others)}</div></section>')
    return page(p, (x['title'] if len(x['title']) > 48 else x['title'] + ' | RemoveTheBG'), x['desc'], main, '', [article_ld(p, x['title'], x['desc']), faq_ld(x['faq'])])

def products_index():
    p = 'product-photos/'
    inner = card_grid([(L(p, 'product-photos/' + q['slug'] + '/'), q['name'], first_sentence(q['lead'])) for q in PRODUCTS], ' style="margin-top:0"')
    return simple(p, 'Product photo tips by product type', 'How to shoot and cut out each kind of product, from jewelry and shoes to glass bottles and furniture.', inner,
                  'Product Photo Tips by Product Type | RemoveTheBG',
                  'Background removal tips for each kind of product: jewelry, watches, shoes, clothing, bags, glass bottles, cosmetics, electronics, furniture and more.')


# ---- Size, background and format pages (/tools/) and comparison pages (/compare/), content in seo_more.py
def link_label(t):
    if t in PLAT_URLS: return PLAT_URLS[t]
    return t.rstrip('/').split('/')[-1].replace('-', ' ').capitalize()

def tool_page(x):
    p = 'tools/' + x['slug'] + '/'
    fig = sample_fig(p, x['img'], 'A photo from our sample set, before and after the background removal.')
    links = ''.join(f'<li><a href="{L(p, t + "/")}">{esc(PAGE_TITLES.get(t, link_label(t)))}</a></li>' for t in x['links'])
    others = [(L(p, 'tools/' + o['slug'] + '/'), o['name'], first_sentence(o['lead'])) for o in TOOLS if o is not x]
    i0 = TOOLS.index(x); others = [others[(i0 + k) % len(others)] for k in range(6)]
    inner = (f'<div class="prose reveal"><p class="note">By the RemoveTheBG team · Updated 29 December 2026</p>{fig}{guide_body(x["body"])}'
             f'<h2>Read next</h2><ul>{links}</ul><h2>Questions</h2></div>{faq(x["faq"])}'
             f'<p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, "#app")}">Open the editor</a></p>')
    main = (hero(p, 'tools/', 'Sizes and backgrounds', x['name'], x['lead']) +
            f'<section style="padding-top:24px"><div class="wrap"><div class="with-aside"><div>{inner}</div>{aside_cta(p, x["name"])}</div>'
            f'<div class="center" style="margin-top:56px"><h2 style="font-size:28px">More sizes and backgrounds</h2></div>{card_grid(others)}</div></section>')
    t = x['title'] if len(x['title']) > 48 else x['title'] + ' | RemoveTheBG'
    return page(p, t, x['desc'], main, '', [article_ld(p, x['title'], x['desc']), faq_ld(x['faq'])])

def tools_index():
    p = 'tools/'
    inner = card_grid([(L(p, 'tools/' + q['slug'] + '/'), q['name'], first_sentence(q['lead'])) for q in TOOLS], ' style="margin-top:0"')
    return simple(p, 'Product image sizes and backgrounds', 'Square, portrait, story and banner shapes, pixel sizes, and backgrounds from white to black, made from any product photo.', inner,
                  'Product Image Sizes and Backgrounds | RemoveTheBG', 'Make product images in any shape and background: square 1:1, portrait 4:5, story 9:16, 16:9 banners, 1000 to 3000 px, black, gray, gradient and cream backgrounds.')

def compare_page(x):
    p = 'compare/' + x['slug'] + '/'
    head_row = f'<tr><th></th><th>RemoveTheBG</th><th>{esc(x["other"])}</th></tr>'
    ours = OURS_ROW
    rows = ''.join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(ours.get(a, ""))}</td><td>{esc(b)}</td></tr>' for a, b in x['rows'])
    srcs = ''.join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in x['sources'])
    ours_list = ''.join(f'<li><strong>{esc(a)}:</strong> {esc(b)}</li>' for a, b in OURS)
    others = [(L(p, 'compare/' + o['slug'] + '/'), o['name'], first_sentence(o['lead'])) for o in COMPARE if o is not x]
    inner = (f'<div class="prose reveal"><p class="note">By the RemoveTheBG team · {esc(x["other"])} facts read on its own pages on 29 December 2026. Prices and plans change; check them before you buy.</p>'
             f'<h2>At a glance</h2><div style="overflow-x:auto"><table class="compare rules rules3"><thead>{head_row}</thead><tbody>{rows}</tbody></table></div>'
             f'{guide_body(x["body"])}<h2>RemoveTheBG in short</h2><ul>{ours_list}</ul>'
             f'<h2>Sources</h2><ul>{srcs}</ul><h2>Questions</h2></div>{faq(x["faq"])}'
             f'<p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, "#app")}">Try 3 photos free</a></p>')
    main = (hero(p, 'compare/', 'Compare', x['name'], x['lead']) +
            f'<section style="padding-top:24px"><div class="wrap"><div class="with-aside"><div>{inner}</div>{aside_cta(p, "Pay per photo")}</div>'
            f'<div class="center" style="margin-top:56px"><h2 style="font-size:28px">Other comparisons</h2></div>{card_grid(others)}</div></section>')
    t = x['title'] if len(x['title']) > 48 else x['title'] + ' | RemoveTheBG'
    return page(p, t, x['desc'], main, '', [article_ld(p, x['title'], x['desc']), faq_ld(x['faq'])])

def compare_index():
    p = 'compare/'
    inner = (card_grid([(L(p, 'compare/' + q['slug'] + '/'), q['name'], first_sentence(q['lead'])) for q in COMPARE], ' style="margin-top:0"') +
             '<div class="prose reveal" style="margin-top:32px"><p>We wrote these comparisons ourselves, so read them knowing that. We list the other tools\' facts from their own pages, with links, and say plainly where they do more than we do.</p></div>')
    return simple(p, 'Compare background removers', 'Honest comparisons of RemoveTheBG with Canva, Photoroom, Adobe Express, Pixelcut and the iPhone, from their own pages.', inner,
                  'Compare Background Removers for Product Photos | RemoveTheBG', 'Honest comparisons of background removers for product photos: Canva, Photoroom, Adobe Express, Pixelcut, iPhone Lift Subject and the remove.bg move to Canva.')

# ---- Free browser tools (/free-tools/), content in free_tools.py, logic in assets/js/tools.js
FT = {x['slug']: x for x in FREE_TOOLS}
DROP = ('<label class="drop-in" tabindex="0"><span class="drop-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg></span>'
        '<span class="drop-t"><strong>{t}</strong><span>{s}</span></span><input type="file" accept="{a}" {m} hidden></label>')
PRIVATE = '<p class="tool-private">Runs on your device. Your photos are not uploaded.</p>'

def ft_widget(x):
    k = x['kind']
    if k == 'amazon':
        return (f'<div class="tool glass" data-tool="amazon">{DROP.format(t="Add your main image", s="Drop, paste or choose · JPG, PNG, GIF, TIFF", a="image/*,.tif,.tiff", m="")}'
                f'{PRIVATE}<div data-out class="hidden"></div></div>')
    q = lambda d: (f'<div class="field" data-qrow><label class="lbl">Quality <span data-qv style="float:right">{d}%</span></label>'
                   f'<input type="range" name="q" min="30" max="100" value="{d}" aria-label="Quality"></div>')
    bg = ('<div class="field" data-bgrow><label class="lbl">Background</label><select name="bg"><option value="#ffffff">White</option>'
          '<option value="#000000">Black</option><option value="#f1f5f9">Light grey</option><option value="transparent">None (PNG and WebP only)</option></select></div>')
    if k == 'resize':
        pre = ''.join(f'<option value="{w}x{h}"{" selected" if i == 0 else ""}>{esc(l)}</option>' for i, (l, w, h) in enumerate(PRESETS))
        opts = (f'<div class="field"><label class="lbl">Preset</label><select name="preset"><option value="">Custom size</option>{pre}</select></div>'
                '<div class="field"><label class="lbl">Width (px)</label><input type="number" name="w" min="1" max="8000" value="2000" inputmode="numeric"></div>'
                '<div class="field"><label class="lbl">Height (px)</label><input type="number" name="h" min="1" max="8000" value="2000" inputmode="numeric"></div>'
                '<div class="field"><label class="lbl">How</label><select name="mode"><option value="fit">Fit (add background)</option><option value="crop">Crop to fill</option><option value="stretch">Stretch</option></select></div>'
                + bg.replace('<option value="transparent">', '<option value="transparent">', 1) +
                '<div class="field"><label class="lbl">Save as</label><select name="fmt"><option value="jpg">JPG</option><option value="png">PNG</option><option value="webp">WebP</option></select></div>' + q(90))
        btn = 'Resize again'
    elif k == 'compress':
        opts = ('<div class="field"><label class="lbl">Save as</label><select name="fmt"><option value="same">Same format</option><option value="jpg">JPG</option><option value="webp">WebP</option></select></div>'
                + q(80) +
                '<div class="field"><label class="lbl">Target size in KB (optional)</label><input type="number" name="target" min="10" max="20000" placeholder="e.g. 500" inputmode="numeric"></div>'
                '<div class="field"><label class="lbl">Max width or height (px)</label><select name="maxw"><option value="0">Keep size</option><option value="3000">3000</option><option value="2500">2500</option><option value="2000">2000</option><option value="1600">1600</option><option value="1200">1200</option><option value="1000">1000</option></select></div>')
        btn = 'Compress again'
    else:
        opts = ((bg.replace('<option value="transparent">None (PNG and WebP only)</option>', '').replace('>Background<', '>Fill transparent areas with<') + q(92)) if x['to'] == 'jpg' else '')
        btn = 'Convert again'
    acc = 'image/png' if k == 'convert' and x['to'] == 'jpg' else ('image/jpeg' if k == 'convert' else 'image/*')
    hint = {'resize': 'Drop, paste or choose · up to 50 photos', 'compress': 'Drop, paste or choose · JPG, PNG, WebP · up to 50', 'convert': 'Drop, paste or choose · up to 50 files'}[k]
    to = f' data-to="{x["to"]}"' if k == 'convert' else ''
    opts_html = f'<div class="tool-opts" data-opts>{opts}</div>' if opts else ''
    return (f'<div class="tool glass" data-tool="{k}"{to}>{opts_html}{DROP.format(t="Add photos", s=hint, a=acc, m="multiple")}{PRIVATE}'
            f'<div class="tool-list" data-list></div><div class="tool-row"><button class="btn btn-ghost btn-sm hidden" type="button" data-run>{btn}</button>'
            f'<button class="btn btn-primary btn-sm hidden" type="button" data-all>Download all</button></div></div>')

def ft_link(path, slug):
    if slug in FT: return L(path, 'free-tools/' + slug + '/'), FT[slug]['name'], FT[slug]['card']
    if any(t['slug'] == slug for t in TOOLS):
        t = next(t for t in TOOLS if t['slug'] == slug); return L(path, 'tools/' + slug + '/'), t['name'], first_sentence(t['lead'])
    u = next(u for u in USE_CASES if u[0] == slug); return L(path, slug + '/'), u[2], UC[slug]['card']

def ft_ld(path, x):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": x['name'], "url": DOMAIN + '/' + path, "applicationCategory": "MultimediaApplication",
            "operatingSystem": "Web browser", "browserRequirements": "Requires JavaScript", "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "description": x['desc'], "publisher": {"@type": "Organization", "name": "RemoveTheBG"}}

def free_tool_page(x):
    p = 'free-tools/' + x['slug'] + '/'
    src = (f'<h2>Source</h2><ul><li><a href="{esc(AMZ_SRC[1])}" rel="noopener" target="_blank">{esc(AMZ_SRC[0])}</a> (read on {AMZ_CHECKED})</li></ul>' if x['kind'] == 'amazon' else '')
    inner = (f'<div class="prose reveal"><h2>How to use it</h2>{ul(x["how"], "ol")}{guide_body(x["body"])}{src}<h2>Questions</h2></div>{faq(x["faq"])}'
             f'<div class="cta glass reveal" style="margin-top:32px"><h2>Need a pure white background?</h2><p class="lead" style="margin:0 auto 22px">Our background remover puts any product on pure white in seconds. Your first 3 photos are free.</p>'
             f'<a class="btn btn-primary btn-lg" href="{L(p, "#app")}">Try 3 photos free</a></div>')
    rel = [ft_link(p, s) for s in x['related']]
    others = [ft_link(p, o['slug']) for o in FREE_TOOLS if o is not x and o['slug'] not in x['related']]
    main = (f'<link rel="stylesheet" href="{rootrel(p)}assets/css/tools.css">' + hero(p, 'free-tools/', 'Free tools', x['name'], x['lead']) +
            f'<section style="padding-top:8px"><div class="wrap">{ft_widget(x)}<div style="margin-top:40px">{inner}</div>'
            f'<div class="center" style="margin-top:56px"><h2 style="font-size:28px">Related</h2></div>{card_grid(rel + others[:2])}</div></section>')
    t = x['title'] if len(x['title']) > 48 else x['title'] + ' | RemoveTheBG'
    return page(p, t, x['desc'], main, f'<script src="{rootrel(p)}assets/js/tools.js" defer></script>', [ft_ld(p, x), faq_ld(x['faq'])])

def free_tools_index():
    p = 'free-tools/'
    inner = (card_grid([(L(p, 'free-tools/' + x['slug'] + '/'), x['name'], x['card']) for x in FREE_TOOLS], ' style="margin-top:0"') +
             '<div class="prose reveal" style="margin-top:32px"><p>These tools run in your browser, so they are free, need no account, add no watermark and do not upload your photos. '
             f'When a photo needs its background removed, the <a href="{L(p, "#app")}">background remover</a> does that from ₹5 a photo, with your first 3 photos free.</p></div>')
    return simple(p, 'Free tools for product photos', 'Check, resize, shrink and convert product photos for free, right in your browser.', inner,
                  'Free Product Photo Tools: Amazon Checker, Resizer | RemoveTheBG',
                  'Free tools for sellers: Amazon main image checker, image resizer with marketplace presets, file size compressor, JPG to PNG and PNG to JPG. No upload.')

PLAT_URLS = {}
PAGE_TITLES = {}
for _x in PLATFORMS: PAGE_TITLES['image-requirements/' + _x['slug']] = _x['name'] + ' image requirements'
for _x in PRODUCTS: PAGE_TITLES['product-photos/' + _x['slug']] = _x['h1']
for _x in GUIDES: PAGE_TITLES['guides/' + _x['slug']] = _x['title']
for _x in TOOLS: PAGE_TITLES['tools/' + _x['slug']] = _x['name']
for _x in FREE_TOOLS: PAGE_TITLES['free-tools/' + _x['slug']] = _x['name']
for _s, _short, _t in USE_CASES: PAGE_TITLES[_s] = _t

# ---- Marketplace + product pages (content in seo_combos.py)
def combo_path(c): return 'image-requirements/' + c['platform'] + '/' + c['product'] + '/'

def combo_page(c):
    p = combo_path(c)
    phref, plbl = plat_link(p, c['platform'])
    q = PROD[c['product']]
    srcs = ''.join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in c['sources'])
    sib = [(L(p, combo_path(o)), o['h1'], first_sentence(o['lead'])) for o in COMBOS if o is not c][:6]
    inner = (f'<div class="prose reveal"><p class="note">By the RemoveTheBG team · Rules checked on {PCHECKED} on {esc(plbl)}\'s own pages</p>{guide_body(c["body"])}'
             f'<p>More: <a href="{phref}">all {esc(plbl)} image rules</a> and <a href="{L(p, "product-photos/" + q["slug"] + "/")}">{esc(q["name"].lower())} photo tips</a>.</p>'
             f'<h2>Sources</h2><p>Read on {PCHECKED}. Rules change, so check them again before you upload many listings.</p><ul>{srcs}</ul><h2>Questions</h2></div>'
             f'{faq(c["faq"])}<p style="margin-top:28px"><a class="btn btn-primary btn-lg" href="{L(p, "#app")}">Open the editor</a></p>')
    crumbs = f'<div class="crumbs"><a href="{L(p, "")}">Home</a> / <a href="{L(p, "image-requirements/")}">Image requirements</a> / <a href="{phref}">{esc(plbl)}</a> / {esc(q["name"])}</div>'
    main = (f'<section class="page-hero"><div class="wrap">{crumbs}<h1 style="font-size:clamp(34px,4.4vw,52px)">{esc(c["h1"])}</h1><p class="lead">{esc(c["lead"])}</p></div></section>'
            f'<section style="padding-top:24px"><div class="wrap"><div class="with-aside"><div>{inner}</div>{aside_cta(p, plbl + " " + q["name"].lower())}</div>'
            f'<div class="center" style="margin-top:56px"><h2 style="font-size:28px">More marketplace and product rules</h2></div>{card_grid(sib)}</div></section>')
    t = c['title'] if len(c['title']) > 48 else c['title'] + ' | RemoveTheBG'
    return page(p, t, c['desc'], main, '', [article_ld(p, c['title'], c['desc']), faq_ld(c['faq'])])

def combo_links(path, key, field):
    items = [c for c in COMBOS if c[field] == key]
    if not items: return ''
    return '<p>Rules for specific cases: ' + ', '.join(f'<a href="{L(path, combo_path(c))}">{esc(c["h1"])}</a>' for c in items) + '.</p>'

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
write('image-requirements/', platforms_index())
for x in PLATFORMS: write('image-requirements/' + x['slug'] + '/', platform_page(x))
write('product-photos/', products_index())
for x in PRODUCTS: write('product-photos/' + x['slug'] + '/', product_page(x))
write('tools/', tools_index())
for x in TOOLS: write('tools/' + x['slug'] + '/', tool_page(x))
for c in COMBOS: write(combo_path(c), combo_page(c))
write('compare/', compare_index())
for x in COMPARE: write('compare/' + x['slug'] + '/', compare_page(x))
write('free-tools/', free_tools_index())
for x in FREE_TOOLS: write('free-tools/' + x['slug'] + '/', free_tool_page(x))
write('404.html', notfound())
pages = ['', 'pricing/', 'help/', 'guides/', 'about/', 'contact/', 'privacy/', 'terms/', 'refunds/', 'delivery/'] + ['guides/' + g['slug'] + '/' for g in GUIDES] + [s + '/' for s, _, _ in USE_CASES] + ['image-requirements/'] + ['image-requirements/' + x['slug'] + '/' for x in PLATFORMS] + ['product-photos/'] + ['product-photos/' + x['slug'] + '/' for x in PRODUCTS] + ['tools/'] + ['tools/' + x['slug'] + '/' for x in TOOLS] + [combo_path(c) for c in COMBOS] + ['compare/'] + ['compare/' + x['slug'] + '/' for x in COMPARE] + ['free-tools/'] + ['free-tools/' + x['slug'] + '/' for x in FREE_TOOLS]
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{DOMAIN}/{p}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in pages) + '</urlset>\n')
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /account/\nDisallow: /admin/\nSitemap: {DOMAIN}/sitemap.xml\n')
open(OUT + '/_redirects', 'w').write('/api/*  /.netlify/functions/:splat  200!\n/pricing.html  /pricing/  301\n/help.html  /help/  301\n/about.html  /about/  301\n/contact.html  /contact/  301\n/privacy.html  /privacy/  301\n/terms.html  /terms/  301\n/refunds.html  /refunds/  301\n/shipping/  /delivery/  301\n/account.html  /account/  301\n/subscriptions.html  /pricing/  301\n/jewelry-product-photo-editor/  /product-photo-background-remover/  301\n/flipkart-product-image-editor/  /ecommerce-background-remover/  301\n/api.html  /contact/  301\n')
open(OUT + '/ads.txt', 'w').write('google.com, ' + ADS_CLIENT.replace('ca-', '') + ', DIRECT, f08c47fec0942fa0\n')
open(OUT + '/google41285e326e833fb2.html', 'w').write('google-site-verification: google41285e326e833fb2.html')
SW = '''const C = 'rtbg-v2';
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
