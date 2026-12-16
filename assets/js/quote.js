/* Vida Serena — instant quotation builder */
(() => {
  const root = document.getElementById('qb');
  if (!root) return;
  const P = JSON.parse(document.getElementById('prices').textContent);
  const WA = root.dataset.wa, BASE = document.documentElement.dataset.root || '';
  const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const aed = n => 'AED ' + Math.round(n).toLocaleString('en-US');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const item = {}; P.forEach(g => g.items.forEach(i => item[i.id] = i));

  // ── state ──
  const blank = () => ({q: {}, on: {}, acts: [], jur: 'mainland', name: ''});
  let S = blank();
  try { const h = location.hash.slice(1); if (h.startsWith('q=')) S = Object.assign(blank(), JSON.parse(decodeURIComponent(atob(h.slice(2))))); } catch (e) {}
  const ref = 'VS-Q' + new Date().toISOString().slice(2, 10).replace(/-/g, '') + '-' + Math.floor(1000 + Math.random() * 9000);
  const today = new Date(), valid = new Date(Date.now() + 30 * 864e5);
  const fmtD = d => d.toLocaleDateString('en-GB', {day: 'numeric', month: 'long', year: 'numeric'});

  // ── steppers & switches ──
  $$('.stepper', root).forEach(st => {
    const id = st.dataset.id, max = +st.dataset.max || 20, out = $('output', st);
    const set = v => { S.q[id] = Math.max(0, Math.min(max, v)); out.textContent = S.q[id]; render(); };
    out.textContent = S.q[id] || 0;
    $('.minus', st).onclick = () => set((S.q[id] || 0) - 1);
    $('.plus', st).onclick = () => set((S.q[id] || 0) + 1);
  });
  $$('.qgroup', root).forEach(g => {
    const id = g.dataset.group, sw = $('.switch input', g);
    sw.checked = !!S.on[id]; g.classList.toggle('open', sw.checked);
    sw.onchange = () => { S.on[id] = sw.checked; g.classList.toggle('open', sw.checked); render(); };
  });
  $$('input[name=pkg]', root).forEach(r => { r.checked = r.value === (S.pkg || 'mainland'); r.onchange = () => { S.pkg = r.value; render(); filterDefault(); }; });
  $$('input[type=checkbox][data-id]', root).forEach(c => { c.checked = !!S.q[c.dataset.id]; c.onchange = () => { S.q[c.dataset.id] = c.checked ? 1 : 0; render(); }; });

  // ── presets ──
  const PRESETS = {
    founder: {on: {company: 1, visa: 1, bank: 1}, pkg: 'mainland', q: {investor: 1, spouse: 1, children: 2, bank: 1, tax: 1, quota: 1}},
    doctor: {on: {medical: 1, visa: 1, attest: 1}, q: {medical: 1, spouse: 1, children: 1, uk: 3}},
    golden: {on: {golden: 1, visa: 1}, q: {golden: 1, spouse: 1, children: 2}},
    team: {on: {company: 1, visa: 1, bank: 1}, pkg: 'mainland', q: {investor: 1, first: 1, additional: 3, bank: 1, tax: 1, quota: 1}},
  };
  $$('[data-preset]', root).forEach(b => b.onclick = () => {
    const p = PRESETS[b.dataset.preset]; S = Object.assign(blank(), JSON.parse(JSON.stringify(p)), {acts: S.acts});
    $$('[data-preset]', root).forEach(x => x.setAttribute('aria-pressed', x === b));
    sync(); render();
  });
  $('#qReset').onclick = () => { S = blank(); $$('[data-preset]', root).forEach(x => x.setAttribute('aria-pressed', 'false')); sync(); render(); };
  function sync() {
    $$('.stepper', root).forEach(st => $('output', st).textContent = S.q[st.dataset.id] || 0);
    $$('.qgroup', root).forEach(g => { const on = !!S.on[g.dataset.group]; $('.switch input', g).checked = on; g.classList.toggle('open', on); });
    $$('input[name=pkg]', root).forEach(r => r.checked = r.value === (S.pkg || 'mainland'));
    $$('input[type=checkbox][data-id]', root).forEach(c => c.checked = !!S.q[c.dataset.id]);
    drawActs();
  }

  // ── line items ──
  function lines() {
    const L = [], add = (id, qty, note) => { const i = item[id]; if (qty > 0) L.push({name: i.name, qty, unit: i.price, total: i.price == null ? null : i.price * qty, label: i.label, note}); };
    if (S.on.company) {
      const pkg = S.pkg || 'mainland';
      if (pkg === 'freezone') L.push({name: 'Free zone company formation (' + (S.fz || 'DMCC / IFZA / Meydan') + ')', qty: 1, total: null, label: 'Quoted on request'});
      else add(pkg, 1);
      if (S.q.quota) add('quota', 1);
      if (S.acts.length) L.push({name: 'Business activities: ' + S.acts.map(a => a[2]).join('; '), qty: S.acts.length, total: null, label: 'Included', sub: true});
    }
    if (S.on.visa) ['investor', 'first', 'additional', 'spouse', 'children', 'parents'].forEach(id => add(id, S.q[id] || 0));
    if (S.on.golden) add('golden', 1);
    if (S.on.medical) add('medical', S.q.medical || 0);
    if (S.on.bank) { if (S.q.bank) add('bank', 1); add('tax', S.q.tax || 0); }
    if (S.on.attest) ['india', 'germany', 'uk', 'eu'].forEach(id => add(id, S.q[id] || 0));
    return L;
  }

  // ── quote sheet ──
  const sheet = $('#qsheet');
  function render() {
    const L = lines(), total = L.reduce((s, l) => s + (l.total || 0), 0), onReq = L.some(l => l.total == null && l.label === 'Quoted on request');
    const rows = L.map(l => `<tr${l.sub ? ' class="sub"' : ''}><td>${esc(l.name)}${l.qty > 1 && l.total != null ? `<small>${l.qty} × ${aed(l.unit)}</small>` : ''}</td><td>${l.total == null ? `<em>${esc(l.label || '')}</em>` : aed(l.total)}</td></tr>`).join('');
    $('.q-lines', sheet).innerHTML = rows || `<tr class="empty"><td colspan="2">Choose a service or start from a template to build your quotation.</td></tr>`;
    $('.q-total b', sheet).textContent = aed(total) + (onReq ? ' +' : '');
    $('.q-count').innerHTML = L.length ? `<small style="opacity:.7;font-weight:500">${L.length} item${L.length > 1 ? 's' : ''} · </small>${aed(total)}` : 'No items yet';
    $$('.q-act').forEach(b => b.disabled = !L.length);
    try { history.replaceState(null, '', '#q=' + btoa(encodeURIComponent(JSON.stringify(S)))); } catch (e) {}
    const f = $('#qForm'); if (f) f.elements.quote.value = summary(L, total);
  }
  $('.q-ref', sheet).textContent = ref;
  $('.q-date', sheet).textContent = fmtD(today);
  $('.q-valid', sheet).textContent = fmtD(valid);

  function summary(L = lines(), total = L.reduce((s, l) => s + (l.total || 0), 0)) {
    return `Vida Serena quotation ${ref}\n` + L.map(l => `• ${l.name}${l.qty > 1 && l.total != null ? ` (${l.qty} × ${aed(l.unit)})` : ''}: ${l.total == null ? l.label : aed(l.total)}`).join('\n') + `\nEstimated total: ${aed(total)}\nLink: ${location.href}`;
  }
  $('#qPrint').onclick = () => window.print();
  $('#qWa').onclick = () => window.open(`https://wa.me/${WA}?text=${encodeURIComponent('Hello Vida Serena, I would like to proceed with this quotation:\n\n' + summary())}`, '_blank', 'noopener');
  $('#qCopy').onclick = async e => { try { await navigator.clipboard.writeText(location.href); e.currentTarget.textContent = 'Link copied'; } catch (_) {} };

  // ── activity finder ──
  let ACT = null, auth = 'DET mainland';
  const box = $('#actQ'), res = $('#actRes');
  async function load() {
    if (ACT) return ACT;
    res.innerHTML = '<li class="muted">Loading 6,600+ activities…</li>';
    ACT = await (await fetch(BASE + 'assets/data/activities.json')).json();
    return ACT;
  }
  function filterDefault() {
    const pkg = S.pkg || 'mainland';
    auth = pkg === 'freezone' ? (S.fz && S.fz !== 'DMCC / IFZA / Meydan' ? S.fz : 'DMCC') : 'DET mainland';
    $$('#actAuth button').forEach(b => b.setAttribute('aria-pressed', b.dataset.a === auth));
    if (box.value) search();
  }
  $$('#actAuth button').forEach(b => b.onclick = () => {
    auth = b.dataset.a; $$('#actAuth button').forEach(x => x.setAttribute('aria-pressed', x === b));
    if ((S.pkg || 'mainland') === 'freezone' && auth !== 'DET mainland') { S.fz = auth; render(); }
    search();
  });
  async function search() {
    const q = box.value.trim().toLowerCase();
    if (q.length < 2) { res.innerHTML = '<li class="muted">Type at least two letters — e.g. “consultancy”, “clinic”, “e-commerce”, “trading”.</li>'; return; }
    const A = await load(), words = q.split(/\s+/);
    const hits = A.filter(a => a[0] === auth && words.every(w => a[2].toLowerCase().includes(w) || a[1].includes(w)))
      .map(a => { const n = a[2].toLowerCase(); return [n.startsWith(q) ? 0 : n.includes(q) ? 1 : n.startsWith(words[0]) ? 2 : 3, a]; }).sort((x, y) => x[0] - y[0] || x[1][2].length - y[1][2].length).map(x => x[1]).slice(0, 40);
    res.innerHTML = hits.length ? hits.map((a, i) => {
      const on = S.acts.some(s => s[0] === a[0] && s[1] === a[1]);
      return `<li><div><b>${esc(a[2])}</b><span>${esc(a[0])} · ${esc(a[1])}${a[3] ? ' · ' + esc(a[3]) : ''}${a[4] ? ` · <em>Approval: ${esc(a[4])}</em>` : ''}</span></div><button type="button" data-i="${A.indexOf(a)}" ${on ? 'disabled' : ''}>${on ? 'Added' : '+ Add'}</button></li>`;
    }).join('') : `<li class="muted">No ${esc(auth)} activity matches “${esc(q)}”. Try a shorter word or another authority.</li>`;
  }
  let t; box.addEventListener('input', () => { clearTimeout(t); t = setTimeout(search, 120); });
  box.addEventListener('focus', load, {once: true});
  res.addEventListener('click', e => {
    const b = e.target.closest('button[data-i]'); if (!b) return;
    const a = ACT[+b.dataset.i]; if (S.acts.length >= 10) return;
    S.acts.push(a); if (!S.on.company) { S.on.company = true; sync(); }
    b.disabled = true; b.textContent = 'Added'; drawActs(); render();
  });
  function drawActs() {
    const ul = $('#actSel');
    ul.innerHTML = S.acts.map((a, i) => `<li>${esc(a[2])} <small>${esc(a[0])}</small><button type="button" aria-label="Remove ${esc(a[2])}" data-r="${i}">×</button></li>`).join('');
    $('#actNone').hidden = !!S.acts.length;
  }
  $('#actSel').addEventListener('click', e => { const b = e.target.closest('[data-r]'); if (!b) return; S.acts.splice(+b.dataset.r, 1); drawActs(); render(); if (box.value) search(); });

  drawActs(); filterDefault(); render();
})();
