# Free trial and ₹499 offer on the built pages (run by netlify-build.sh after build.py).
# Adds trial.js to every page, says "first 3 photos free", makes the 50-photo ₹499 pack "Most popular",
# shortens long titles, keeps Google ads only on guides and help pages, and gives landing pages their own product photo.
# Prints what it changed; never stops the build.
import sys, pathlib, re
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'site')

TEXT = [
    ('<li><strong>Things you send us.</strong>',
     '<li><strong>Free trial.</strong> To get the free photos you give your email address and mobile number. We save them with your free credit code and use them to give one free trial per person, to help you with your credits, and to send you RemoveTheBG offers. Ask us any time to stop the offers or to delete your details. To give only one free trial per device, we also keep a random device ID in your browser and in a cookie, and a one-way code made from your device&#39;s settings (such as screen size, graphics chip, fonts, time zone and language) together with your network&#39;s address range. These codes cannot be turned back into your settings, and we use them only to stop repeat free trials.</li><li><strong>Things you send us.</strong>'),
    ('Pages show ads from Google AdSense to visitors who have no credits.',
     'Our guide and help pages show ads from Google AdSense to visitors who have no credits. The editor and pricing pages have no ads.'),
    ('No auto-renew, no account. Want to see the quality first? Open the free sample in the editor.</p>',
     'No auto-renew, no account. Want to see the quality first? Your first 3 photos are free, no payment needed.</p>'),
    ('Yes. Use the free sample in the editor to see a real result before you buy anything.',
     'Yes. Your first 3 photos are free: add a photo in the editor, enter your email and mobile number, and the free photos are added. No payment needed. You can also open a ready-made sample.'),
    ('<strong>Add a product photo</strong>Each photo uses 1 credit. Not sure yet? See a real result first:',
     '<strong>Add a product photo</strong>Your first 3 photos are free, no payment needed. Or see a ready-made result first:'),
    ('<span>JPG, PNG or WebP · 1 credit per photo</span>', '<span>JPG, PNG or WebP · first 3 photos free</span>'),
    ('<div class="trust"><span>From ₹5 a photo</span>', '<div class="trust"><span>3 photos free</span><span>From ₹5 a photo</span>'),
    ('No account. No subscription. No watermark.</p><a class="btn btn-primary btn-lg" href="#app">Free sample</a>',
     'Your first 3 photos are free. No account. No subscription. No watermark.</p><a class="btn btn-primary btn-lg" href="#app">Try 3 photos free</a>'),
    ('Yes. Open the free sample in the editor to see a real cutout first.',
     'Yes. Your first 3 photos are free: just enter your email and mobile number, no payment. You can also open a ready-made sample in the editor.'),
    ('<h3>Free sample</h3><p>See a real cutout first, then remove the background from your own photos. 1 credit per photo, no watermark, no subscription.</p>',
     '<h3>3 photos free</h3><p>Try it on your own photos first: your first 3 are free, no payment needed. After that 1 credit per photo, no watermark, no subscription.</p>'),
    ('<h2>Free sample</h2><p>The editor includes a free sample photo so you can see a real result. Processing your own photos requires credits.</p>',
     '<h2>Free photos</h2><p>Each person gets 3 free photos (a free credit code valid for 30 days) after giving an email address and mobile number, once per person, device, email and phone, with a limit per network per day. A private window, a cleared browser or a new email on the same device does not give more free photos. The editor also includes a ready-made sample. After the free photos, processing your own photos requires credits.</p>'),
    ('<h2>Try before you buy</h2><p>The editor has a free sample so you can see the quality before buying. Please check that it suits your kind of photos first.</p>',
     '<h2>Try before you buy</h2><p>Your first 3 photos are free, so you can check the quality on your own kind of photos before buying.</p>'),
    ('Sample product photos on this site are from Unsplash, used under the Unsplash License, with thanks to the photographers who shared them.',
     'Sample product photos on this site are from Unsplash, used under the Unsplash License, with thanks to the photographers who shared them, including NordWood Themes (camera), Anton Be (sunglasses) and Avtar Singh (bottle).'),
    ('<p class="desc">For a few listings</p>', '<p class="desc">Best for most sellers: just ₹10 a photo</p>'),
    ('If the cutout service is unavailable, your photo is processed inside your own browser instead and is not uploaded.',
     'If the cutout service is unavailable, you are asked to try again, and the credit is given back.'),
]

# Shorter titles (Google cuts them near 60 characters) and fuller descriptions, per page.
PAGE = {
    'guides/instagram-product-post-sizes': [('Product photo sizes for Instagram, WhatsApp and Facebook | RemoveTheBG', 'Product photo sizes for Instagram and WhatsApp | RemoveTheBG')],
    'guides/remove-background-from-product-photo': [('How to remove the background from a product photo (on your phone) | RemoveTheBG', 'Remove the background from a product photo | RemoveTheBG')],
    'guides/white-background-product-photos-for-marketplaces': [('White background product photos for Amazon and other marketplaces | RemoveTheBG', 'White background product photos for Amazon | RemoveTheBG')],
    'privacy': [('content="Privacy policy for RemoveTheBG (removethebg.com)."', 'content="How RemoveTheBG handles your photos, payments and data: photos are not kept, no account is needed, and payments go through Razorpay."')],
    'terms': [('content="Terms of service for RemoveTheBG (removethebg.com)."', 'content="Terms of service for RemoveTheBG: credit packs, how credits are used, acceptable use, and what we promise for each background removal."')],
    'refunds': [('content="Refund and cancellation policy for RemoveTheBG (removethebg.com)."', 'content="Refund and cancellation policy for RemoveTheBG credit packs: when you get your credits back or a refund, and how to ask for one."')],
    'delivery': [('content="Delivery policy for RemoveTheBG (removethebg.com)."', 'content="Delivery policy for RemoveTheBG: credits are delivered instantly after payment as a credit code, with no physical shipping."')],
}

