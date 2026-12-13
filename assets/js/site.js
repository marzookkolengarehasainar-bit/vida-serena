/* Vida Serena — site behaviour */
{
  // ── Settings ─────────────────────────────────────────────
  // Paste your form endpoint (Formspree, Zapier, Make, HubSpot, CRM webhook…).
  // Empty = leads are kept only in the visitor's browser (localStorage).
  const FORM_ENDPOINT = '';
  const ROOT = document.documentElement.dataset.root || '';
  const GUIDE_PDF = ROOT + 'guide/Vida-Serena-Dubai-Move-Blueprint.pdf';
  const GUIDE_WEB = ROOT + 'guide/blueprint.html';

  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const check = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>';

  // header shrink, back-to-top, reading progress
  const top = $('.top'), totop = $('.totop'), prog = $('.progress');
  const onScroll = () => {
    const y = scrollY;
    top && top.classList.toggle('scrolled', y > 10);
    totop && totop.classList.toggle('show', y > 800);
    if (prog) {
      const h = document.documentElement.scrollHeight - innerHeight;
      prog.style.transform = `scaleX(${h > 0 ? Math.min(1, y / h) : 0})`;
    }
  };
  addEventListener('scroll', onScroll, {passive: true}); onScroll();
  totop && totop.addEventListener('click', () => scrollTo({top: 0, behavior: reduce ? 'auto' : 'smooth'}));

  // mobile menu + dropdown
  const burger = $('.burger');
  burger && burger.addEventListener('click', () => {
    const open = document.body.classList.toggle('nav-open');
    burger.setAttribute('aria-expanded', open);
  });
  $$('.has-drop > button').forEach(b => b.addEventListener('click', () => {
    const li = b.parentElement, open = !li.classList.contains('open');
    li.classList.toggle('open', open); b.setAttribute('aria-expanded', open);
  }));
  $$('.menu a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('nav-open')));

  // reveal on scroll
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), {threshold: .14, rootMargin: '0px 0px -40px 0px'});
  $$('.reveal,.reveal-l,.steps,.nsteps,.bars').forEach(el => io.observe(el));
  // auto-stagger children of [data-stagger]
  $$('[data-stagger]').forEach(g => [...g.children].forEach((c, i) => { c.classList.add('reveal'); c.style.setProperty('--d', (i * .08) + 's'); io.observe(c); }));

  // counters
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target, end = +el.dataset.count, pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    cio.unobserve(el);
    if (reduce) { el.textContent = pre + end.toLocaleString() + suf; return; }
    const t0 = performance.now(), dur = 1600;
    const tick = t => { const p = Math.min(1, (t - t0) / dur), v = Math.round(end * (1 - (1 - p) ** 3));
      el.textContent = pre + v.toLocaleString() + suf; if (p < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  }), {threshold: .5});
  $$('[data-count]').forEach(el => cio.observe(el));

  // svg line-draw lengths
  $$('.draw path').forEach(p => { try { p.style.setProperty('--len', Math.ceil(p.getTotalLength())); } catch (e) {} });

  // leads
  const send = async (type, data) => {
    data.type = type; data.page = location.pathname; data.sent = new Date().toString();
    try { const k = 'vs-leads', a = JSON.parse(localStorage.getItem(k) || '[]'); a.push(data); localStorage.setItem(k, JSON.stringify(a)); } catch (e) {}
    if (FORM_ENDPOINT) { try { await fetch(FORM_ENDPOINT, {method: 'POST', headers: {'Content-Type': 'application/json', Accept: 'application/json'}, body: JSON.stringify(data)}); } catch (e) {} }
  };
  const guideBtns = `<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:6px"><a class="btn" href="${GUIDE_PDF}" target="_blank" rel="noopener">Download the PDF</a><a class="btn line" href="${GUIDE_WEB}" target="_blank" rel="noopener">Read online</a></div>`;
  const success = (title, text, extra = '') => `<div class="success"><div class="ic">${check}</div><h3>${title}</h3><p style="margin:0;color:var(--mute)">${text}</p>${extra}</div>`;
  $$('form[data-lead]').forEach(f => f.addEventListener('submit', async e => {
    e.preventDefault();
    const d = Object.fromEntries(new FormData(f)), kind = f.dataset.lead, name = esc(d.name || 'there');
    const btn = $('button[type=submit]', f); if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
    await send(kind, d);
    if (kind === 'newsletter') { f.innerHTML = '<p style="color:#4ADE80;margin:0;font-weight:600">Subscribed — thank you.</p>'; return; }
    f.outerHTML = kind === 'blueprint'
      ? success(`It's on its way, ${name}.`, 'Check your inbox in a few minutes. You can also get it right now:', guideBtns)
      : success(`Thank you, ${name}.`, 'A relocation manager will contact you within one business day with next steps.');
  }));

  // blog filters
  $$('.filters button').forEach(b => b.addEventListener('click', () => {
    $$('.filters button').forEach(x => x.setAttribute('aria-pressed', x === b));
    const c = b.dataset.cat;
    $$('.posts .post').forEach(p => p.classList.toggle('hide', c !== 'all' && p.dataset.cat !== c));
  }));

  // article table of contents highlight
  const tocLinks = $$('.toc nav a');
  if (tocLinks.length) {
    const heads = tocLinks.map(a => $(a.getAttribute('href'))).filter(Boolean);
    const tio = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) tocLinks.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
    }), {rootMargin: '-20% 0px -70% 0px'});
    heads.forEach(h => tio.observe(h));
  }

  // pathway finder
  const quiz = $('#quiz');
  if (quiz) {
    const Q = [
      {q: 'What best describes you?', k: 'role', o: ['Business owner or entrepreneur', 'Freelancer or consultant', 'Doctor or dentist', 'Nurse, pharmacist or allied health', 'Engineer, teacher or other licensed profession', 'Investor or property buyer']},
      {q: 'When would you like to move?', k: 'when', o: ['Within 3 months', 'In 3–6 months', 'In 6–12 months', 'Just exploring']},
      {q: 'Who is moving with you?', k: 'who', o: ['Just me', 'My partner', 'My partner and children']},
      {q: 'Where will your income come from?', k: 'income', o: ['My own business', 'A Dubai employer', 'Investments or remote income', 'Not sure yet']}
    ];
    const ans = {}; let i = 0;
    const plan = () => {
      const r = ans.role; let tag, title, time, steps, link;
      if (/Doctor/.test(r)) { tag = 'Professional licence route'; title = 'DHA licence + employment or Golden Visa'; time = 'Typically 3–6 months from file to licence'; link = 'services/healthcare-licensing.html';
        steps = ['Check your specialty against the DHA PQR — and whether you are exam-exempt', 'Start DataFlow verification now; it is the longest step', 'Approach Dubai facilities once your eligibility is issued']; }
      else if (/Nurse/.test(r)) { tag = 'Professional licence route'; title = 'DHA licence + employment visa'; time = 'Typically 3–5 months from file to licence'; link = 'services/healthcare-licensing.html';
        steps = ['Confirm your qualification and experience meet the PQR for your title', 'Complete DataFlow verification and book your Prometric assessment', 'Apply to Dubai hospitals and clinics with your eligibility']; }
      else if (/Engineer/.test(r)) { tag = 'Professional licence route'; title = 'Professional accreditation + employment visa'; time = 'Typically 2–4 months'; link = 'services/professional-licensing.html';
        steps = ['Identify the UAE body that licenses your profession', 'Attest your degree and prepare equivalency documents', 'Target employers — or a professional licence of your own']; }
      else if (/Investor/.test(r)) { tag = 'Investment route'; title = 'Golden Visa through investment'; time = 'Typically 4–8 weeks once the investment is in place'; link = 'services/golden-visa.html';
        steps = ['Confirm the Golden Visa threshold for your investment type', 'Structure the purchase or capital investment correctly', 'Apply for the 10-year visa and sponsor your family']; }
      else { tag = 'Company route'; title = /Freelancer/.test(r) ? 'Free zone freelance or consultancy licence' : 'Free zone or mainland company + investor visa'; time = 'Typically 2–6 weeks to licence and visa'; link = 'services/company-formation.html';
        steps = ['Choose the licence activity that matches how you earn', 'Pick the jurisdiction — free zone or mainland — based on your clients', 'Register the company, then process your investor visa and bank account']; }
      if (/children/.test(ans.who)) steps.push('Start school admissions early — popular schools fill months ahead');
      else if (/partner/.test(ans.who)) steps.push("Attest your marriage certificate for your partner's visa");
      return {tag, title, time, steps, link};
    };
    const render = () => {
      if (i >= Q.length) {
        const p = plan(); ans.result = p.title;
        quiz.innerHTML = `<div class="q-in result"><div class="qbar"><i style="width:100%"></i></div><span class="pill">${p.tag}</span><h3>${p.title}</h3>
          <p style="color:var(--mute)">${p.time}. Planned move: ${esc(ans.when.toLowerCase())}.</p>
          <ul class="ticks">${p.steps.map(s => `<li>${s}</li>`).join('')}</ul>
          <p><a class="link" href="${ROOT}${p.link}">Read the full guide to this route <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></p>
          <form class="form" id="qform" style="margin-top:22px;padding-top:22px;border-top:1px solid var(--line)"><p class="full" style="margin:0;font-weight:700;color:var(--ink)">Email me this plan + the Dubai Move Blueprint</p>
          <label>First name<input name="name" autocomplete="given-name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label>
          <button class="btn full" type="submit">Send my plan</button></form>
          <button class="back" id="redo">Start again</button></div>`;
        $('#redo').onclick = () => { i = 0; render(); };
        $('#qform').onsubmit = async e => {
          e.preventDefault(); const d = Object.fromEntries(new FormData(e.target)); Object.assign(d, ans);
          await send('pathway-finder', d);
          e.target.outerHTML = success(`Your plan is on its way, ${esc(d.name)}.`, 'Here is your copy of the Dubai Move Blueprint:', guideBtns);
        };
        return;
      }
      const s = Q[i];
      quiz.innerHTML = `<div class="q-in"><div class="qbar"><i style="width:${(i / Q.length) * 100}%"></i></div><div class="qstep">Question ${i + 1} of ${Q.length}</div><h3>${s.q}</h3>
        <div class="opts">${s.o.map((o, n) => `<button class="opt" data-n="${n}">${o}</button>`).join('')}</div>${i ? '<button class="back" id="prev">← Back</button>' : ''}</div>`;
      $$('.opt', quiz).forEach(b => b.onclick = () => { ans[s.k] = s.o[b.dataset.n]; i++; render(); });
      const pv = $('#prev'); if (pv) pv.onclick = () => { i--; render(); };
    };
    render();
  }

  // cost calculator (indicative planning ranges, AED)
  const calc = $('#calc');
  if (calc) {
    const P = {
      fz: {lic: [12500, 20000], visa: [3500, 7500], office: {flexi: [0, 0], office: [15000, 40000]}},
      ml: {lic: [18000, 30000], visa: [4000, 8000], office: {flexi: [8000, 15000], office: [25000, 60000]}}
    };
    const dep = [4000, 7000], bank = [0, 0], acct = [6000, 15000];
    const fmt = n => 'AED ' + Math.round(n).toLocaleString();
    const out = $('#est');
    const run = () => {
      const f = Object.fromEntries(new FormData(calc));
      const j = P[f.jur], v = +f.visas, d = +f.deps;
      $('#vOut').textContent = v; $('#dOut').textContent = d;
      const rows = [
        ['Licence & registration', j.lic],
        [`Visas (${v})`, j.visa.map(x => x * v)],
        ['Office / Ejari', j.office[f.office]],
        [`Family visas (${d})`, dep.map(x => x * d)]
      ];
      if (f.acct === 'yes') rows.push(['Accounting & tax filings (yr 1)', acct]);
      const lo = rows.reduce((a, r) => a + r[1][0], 0), hi = rows.reduce((a, r) => a + r[1][1], 0);
      out.innerHTML = `<h3>Estimated first-year cost</h3><div class="total">${fmt(lo)} – ${fmt(hi).replace('AED ', '')}</div>
        <ul>${rows.map(r => `<li><span>${r[0]}</span><b>${r[1][1] ? fmt(r[1][0]) + ' – ' + Math.round(r[1][1]).toLocaleString() : 'Included'}</b></li>`).join('')}</ul>
        <a class="btn white" href="${ROOT}contact.html" style="width:100%">Get an exact, itemised quote</a>
        <small>Indicative planning ranges based on 2026 published packages; excludes Vida Serena's fee, health insurance and housing. Exact fees depend on the free zone, activity and approvals.</small>`;
    };
    calc.addEventListener('input', run); run();
  }

  // year
  $$('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
}
