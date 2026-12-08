/* Owner's admin page: sales, codes, daily counts, free credits, CSV. Talks to /api/admin with the ADMIN_PASSWORD. */
{
  const $ = id => document.getElementById(id);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const key = () => sessionStorage.getItem('rtbg.admin') || '';
  const call = async (body, raw) => {
    const r = await fetch('/api/admin', { method: 'POST', headers: { 'content-type': 'application/json', 'x-admin-key': key() }, body: JSON.stringify(body) });
    if (raw && r.ok) return r;
    const j = await r.json().catch(() => ({ error: 'Server error ' + r.status }));
    if (!r.ok) throw new Error(j.error || 'Error ' + r.status);
    return j;
  };
  const d = t => t ? new Date(t).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }) : '–';
  const money = (v, c) => v ? (c === 'USD' ? '$' : '₹') + (+v).toLocaleString('en-IN', { maximumFractionDigits: 2 }) : '–';
  const out = (el, html) => { $(el).innerHTML = html; };

  async function load() {
    out('adMsg', 'Loading…');
    try {
      const s = await call({ action: 'summary', days: +$('adDays').value });
      $('adLogin').classList.add('hidden'); $('adMain').classList.remove('hidden'); out('adMsg', '');
      const t = s.totals;
      out('adTotals', [['Sales', t.sales], ['Revenue ₹', money(t.INR, 'INR')], ['Revenue $', money(t.USD, 'USD')], ['Credit codes', t.codes], ['Unused credits', t.creditsLeft]]
        .map(([k, v]) => `<div class="card glass"><div class="lbl">${k}</div><b style="font-size:26px">${v || 0}</b></div>`).join(''));
      out('adDaysT', '<tr><th>Day</th><th>Visits</th><th>Removals</th><th>Free downloads</th><th>HD downloads</th><th>Sales</th><th>₹</th><th>$</th></tr>' +
        s.days.map(r => `<tr><td>${esc(r.day)}</td><td>${r.view}</td><td>${r.remove}</td><td>${r.download}</td><td>${r.hd}</td><td>${r.sales}</td><td>${r.INR ? money(r.INR, 'INR') : '–'}</td><td>${r.USD ? money(r.USD, 'USD') : '–'}</td></tr>`).join(''));
      out('adCodes', '<tr><th>Code</th><th>Bought</th><th>Pack</th><th>Used / total</th><th>Expires</th><th>Paid</th><th>Customer</th></tr>' +
        s.codes.map(c => `<tr><td><b>${esc(c.code)}</b></td><td>${d(c.created)}</td><td>${esc(c.pack)}${c.note ? ' · ' + esc(c.note) : ''}</td><td>${c.used} / ${c.credits}</td><td>${c.expired ? 'expired' : d(c.expires)}</td><td>${money(c.amount / 100, c.currency)}</td><td>${esc(c.email)}${c.contact ? '<br>' + esc(c.contact) : ''}</td></tr>`).join(''));
    } catch (e) { out('adMsg', esc(e.message)); if (/password|ADMIN_PASSWORD/.test(e.message)) { $('adLogin').classList.remove('hidden'); $('adMain').classList.add('hidden'); } }
  }
  $('adLoginF').addEventListener('submit', e => { e.preventDefault(); sessionStorage.setItem('rtbg.admin', $('adPw').value.trim()); $('adPw').value = ''; load(); });
  $('adDays').addEventListener('change', load);
  $('adRefresh').addEventListener('click', load);
  $('adOut').addEventListener('click', () => { sessionStorage.removeItem('rtbg.admin'); location.reload(); });
  $('adFindF').addEventListener('submit', async e => {
    e.preventDefault(); out('adFound', 'Looking…');
    try { const c = await call({ action: 'lookup', q: $('adQ').value });
      out('adFound', `<dl class="kv"><dt>Code</dt><dd><b>${esc(c.code)}</b></dd><dt>Credits left</dt><dd>${c.left} of ${c.total}</dd><dt>Expires</dt><dd>${c.expired ? 'expired ' : ''}${d(c.expires)}</dd><dt>Pack</dt><dd>${esc(c.pack)}</dd><dt>Bought</dt><dd>${d(c.created)}</dd><dt>Paid</dt><dd>${money((c.amount || 0) / 100, c.currency)}</dd><dt>Payment ID</dt><dd>${esc(c.paymentId || '–')}</dd><dt>Customer</dt><dd>${esc(c.email || '')} ${esc(c.contact || '')}</dd></dl>`);
    } catch (x) { out('adFound', esc(x.message)); }
  });
  $('adGiftF').addEventListener('submit', async e => {
    e.preventDefault(); out('adGift', 'Creating…');
    try { const c = await call({ action: 'grant', credits: $('adCr').value, months: $('adMo').value, note: $('adNote').value });
      const msg = `Your RemoveTheBG credit code: ${c.code} (${c.left} HD credits, valid until ${d(c.expires)}). Add it at https://removethebg.com/account/`;
      out('adGift', `<p>New code <b>${esc(c.code)}</b> with ${c.left} credits, valid until ${d(c.expires)}.</p><p style="margin-top:10px;display:flex;gap:10px;flex-wrap:wrap"><button class="btn btn-ghost btn-sm" type="button" id="adCopy">Copy message</button><a class="btn btn-primary btn-sm" target="_blank" rel="noopener" href="https://wa.me/?text=${encodeURIComponent(msg)}">Send on WhatsApp</a></p>`);
      $('adCopy').addEventListener('click', () => navigator.clipboard && navigator.clipboard.writeText(msg));
      load();
    } catch (x) { out('adGift', esc(x.message)); }
  });
  $('adCsv').addEventListener('click', async () => {
    try { const r = await call({ action: 'csv' }, true); const b = await r.blob(); const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'removethebg-codes-' + new Date().toISOString().slice(0, 10) + '.csv'; a.click(); }
    catch (x) { out('adMsg', esc(x.message)); }
  });
  if (key()) load();
}