# Google ads stay only on guides and help. They are removed from the editor, pricing and landing pages,
# where they would distract from buying (the AdSense verification meta tag is kept on every page).
ADS_KEEP = ('guides/', 'help/')
ADS_REMOVE = [
    '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5868009323790590" crossorigin="anonymous"></script>',
    "<script>try{if((parseInt(localStorage.getItem('rtbg.credits'),10)||0)>0)(window.adsbygoogle=window.adsbygoogle||[]).pauseAdRequests=1}catch(e){}</script>",
    '<div class="ad-wrap" data-ad="banner"></div>',
    '<div data-ad="after"></div>',
]

# Landing pages: show each page's own product (camera, sunglasses, bottle). build.py used to borrow the handbag,
# sneaker or skincare photos for these; make-images.mjs now makes the real ones. Watch and headphones pages keep the
# borrowed photos until clean watch and headphones photos are found.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
try:
    from usecases import UC
except Exception:
    UC = {}
BORROWED = {'camera': 'shoe', 'sunglasses': 'handbag', 'bottle': 'skincare'}
def own_photo(slug, t):
    img = (UC.get(slug) or {}).get('img')
    if img not in BORROWED: return t
    old = 'hero' if BORROWED[img] == 'shoe' else 'p-' + BORROWED[img]
    for part in ('orig', 'cut'):
        t = re.sub(r'(<figure class="ba">.*?assets/img/)' + old + '-' + part + r'(\.webp)', lambda m: m.group(1) + 'p-' + img + '-' + part + m.group(2), t, count=1, flags=re.S)
    return t

def packs(t):
    # move the "Most popular" highlight from the 500-photo pack to the 50-photo pack
    if 'data-checkout="p50"' not in t or '<span class="badge">Most popular</span>' not in t: return t
    t = t.replace('<div class="plan glass hot reveal"><span class="badge">Most popular</span>', '<div class="plan glass reveal">', 1)
    t = re.sub(r'btn btn-primary(" href="[^"]*" data-checkout="p500")', r'btn btn-ghost\1', t)
    t = re.sub(r'<div class="plan glass reveal">(\s*<h3>50 photos</h3>)', r'<div class="plan glass hot reveal"><span class="badge">Most popular</span>\1', t, count=1)
    t = re.sub(r'btn btn-ghost(" href="[^"]*" data-checkout="p50")', r'btn btn-primary\1', t)
    return t

found = {a: 0 for a, _ in TEXT}
pages = 0
stats = {'page': 0, 'ads': 0, 'photos': 0}
for p in out.rglob('*.html'):
    t = p.read_text(encoding='utf-8'); t0 = t
    for a, b in TEXT:
        if a in t: t = t.replace(a, b); found[a] += 1
    t = packs(t)
    rel = p.relative_to(out).as_posix()
    for a, b in PAGE.get(rel.rsplit('/index.html', 1)[0], []):
        if a in t: t = t.replace(a, b); stats['page'] += 1
    t2 = own_photo(rel.rsplit('/index.html', 1)[0], t)
    if t2 != t: t = t2; stats['photos'] += 1
    if not rel.startswith(ADS_KEEP):
        for a in ADS_REMOVE:
            if a in t: t = t.replace(a, ''); stats['ads'] += 1
    if 'assets/js/site.js' in t and 'assets/js/trial.js' not in t and '</body>' in t:
        m = re.search(r'<script src="([^"]*)assets/js/site\.js', t)
        t = t.replace('</body>', f'<script src="{m.group(1)}assets/js/trial.js"></script>\n</body>', 1)
    if t != t0: p.write_text(t, encoding='utf-8'); pages += 1
print('trial.py: updated', pages, 'pages;', stats['page'], 'title/description fixes;', stats['ads'], 'ad tags removed;', stats['photos'], 'landing pages with their own photo')
for a, n in found.items():
    if not n: print('trial.py: text not found:', a[:60])

# API addresses. Functions with their own path (export const config = { path: "/api/..." }) answer at /api/<name>
# and are NOT reachable at /.netlify/functions/<name>. The old catch-all rule "/api/* -> /.netlify/functions/:splat"
# sent those calls to a missing address (404: payment, free trial, cutouts and balance all failed). Only the three
# functions without their own path still need the rule.
r = out / '_redirects'
if r.exists():
    t = r.read_text(encoding='utf-8')
    old = '/api/*  /.netlify/functions/:splat  200!\n'
    new = ''.join(f'/api/{n}  /.netlify/functions/{n}  200!\n' for n in ('track', 'admin', 'razorpay-webhook'))
    if old in t:
        r.write_text(t.replace(old, new), encoding='utf-8')
        print('trial.py: API rule fixed (track, admin and razorpay-webhook only)')
    else:
        print('trial.py: API rule not found')
