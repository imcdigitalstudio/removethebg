# Dollar prices on the built pages (run by netlify-build.sh after postfix.py).
# Off unless the Netlify setting USD_PRICES is "on". Switch it on only once Razorpay allows international cards;
# the create-order function reads the same setting, so dollar checkouts are refused while it is off.
# When on: marks every rupee amount in the page text (<span class="inr" data-inr="499">₹499</span>) so site.js can
# show the dollar price, adds the ₹ / $ buttons above the price cards, and updates the rupees-only sentences on the
# pricing page, the FAQs and the terms. Legal pages keep their exact text (both currencies written out).
# Always: gives trial.js a version number, so visitors get a changed file at once.
# Prints what it changed; never stops the build.
import os, sys, re, hashlib, pathlib
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'site')
ON = os.environ.get('USD_PRICES', '').strip().lower() in ('on', '1', 'true', 'yes')

tj = out / 'assets/js/trial.js'
TV = hashlib.sha1(tj.read_bytes()).hexdigest()[:8] if tj.exists() else ''

LEGAL = ('privacy/', 'terms/', 'refunds/', 'delivery/')

SWITCH = ('<div class="cur-switch center reveal" role="group" aria-label="Currency">'
          '<button type="button" class="btn btn-primary" data-cur="INR" aria-pressed="true">₹ Rupees</button>'
          '<button type="button" class="btn btn-ghost" data-cur="USD" aria-pressed="false">$ US dollars</button></div>\n')

TEXT = [
    # pricing note under the cards (home and pricing page)
    ('Prices are in Indian rupees (₹). Paying from another country with a foreign card? At checkout you can choose to pay in your own currency; the exact amount is shown before you pay.',
     '<span class="cur-inr">Prices are in Indian rupees (₹). Outside India? Tap $ US dollars above the packs to pay in dollars.</span>'
     '<span class="cur-usd">Prices are in US dollars ($). In India? Tap ₹ Rupees above the packs to pay in rupees, with UPI too.</span>'
     ' The exact amount is shown before you pay.'),
    # pricing FAQ (page text and its FAQ data)
    ('Prices are in Indian rupees. If you pay with a card from another country you can choose to pay in your own currency at checkout.',
     'Prices are in Indian rupees in India and in US dollars in other countries. You can switch between them above the price cards. The exact amount is shown before you pay.'),
    # terms
    ('priced in Indian rupees: 5 credits for ₹99, valid 1 month; 50 credits for ₹499, valid 1 month; 500 credits for ₹2,999, valid 6 months; 1,000 credits for ₹4,999, valid 12 months. If you pay with a card issued outside India, the payment page may offer to charge you in your own currency; the exact amount is shown before you pay.',
     'priced in Indian rupees or US dollars: 5 credits for ₹99 or $2.99, valid 1 month; 50 credits for ₹499 or $14.99, valid 1 month; 500 credits for ₹2,999 or $79, valid 6 months; 1,000 credits for ₹4,999 or $129, valid 12 months. You pay in the currency you choose on the pricing page, and the exact amount is shown before you pay. Packs give the same credits and validity in either currency.'),
]

AMOUNT = re.compile(r'₹(\d{1,3}(?:,\d{2,3})*(?:\.\d+)?)')
SKIP = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', re.S)

def mark(body):
    parts, n = SKIP.split(body), 0
    for i in range(0, len(parts), 2):  # text between tags only
        parts[i], k = AMOUNT.subn(lambda m: f'<span class="inr" data-inr="{m.group(1)}">₹{m.group(1)}</span>', parts[i]); n += k
    return ''.join(parts), n

stats = dict(pages=0, amounts=0, switches=0, trial=0)
found = {a: 0 for a, _ in TEXT}
for p in sorted(out.rglob('*.html')):
    rel = str(p.relative_to(out)).replace(os.sep, '/')
    t = t0 = p.read_text(encoding='utf-8')
    if TV and 'assets/js/trial.js"' in t:
        t = t.replace('assets/js/trial.js"', f'assets/js/trial.js?v={TV}"'); stats['trial'] += 1
    if ON and '<body' in t and not rel.startswith('admin'):
        for a, b in TEXT:
            if a in t: t = t.replace(a, b); found[a] += 1
        if '<div class="plans plans4">' in t:
            t = t.replace('<div class="plans plans4">', SWITCH + '<div class="plans plans4">'); stats['switches'] += 1
        i = t.index('<body')
        head, body = t[:i], t[i:]
        body = body.replace('<body', '<body data-usd="1"', 1)
        if not rel.startswith(LEGAL):
            body, n = mark(body); stats['amounts'] += n
        t = head + body
    if t != t0: p.write_text(t, encoding='utf-8'); stats['pages'] += 1

print('currency.py: dollar prices', 'ON' if ON else 'off (set USD_PRICES=on in Netlify to show them)', stats)
if ON:
    for a, n in found.items():
        if not n: print('currency.py: text not found:', a[:60])
