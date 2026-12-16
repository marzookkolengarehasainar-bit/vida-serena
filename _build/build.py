"""Builds the Vida Serena static site.  Run:  python _build/build.py"""
from pathlib import Path
import html, sys
sys.path.insert(0, str(Path(__file__).parent))
from services import SERVICES, BY_SLUG
from blog import POSTS

ROOT = Path(__file__).resolve().parent.parent

# ── Business details (edit these, then rebuild) ─────────────────────────────
PHONE = "+971 50 000 0000"
WHATSAPP = "971500000000"
EMAIL = "hello@vidaserena.ae"
ADDRESS = "Dubai, United Arab Emirates"
HOURS = "Monday–Friday, 9:00–18:00 (GST)"
DOMAIN = "https://www.vidaserena.ae"

# ── Icons ───────────────────────────────────────────────────────────────────
I = {
 "building": '<path d="M3 21h18"/><path d="M5 21V7l7-4 7 4v14"/><path d="M9 21v-4h6v4"/><path d="M9 9h.01M15 9h.01M9 13h.01M15 13h.01"/>',
 "steth": '<path d="M6 3v6a6 6 0 0 0 12 0V3"/><path d="M4 3h4M16 3h4"/><path d="M12 15v2a4 4 0 0 0 8 0v-2"/><circle cx="20" cy="13" r="2"/>',
 "badge": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="11" r="2.5"/><path d="M6 16c.8-1.5 2-2 3-2s2.2.5 3 2M14 9h4M14 13h4"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.5 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 "passport": '<rect x="5" y="2" width="14" height="20" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 17h6"/>',
 "bank": '<path d="M3 10h18L12 4z"/><path d="M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18"/>',
 "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 "school": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/>',
 "calc": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h8"/>',
 "file": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "up": '<path d="m6 15 6-6 6 6"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c.8-3.5 3.6-5.5 7-5.5s6.2 2 7 5.5"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14.5c2.4.2 4.3 1.8 5 4.5"/>',
 "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-6"/>',
 "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2M2 13h20"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 "chat": '<path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.4A8.4 8.4 0 1 1 21 11.5z"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 8v4M12 16h.01"/>',
 "id": '<rect x="2" y="5" width="20" height="14" rx="2"/><circle cx="8" cy="12" r="2.5"/><path d="M14 10h4M14 14h4"/>',
 "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
}
def ic(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'
ARROW = ic("arrow")

MARK = '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M10 62V30a22 22 0 0 1 44 0v32z" fill="#1F5C46"/><circle cx="32" cy="41" r="10" fill="#E07650"/><rect x="11" y="41" width="42" height="21" fill="#1F5C46"/><path d="M18 46.5h28M22 51.5h20M26 56.5h12" stroke="#FFF" stroke-width="2.6" stroke-linecap="round"/></svg>'
MARK_W = MARK.replace('#1F5C46', '#FFFFFF').replace('#FFF"', '#1E2421"')
def U(i, w=900, h=None):
    return f"~/assets/img/{i}-{w}{f'x{h}' if h else ''}.jpg"
PIMG = {"free-zone-vs-mainland-dubai": "1450101499163-c8848c66ca85", "dha-licence-for-doctors": "1559839734-2b71ea197ec2", "uae-golden-visa-guide": "1582672060674-bc2bd808a8b5", "dubai-company-setup-costs": "1554224155-6726b3ff858f", "moving-to-dubai-with-family": "1511895426328-dc8714191300", "uae-corporate-tax-small-business": "1517048676732-d65bc937f952"}

SKY = "M0 262H24V214H48V236H62V180H92V222H108V158L122 146L136 158V214H154V196H170V128H176V70L180 18L184 70V128H190V196H206V226H220V170Q248 182 252 226H266V190H292V230H306V160H330V214H346V200H372V238H400"

_cid = [0]
TONES = [("#0B1B33", "#1D4ED8", 470), ("#071326", "#2563EB", 300), ("#11284A", "#1E40AF", 520), ("#0B1B33", "#3B82F6", 380), ("#071326", "#1D4ED8", 250), ("#11284A", "#2563EB", 440)]
def cover(tone, icon):
    _cid[0] += 1; n = _cid[0]; a, b, sx = TONES[tone % len(TONES)]
    return f'''<svg viewBox="0 0 640 360" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="cg{n}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><pattern id="cp{n}" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#fff" stroke-opacity=".07"/></pattern></defs>
<rect width="640" height="360" fill="url(#cg{n})"/><rect width="640" height="360" fill="url(#cp{n})"/>
<circle cx="{sx}" cy="262" r="66" fill="#F59E0B"/>
<path transform="translate(0 -80) scale(1.6)" d="{SKY}V320H0Z" fill="#071326"/>
<path transform="translate(0 -80) scale(1.6)" d="{SKY}" fill="none" stroke="#93C5FD" stroke-opacity=".5" stroke-width=".8"/>
<g transform="translate(48 134)"><rect width="84" height="84" rx="20" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".28"/><g transform="translate(18 18) scale(2)" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{I[icon]}</g></g></svg>'''

# ── Layout ──────────────────────────────────────────────────────────────────
def head(title, desc, r, path):
    canon = DOMAIN + "/" + path.replace("index.html", "")
    return f'''<!DOCTYPE html>
<html lang="en" data-root="{r}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:site_name" content="Vida Serena">
<meta name="theme-color" content="#1F5C46">
<link rel="icon" href="{r}assets/logos/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
'''

def header(r, active):
    drop = "".join(f'<a href="{r}services/{s["slug"]}.html"><span class="ic">{ic(s["icon"])}</span><span><b>{s["name"]}</b><span>{s["blurb"]}</span></span></a>' for s in SERVICES)
    drop += f'<a href="{r}services/index.html"><span class="ic">{ic("compass")}</span><span><b>All services</b><span>Compare every service and both relocation routes.</span></span></a>'
    def item(href, label, key):
        cur = ' aria-current="page"' if active == key else ""
        return f'<li><a href="{r}{href}"{cur}>{label}</a></li>'
    return f'''<a href="#main" class="sr" style="position:absolute;left:-9999px">Skip to content</a>
<header class="top"><div class="hrow1"><div class="wrap"><a class="brand" href="{r}index.html">{MARK_W}<span>Vida Serena</span></a>
<div class="hinfo"><div><i>{ic("clock")}</i><span>Open Monday–Friday<b>9:00–18:00 (GST)</b></span></div><div class="hide-m"><i>{ic("mail")}</i><span>Email<b><a href="mailto:{EMAIL}">{EMAIL}</a></b></span></div><div><i>{ic("phone")}</i><span>Call us<b><a href="tel:{PHONE.replace(' ','')}">{PHONE}</a></b></span></div></div>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i></button></div></div>
<div class="hrow2"><div class="wrap"><nav aria-label="Main">

<ul class="menu">
<li class="has-drop"><button aria-expanded="false">Services {ic("chev","chev")}</button><div class="drop">{drop}</div></li>
{item("how-it-works.html","How it works","how")}
{item("costs.html","Pricing","costs")}
{item("blog/index.html","Insights","blog")}
{item("about.html","About","about")}
{item("contact.html","Contact","contact")}
<li class="m-cta"><a class="btn" href="{r}contact.html">Book A Consultation</a><div><a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{ic("chat")}WhatsApp</a><a href="tel:{PHONE.replace(' ','')}">{ic("phone")}Call us</a><a href="mailto:{EMAIL}">{ic("mail")}Email</a></div><p>{ic("clock")}Monday–Friday · 9:00–18:00 (GST)</p></li>
</ul>
<div class="cta"><a class="soc" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic("chat")}</a><a class="soc" href="tel:{PHONE.replace(' ','')}" aria-label="Call">{ic("phone")}</a><a class="soc" href="mailto:{EMAIL}" aria-label="Email">{ic("mail")}</a><a class="btn" href="{r}contact.html">Book A Consultation</a></div>

</nav></div></div></header>
<main id="main">
'''

def footer(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    return f'''</main>
<footer class="foot"><div class="wrap">
<div class="foot-top">
<div><a class="brand" href="{r}index.html">{MARK_W}<span>Vida Serena</span></a>
<p style="max-width:380px">Relocation, company formation and professional licensing for founders, investors and licensed professionals building a new life in Dubai.</p>
<p class="nl">Sign up for our newsletter</p>
<form class="news" data-lead="newsletter"><input name="email" type="email" placeholder="Your email" required aria-label="Email"><button class="btn sm" type="submit">Subscribe</button></form></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Company</h4><ul><li><a href="{r}about.html">About us</a></li><li><a href="{r}how-it-works.html">How it works</a></li><li><a href="{r}costs.html">Instant quotation</a></li><li><a href="{r}pathway-finder.html">Pathway finder</a></li><li><a href="{r}blog/index.html">Insights</a></li><li><a href="{r}free-guide.html">Free guide</a></li><li><a href="{r}faq.html">FAQ</a></li><li><a href="{r}privacy.html">Privacy policy</a></li></ul></div>
<div><h4>Get in touch</h4><ul class="cl"><li>{ic("phone")}<a href="tel:{PHONE.replace(' ','')}">{PHONE}</a></li><li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{ic("clock")}{HOURS}</li><li>{ic("pin")}{ADDRESS}</li></ul>
<p style="margin-top:20px"><a class="btn sm" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{ic("chat")} WhatsApp us</a></p></div>
</div>
<div class="foot-bot"><span>© <span data-year>2026</span> Vida Serena. All rights reserved.</span>
<p>Vida Serena is a private relocation advisory. Licences, visas and Golden Visas are issued solely by the relevant UAE authorities; we prepare and manage applications but cannot guarantee approval. Content on this site is general guidance, not legal or tax advice.</p></div>
</div></footer>
<a class="wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic("chat")}</a>
<button class="totop" aria-label="Back to top">{ic("up")}</button>
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
'''

def page(path, title, desc, body, active=None, pre=""):
    r = "../" * path.count("/")
    out = head(title, desc, r, path) + pre + header(r, active) + body.replace("~/", r) + footer(r)
    for k in I:
        out = out.replace(f"%ICON_{k}%", ic(k))
    f = ROOT / path; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(out, encoding="utf-8")
    PAGES.append(path)
PAGES = []

# ── Shared blocks ───────────────────────────────────────────────────────────
def phero(crumbs, h1, lede, actions="", side=""):
    cr = "".join(f'<li><a href="~/{h}">{t}</a></li>' if h else f"<li>{t}</li>" for t, h in crumbs)
    grid_open, grid_close = ('<div class="phero-grid"><div>', f'</div>{side}</div>') if side else ("<div>", "</div>")
    return f'''<section class="phero"><div class="wrap">{grid_open}<ol class="crumbs">{cr}</ol><h1 class="hero-anim">{h1}</h1><p class="lede">{lede}</p>{f'<div class="actions">{actions}</div>' if actions else ""}{grid_close}</div></section>'''

def cta_band(title="Ready to plan your move?", text="Book a free 30-minute consultation. You'll leave with a clear route, a realistic timeline and an itemised quote.", soft=False):
    return f'''<section{' class="soft"' if soft else ''}><div class="wrap"><div class="cta-band reveal"><div><h2>{title}</h2><p>{text}</p></div><div class="actions"><a class="btn white" href="~/contact.html">Book a consultation {ARROW}</a><a class="btn line" href="~/pathway-finder.html">Find my pathway</a></div></div></div></section>'''

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details class="reveal"><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in items) + "</div>"

def steps_html(steps, cls=""):
    return f'<ol class="steps {cls}">' + "".join(f"<li><b>{t}</b><p>{p}</p><em>{e}</em></li>" for t, p, e in steps) + "</ol>"

def post_card(p, r="~/", feature=False):
    return f'''<a class="post{' feature' if feature else ''}" data-cat="{p["cat"]}" href="{r}blog/{p["slug"]}.html"><div class="cover"><img src="{U(PIMG[p["slug"]], 900, 600)}" alt="" loading="lazy"></div><div class="body"><div class="tagline"><b>{p["cat"]}</b><span>{p["read"]}</span></div><h3>{p["title"]}</h3><p>{p["excerpt"]}</p><span class="link">Read more {ARROW}</span></div></a>'''

def lead_form(kind="consultation", button="Request my consultation"):
    if kind == "blueprint":
        return f'''<form class="form" data-lead="blueprint"><label>First name<input name="name" autocomplete="given-name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label>
<label class="full">I'm most interested in<select name="interest"><option>Setting up a company</option><option>Healthcare licensing (DHA)</option><option>Other professional licence</option><option>Golden Visa / investment</option><option>Not sure yet</option></select></label>
<button class="btn full" type="submit">Send me the blueprint {ARROW}</button><p class="fine full">Free. We'll also send occasional relocation insights — unsubscribe any time.</p></form>'''
    return f'''<form class="form" data-lead="consultation"><label>Full name<input name="name" autocomplete="name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone / WhatsApp<input name="phone" type="tel" autocomplete="tel"></label><label>Current country<input name="country" autocomplete="country-name"></label>
<label class="full">How can we help?<select name="route"><option>Company formation</option><option>Doctor / healthcare licence</option><option>Other professional licence</option><option>Golden Visa</option><option>Residence &amp; family visas</option><option>Banking &amp; tax</option><option>Relocation &amp; settling</option><option>Not sure yet</option></select></label>
<label class="full">Tell us about your plans<textarea name="message" placeholder="Your profession or business, who is moving, your ideal timing…"></textarea></label>
<button class="btn full" type="submit">{button} {ARROW}</button><p class="fine full">We reply within one business day. Your details are only used to respond to your enquiry.</p></form>'''

BOOK = f'<div class="book reveal" aria-hidden="true">{MARK_W}<svg class="lines" viewBox="0 0 200 200"><circle cx="100" cy="100" r="98" fill="none" stroke="#fff"/><circle cx="100" cy="100" r="70" fill="none" stroke="#fff"/><circle cx="100" cy="100" r="42" fill="none" stroke="#fff"/></svg><h3>The Dubai Move Blueprint</h3><p>2027 edition · Free guide</p></div>'

def blueprint_band():
    return f'''<section class="sky"><div class="wrap split">
<div>{BOOK}</div>
<div class="reveal"><h2>The Dubai Move Blueprint</h2><p class="lede">The plain-English relocation guide we give every client before their first call.</p>
<ul class="ticks"><li>Free zone vs mainland — which one your business really needs</li><li>The DHA licensing roadmap for doctors and healthcare professionals</li><li>Realistic cost ranges and a 90-day move timeline</li><li>The complete document checklist — and seven costly mistakes</li></ul>
<div class="panel" style="margin-top:24px">{lead_form("blueprint")}</div></div>
</div></section>'''

FLAGS = {
 "uk": '<svg class="fl" viewBox="0 0 60 30" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="60" height="30" fill="#012169"/><path d="M0 0l60 30M60 0L0 30" stroke="#fff" stroke-width="6"/><path d="M0 0l60 30M60 0L0 30" stroke="#C8102E" stroke-width="2"/><path d="M30 0v30M0 15h60" stroke="#fff" stroke-width="10"/><path d="M30 0v30M0 15h60" stroke="#C8102E" stroke-width="6"/></svg>',
 "in": '<svg class="fl" viewBox="0 0 90 60" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="90" height="20" fill="#FF9933"/><rect y="20" width="90" height="20" fill="#fff"/><rect y="40" width="90" height="20" fill="#138808"/><circle cx="45" cy="30" r="8" fill="none" stroke="#000080" stroke-width="1.4"/><circle cx="45" cy="30" r="1.6" fill="#000080"/><path d="M45 22v16M37 30h16M39.3 24.3l11.4 11.4M50.7 24.3 39.3 35.7" stroke="#000080" stroke-width=".7"/></svg>',
 "pk": '<svg class="fl" viewBox="0 0 90 60" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="90" height="60" fill="#01411C"/><rect width="22.5" height="60" fill="#fff"/><circle cx="56" cy="30" r="15" fill="#fff"/><circle cx="60.5" cy="26" r="13.5" fill="#01411C"/><path d="M66 17l1.6 4.4 4.7.1-3.7 2.9 1.4 4.5-4-2.7-3.9 2.7 1.3-4.5-3.7-2.9 4.7-.1z" fill="#fff"/></svg>',
}

def build_home():
    tab = lambda s, on="": f'<a class="{on}" href="~/services/{s["slug"]}.html"><i>{ic(s["icon"])}</i><span><b>{s["name"]}</b>{s["blurb"]}</span></a>'
    trio = tab(BY_SLUG["company-formation"], "on") + tab(BY_SLUG["healthcare-licensing"]) + tab(BY_SLUG["golden-visa"])
    also = "".join(f'<a href="~/services/{x}.html">{ic(BY_SLUG[x]["icon"])}{BY_SLUG[x]["name"]}</a>' for x in ["professional-licensing", "residence-visas", "banking-tax", "attestation", "relocation"]) + f'<a href="~/costs.html">{ic("calc")}Instant quotation</a>'
    names = ["DMCC", "IFZA", "Meydan Free Zone", "Dubai South", "DET Mainland", "Dubai Health Authority", "MOHAP", "DoH Abu Dhabi", "ICP", "GDRFA", "Federal Tax Authority"]
    icons = ["building", "building", "building", "building", "building", "steth", "steth", "steth", "passport", "passport", "bank"]
    strip = "".join(f'<span>{ic(i)}{n}</span>' for n, i in zip(names, icons)) * 2
    feats = [("shield", "Eligibility first", "We confirm you qualify before you pay for a single application."),
             ("calc", "Itemised quotes", "Government fees and our fee shown separately, in writing."),
             ("users", "One manager", "A single named contact from first call to move-in day."),
             ("home", "Family included", "Spouse and children's visas, schools and housing planned together.")]
    feat_html = "".join(f'<div class="feat{" on" if n == 0 else ""}"><div class="t"><h3>{t}</h3><i>{ic(i)}</i></div><p>{d}</p></div>' for n, (i, t, d) in enumerate(feats))
    flags = [("uk", "United Kingdom", "Many UK specialist qualifications are exam-exempt under the DHA PQR"),
             ("in", "India", "Degree attestation via state, MEA and the UAE embassy, planned up front"),
             ("pk", "Pakistan", "HEC verification and MOFA attestation sequenced to avoid delays")]
    flag_html = "".join(f'<a class="flag" href="~/pathway-finder.html"><div class="f">{FLAGS[k]}<span class="go">{ARROW}</span></div><b>{n}</b><span>{d}</span></a>' for k, n, d in flags)
    nsteps = [("chat", "Free consultation", "30 minutes with a relocation manager to understand your profession, business and family."),
              ("file", "Written plan and quote", "Your route, documents, milestones and an itemised quote — within three business days."),
              ("passport", "Licence, company and visas", "We prepare and file everything, then track each approval with you weekly."),
              ("home", "Settle into Dubai", "Bank account, Emirates ID, home, schools and the first 30 days sorted.")]
    nsteps_html = "".join(f'<li><i>{ic(i)}</i><div><b>{t}</b><p>{d}</p></div></li>' for i, t, d in nsteps)
    who = [("briefcase", "Founders & consultants", "Company route", "You run a business or consultancy and want a Dubai base, a residence visa for yourself and visas for your family.", "company-formation", "Explore company setup"),
           ("steth", "Doctors & clinicians", "Professional route", "You're a physician, dentist, nurse or allied health professional and want to practise in Dubai under a DHA licence.", "healthcare-licensing", "Explore DHA licensing"),
           ("star", "Investors & families", "Long-term residency", "You're investing in property or a business and want 10-year residency and a smooth move for the whole family.", "golden-visa", "Explore the Golden Visa")]
    who_html = "".join(f'<a class="who" href="~/services/{l}.html"><div class="top-row"><i>{ic(i)}</i><div><h3>{t}</h3><small>{k}</small></div></div><p>{d}</p><span class="link">{c} {ARROW}</span></a>' for i, t, k, d, l, c in who)
    sky = '<svg class="skyline" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 120V84h40V60h28v30h22V44h34v40h18V24h30v60h16V70h22V52h20v18h24V36h14V12l6-12 6 12v24h14v48h26V58h32v26h18V40h26v44h20V64h30v20h16V30l8-6 8 6v54h22V56h26v28h20V46h18v38h26V68h30V40h24v44h16V20h12V4l5-4 5 4v16h12v64h20V54h28v30h18V62h34v22h22V36h26v48h20V58h18V30h20v54h24V66h28v18h22V48h30v36h18V20l10-8 10 8v64h24V56h26v28h20V40h28v44h22V64h30v20h20V44h26v40h40V120z"/></svg>'
    body = f'''
<section class="hero"><div class="wrap"><div class="h-grid">
<div class="h-copy">
<span class="label anim">Dubai relocation advisory</span>
<h1 class="anim" style="--d:.06s">Move to Dubai with your <span>company</span> or your <span>career</span></h1>
<p class="lede anim" style="--d:.12s">Company formation, DHA licensing, Golden Visa and family visas — planned and managed by one team, so you can settle in Dubai without the guesswork.</p>
<div class="start anim" style="--d:.18s"><div class="faces"><img src="{U("1518684079-3c830dcef090", 120, 120)}" alt=""><img src="{U("1582672060674-bc2bd808a8b5", 120, 120)}" alt=""><img src="{U("1512453979798-5ea266f8880c", 120, 120)}" alt=""><b>+</b></div><a class="btn mint" href="~/pathway-finder.html">Let's Get Started</a></div>
<div class="glance anim" style="--d:.24s"><strong>0%</strong><div><h4>Personal income tax</h4><span>on salaries in the UAE — plus 100% foreign ownership for most businesses</span></div></div>
</div>
<div class="h-photo anim" style="--d:.1s"><div class="rings" aria-hidden="true"></div><div class="disc"><img src="{U("1612349317150-e413f6a5b16d", 700, 950)}" alt="A doctor in a white coat, smiling"></div></div>
<div class="h-side anim" style="--d:.2s">
<div><h4><i>{ic("compass")}</i>Our services</h4><div class="svc-mini">{"".join(f'<a href="~/services/{s["slug"]}.html">{s["name"]}</a>' for s in SERVICES[:5])}</div></div>
<div><h4>Explore Dubai</h4><div class="gal"><a href="~/services/golden-visa.html"><img src="{U("1546412414-e1885259563a", 300, 320)}" alt="Burj Al Arab"><small>Golden Visa</small><span>{ARROW}</span></a><a href="~/blog/moving-to-dubai-with-family.html"><img src="{U("1526495124232-a04e1849168c", 300, 320)}" alt="Dubai skyline at night"><small>Living here</small><span>{ARROW}</span></a></div></div>
</div>
</div></div></section>

<div class="strip"><div class="wrap"><div class="bar"><b>Free zones &amp; authorities we prepare files for</b><div class="view"><div class="track">{strip}</div></div></div></div></div>

<section><div class="wrap about">
<div class="reveal"><span class="label">About us</span><h2>Relocation to Dubai, planned properly from day one</h2>
<div class="about-body">
<div class="vm"><div><i>{ic("target")}</i><h4>Our promise</h4><p>An honest route and a written plan before you spend on applications.</p></div><div><i>{ic("compass")}</i><h4>Our approach</h4><p>One team for licence, visa, bank, home and school.</p></div></div>
<div><p>Almost every move to Dubai starts in one of two places: a company you own, or a professional licence that lets you practise here. We run both routes end to end — and plan your family's move alongside.</p><a class="btn" href="~/about.html">Learn more {ARROW}</a></div>
</div></div>
<div class="ph reveal" style="--d:.1s"><img src="{U("1551836022-d5d88e9218df", 900, 720)}" alt="A relocation consultation in progress" loading="lazy"><div class="tag"><i>{ic("phone")}</i><span><b>Free 30-minute consultation</b>with a relocation manager</span></div></div>
</div></section>

<section style="padding-top:0"><div class="wrap why">
<div class="ph reveal"><img src="{U("1600880292203-757bb62b4baf", 800, 880)}" alt="Clients celebrating with their advisor" loading="lazy"></div>
<div><div class="why-head reveal"><div><span class="label">Why choose us</span><h2>Four reasons people trust us with their move</h2><p style="margin:0">Dubai rewards people who plan well. We make sure the decisions that matter are made early — and made right.</p></div><a class="btn" href="~/how-it-works.html">How it works {ARROW}</a></div>
<div class="feats reveal" style="--d:.1s">{feat_html}</div></div>
</div></section>

{sky}
<section class="soft" style="padding-top:64px"><div class="wrap">
<div class="sec-head center reveal"><span class="label">Our services</span><h2>Company setup, licensing and visas under one roof</h2><p class="lede">Choose a single service or let us run your entire relocation — from trade licence or DHA file to Emirates ID, bank account and school places.</p></div>
<div class="trio reveal"><div class="tabs">{trio}</div>
<div class="ph"><img src="{U("1521791136064-7986c2920216", 1000, 800)}" alt="Handshake after signing" loading="lazy"></div>
<div class="nums"><div><b>0%</b><span>Personal income tax</span></div><div><b>100%</b><span>Foreign ownership</span></div><div><b>10 yrs</b><span>Golden Visa residency</span></div></div></div>
<div class="also reveal">{also}</div>
</div></section>

<section><div class="wrap countries">
<div class="flags reveal">{flag_html}</div>
<div class="reveal" style="--d:.1s"><span class="label">Where you're moving from</span><h2>Your country shapes your file</h2><p>Attestation chains, licensing equivalence and document rules depend on where you studied and qualified. We plan for your country's specifics from the first call — wherever you're coming from.</p><a class="btn" href="~/pathway-finder.html">Check my route {ARROW}</a></div>
</div></section>

<section style="padding-top:0"><div class="wrap proc">
<div class="reveal"><span class="label">How it works</span><h2>Four steps from first call to your new life</h2><p>One relocation manager, a written plan and real dates. We handle the government processes; you make the decisions.</p>
<div class="formbox" style="margin-top:28px"><h4>{ic("info")}Book your free consultation</h4><div class="inner">{lead_form()}</div></div></div>
<ol class="nsteps">{nsteps_html}</ol>
</div></section>

<section style="padding-top:0"><div class="wrap">
<div class="sec-head center reveal"><span class="label">Who we help</span><h2>Built around your situation</h2><p class="lede">Most of our clients fit one of three journeys. Yours will have its own written plan.</p></div>
<div class="band reveal"><div class="grid g3">{who_html}</div></div>
</div></section>

<section class="soft" id="finder"><div class="wrap quiz-wrap">
<div class="reveal"><span class="label">Pathway finder</span><h2>Which route fits you?</h2><p class="lede">Answer four quick questions to get your recommended route, a realistic timeline and your first three steps.</p>
<ul class="ticks" style="margin-top:24px"><li>Takes under a minute</li><li>Personalised to your profession and family</li><li>Unlocks the free Dubai Move Blueprint</li></ul></div>
<div class="panel quiz reveal" id="quiz" aria-live="polite" style="--d:.1s"></div>
</div></section>

<section><div class="wrap">
<div class="head-row reveal"><div><span class="label">Questions</span><h2>Frequently asked questions</h2></div><div><p>Straight answers about company setup, healthcare licensing, visas and costs. Can't find yours? Ask us directly.</p><a class="btn" href="~/faq.html">See all questions {ARROW}</a></div></div>
<div class="faq-area"><div class="call reveal"><img src="{U("1526495124232-a04e1849168c", 700, 900)}" alt="" loading="lazy"><div><h3>Didn't find the question you needed?</h3><p>Talk to a relocation manager — the first call is free.</p><a href="tel:{PHONE.replace(" ", "")}"><i>{ic("phone")}</i><span>Call us now<b>{PHONE}</b></span></a></div></div>
<div class="reveal" style="--d:.1s">{faq_html(GENERAL_FAQ[:6])}</div></div>
</div></section>

<section class="soft"><div class="wrap">
<div class="sec-head center reveal"><span class="label">Insights</span><h2>Vida Serena latest guides</h2><p class="lede">Practical, up-to-date guides on moving, working and living in Dubai.</p></div>
<div class="posts" data-stagger>{"".join(post_card(p) for p in POSTS[:3])}</div>
</div></section>

{blueprint_band()}
'''
    page("index.html", "Vida Serena — Relocate to Dubai: company formation, DHA licensing & visas", "Vida Serena helps founders, investors, doctors and licensed professionals relocate to Dubai — company formation, DHA healthcare licensing, Golden Visa, family visas, banking and settling in.", body)


GENERAL_FAQ = [
 ("Can I own 100% of my company in Dubai?", "Yes. Free zone companies allow full foreign ownership, and since 2021 most mainland activities do too. A small number of strategic activities still have conditions — we check yours on the first call."),
 ("Free zone or mainland — which do I need?", "Free zones are faster and lighter to set up and suit consultancies, online businesses and international trade. Mainland lets you trade directly with UAE customers and bid for government work. Your customer base usually decides it."),
 ("I'm a doctor. Do I need to sit the DHA exam?", "Most applicants sit a computer-based assessment through Prometric. Some specialists with recognised qualifications from certain countries are exempt under the PQR. We review your file before you pay for anything."),
 ("Can my company sponsor my family?", "Yes. Once you hold an investor visa you can sponsor your spouse and children, subject to income and housing requirements. We prepare family files in parallel so everyone moves together."),
 ("How much does Vida Serena charge?", "It depends on the route and how much you'd like us to handle. After the free consultation you receive a written, itemised quote — government fees and our fee always shown separately."),
 ("Am I eligible for the Golden Visa?", "The 10-year Golden Visa covers investors, entrepreneurs, specialised talent such as doctors and scientists, and others. Each category has conditions, so we confirm your eligibility against the latest criteria first."),
 ("Will I pay tax in Dubai?", "There's no personal income tax on salaries. Companies pay 9% corporate tax on profit above AED 375,000, and VAT is 5% for registered businesses. Your home country may still tax you, so take advice there too."),
 ("Do I need to be in Dubai to start?", "No. Most of the work — company registration, DHA application and verification — can start remotely. You'll need to be in the UAE for visa medicals and Emirates ID biometrics."),
 ("Can you guarantee my visa or licence?", "No one can honestly guarantee it — approvals are made by UAE authorities. What we do is check eligibility before you spend money, and prepare complete, accurate applications that avoid the usual delays."),
]

# ── Services ────────────────────────────────────────────────────────────────
def build_services():
    for s in SERVICES:
        side = '<div class="facts-box hero-anim">' + "".join(f"<div><span>{k}</span><b>{v}</b></div>" for k, v in s["facts"]) + "</div>"
        who = "".join(f'<div class="card"><div class="ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in s["who"])
        inc = "".join(f"<li>{x}</li>" for x in s["included"])
        rel = "".join(f'<a class="card" href="~/services/{BY_SLUG[x]["slug"]}.html"><div class="ic">{ic(BY_SLUG[x]["icon"])}</div><h3>{BY_SLUG[x]["name"]}</h3><p>{BY_SLUG[x]["blurb"]}</p><span class="link">Learn more {ARROW}</span></a>' for x in s["related"])
        body = phero([("Home", "index.html"), ("Services", "services/index.html"), (s["name"], "")], s["h1"], s["lede"],
                     f'<a class="btn" href="~/contact.html">Book a consultation {ARROW}</a><a class="btn line" href="~/free-guide.html">Get the free guide</a>', side)
        body += f'''
<section><div class="wrap split" style="align-items:start">
<div class="reveal"><h2>What you need to know</h2><div class="prose" style="font-size:17px">{s["intro"]}</div></div>
<div class="panel reveal" style="--d:.1s"><h3>What's included</h3><ul class="ticks">{inc}</ul><a class="btn" style="width:100%;margin-top:8px" href="~/contact.html">Get an itemised quote {ARROW}</a></div>
</div></section>
<section class="soft"><div class="wrap"><div class="sec-head reveal"><h2>Built around your situation</h2></div><div class="grid g4" data-stagger>{who}</div></div></section>
<section class="dark"><div class="wrap"><div class="sec-head reveal"><h2>Step by step</h2><p class="lede">Typical timelines — your written plan will have your actual dates.</p></div>{steps_html(s["steps"])}</div></section>
{f'<section><div class="wrap">{s["extra"]}</div></section>' if s["extra"] else ""}
<section class="{'soft' if s['extra'] else ''}"><div class="wrap narrow"><div class="sec-head center reveal"><h2>Common questions</h2></div>{faq_html(s["faqs"])}</div></section>
<section class="{'' if s['extra'] else 'soft'}"><div class="wrap"><div class="sec-head reveal"><h2>Often combined with</h2></div><div class="grid g3" data-stagger>{rel}</div></div></section>
{cta_band(soft=not s["extra"])}
'''
        page(f"services/{s['slug']}.html", f"{s['title']} | Vida Serena", s["lede"], body, "services")

    cards = "".join(f'<a class="card" href="~/services/{s["slug"]}.html"><div class="ic">{ic(s["icon"])}</div><h3>{s["name"]}</h3><p>{s["blurb"]}</p><dl class="meta">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in s["facts"][:2]) + f'</dl><span class="link" style="margin-top:16px">Learn more {ARROW}</span></a>' for s in SERVICES)
    packages = [("Setup", "Get licensed and resident.", ["Company formation or licensing file", "Your residence visa and Emirates ID", "Written plan and itemised quote", "Dedicated relocation manager"]),
                ("Relocation", "Everything in Setup, plus your finances.", ["Corporate and personal bank accounts", "Corporate tax and VAT registration", "Family visas", "Priority document handling"]),
                ("Concierge", "Everything in Relocation, plus your life here.", ["Home search and lease support", "School admissions support", "Driving licence, insurance, utilities", "First-30-days settling support"])]
    pk = "".join(f'<div class="card big"{" style=&quot;border-color:var(--pine);box-shadow:var(--sh-2)&quot;" if n == 1 else ""}><span class="pill">{"Most chosen" if n == 1 else "Package"}</span><h3>{t}</h3><p>{d}</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in xs)}</ul><p style="color:var(--ink);font-weight:600;margin:20px 0 16px">Quoted after your consultation</p><a class="btn{"" if n == 1 else " line"}" href="~/contact.html">Request a quote {ARROW}</a></div>' for n, (t, d, xs) in enumerate(packages))
    pk = pk.replace("&quot;", '"')
    body = phero([("Home", "index.html"), ("Services", "")], "Relocation services for life and business in Dubai", "Choose one service or let us manage your entire move — company, licence, visas, banking, home and schools.",
                 f'<a class="btn" href="~/contact.html">Book a consultation {ARROW}</a><a class="btn line" href="~/pathway-finder.html">Find my pathway</a>')
    body += f'''<section><div class="wrap"><div class="grid g3" data-stagger>{cards}</div></div></section>
<section class="soft"><div class="wrap"><div class="sec-head center reveal"><h2>Three ways to work with us</h2><p class="lede">Every engagement starts with a free consultation and an itemised quote. No surprises.</p></div><div class="grid g3" data-stagger>{pk}</div></div></section>
{cta_band()}'''
    page("services/index.html", "Services | Vida Serena — Dubai relocation, company setup & licensing", "Company formation, DHA healthcare licensing, professional licensing, Golden Visa, family visas, banking and relocation services in Dubai.", body, "services")

# ── Inner pages ─────────────────────────────────────────────────────────────
def build_pages():
    # how it works
    biz = BY_SLUG["company-formation"]["steps"]; pro = BY_SLUG["healthcare-licensing"]["steps"]
    get = [("users", "One relocation manager", "A single, named point of contact who knows your file end to end."),
           ("file", "A written plan", "Your route, documents, milestones and dates — in one document."),
           ("calc", "Itemised quote", "Government fees, third-party costs and our fee, shown separately."),
           ("clock", "Weekly updates", "Clear progress updates so you always know what's next."),
           ("shield", "Eligibility first", "We check you qualify before you spend money on applications."),
           ("home", "Family included", "Spouse and children's visas, schools and housing planned in parallel.")]
    body = phero([("Home", "index.html"), ("How it works", "")], "How a move with Vida Serena works", "A structured process with a written plan, real dates and one point of contact — whichever route you take.",
                 f'<a class="btn" href="~/contact.html">Book a consultation {ARROW}</a>')
    body += f'''<section><div class="wrap"><div class="sec-head reveal"><h2>Company formation route</h2><p class="lede">For founders, consultants, freelancers and investors.</p></div>{steps_html(biz)}</div></section>
<section class="soft"><div class="wrap"><div class="sec-head reveal"><h2>Professional licence route</h2><p class="lede">For doctors and healthcare professionals; other regulated professions follow a similar path.</p></div>{steps_html(pro)}</div></section>
<section><div class="wrap"><div class="sec-head center reveal"><h2>How we work with every client</h2></div><div class="grid g3" data-stagger>{"".join(f'<div class="card"><div class="ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in get)}</div></div></section>
<section class="dark"><div class="wrap split"><div class="reveal"><h2>What to prepare for your consultation</h2><p class="lede">You don't need everything on day one — but these make your first call far more useful.</p></div>
<ul class="ticks reveal"><li>Your passport and those of family members moving with you</li><li>Your CV or business profile and how you earn</li><li>Degrees, licences and experience letters (professionals)</li><li>Rough budget and ideal move date</li><li>Questions about schools, housing or banking</li></ul></div></section>
{cta_band()}'''
    page("how-it-works.html", "How it works | Vida Serena", "The Vida Serena relocation process: discovery call, written plan, licence or credentials, visas and settling in Dubai.", body, "how")

    # pricing & instant quote
    import json as _json
    PRICING = [
     {"id": "company", "name": "Company Formation & Business Setup", "icon": "building", "slug": "company-formation",
      "blurb": "Comprehensive business establishment solutions for entrepreneurs and investors looking to establish their presence in the UAE.",
      "items": [{"id": "mainland", "name": "Mainland Company Formation Package", "price": 20000},
                {"id": "engineering", "name": "Engineering & Construction Company Formation and Activity Registration", "price": 32000},
                {"id": "quota", "name": "Quota Application", "price": None, "label": "Unlimited"}],
      "notes": ["Mainland company formation prices may vary depending on the selected business activity, licensing authority and applicable government requirements.", "Quota applications are subject to applicable regulatory requirements and approvals."]},
     {"id": "visa", "name": "UAE Residency & Visa Services", "icon": "passport", "slug": "residence-visas",
      "blurb": "Complete residency and visa assistance for investors, employees and families relocating to the UAE.",
      "items": [{"id": "investor", "name": "Investor Visa", "price": 5000}, {"id": "first", "name": "First Employee Visa", "price": 6000},
                {"id": "additional", "name": "Additional Employee Visa", "price": 7500}, {"id": "spouse", "name": "Spouse Residence Visa", "price": 4000},
                {"id": "children", "name": "Children's Residence Visa (Below 18 Years)", "price": 4000}, {"id": "parents", "name": "Parents Residence Visa (1 Year)", "price": 4000}],
      "notes": []},
     {"id": "golden", "name": "Golden Visa Services", "icon": "star", "slug": "golden-visa",
      "blurb": "Professional consultation and application assistance for eligible investors and property owners.",
      "items": [{"id": "golden", "name": "Golden Visa Consultation & Application (Investor / Property Owner)", "price": 15000}], "notes": []},
     {"id": "medical", "name": "Professional & Specialised Licensing", "icon": "steth", "slug": "healthcare-licensing",
      "blurb": "Licensing assistance and regulatory support for specialised professional sectors.",
      "items": [{"id": "medical", "name": "Medical Licensing Package", "price": 20000}], "notes": []},
     {"id": "bank", "name": "Corporate Banking & Tax Services", "icon": "bank", "slug": "banking-tax",
      "blurb": "Business banking assistance and ongoing corporate tax compliance support.",
      "items": [{"id": "bank", "name": "Corporate Bank Account Opening Assistance", "price": 2500}, {"id": "tax", "name": "Tax Compliance Services", "price": 6000, "unit": "per year"}],
      "notes": ["Bank account opening is subject to bank approval and compliance requirements."]},
     {"id": "attest", "name": "International Document Attestation", "icon": "file", "slug": "attestation",
      "blurb": "Document attestation and legalisation assistance for individuals and businesses relocating to or operating in the UAE.",
      "items": [{"id": "germany", "name": "German Documents", "price": 1500}, {"id": "uk", "name": "UK Documents", "price": 2000},
                {"id": "eu", "name": "Other EU Countries' Documents", "price": 1800}, {"id": "india", "name": "Indian Documents", "price": 600}],
      "notes": ["Final charges may vary depending on document type, issuing country and relevant authority requirements."]},
    ]
    G = {g["id"]: g for g in PRICING}
    I_ = {i["id"]: i for g in PRICING for i in g["items"]}
    money = lambda i: i.get("label") if i["price"] is None else f'AED {i["price"]:,}' + (f' <small>{i["unit"]}</small>' if i.get("unit") else "")
    def step(id, label, hint="", mx=20):
        return f'<div class="qrow"><div><b>{label}</b><span>{hint or money(I_[id])}</span></div><div class="stepper" data-id="{id}" data-max="{mx}"><button type="button" class="minus" aria-label="Fewer">−</button><output>0</output><button type="button" class="plus" aria-label="More">+</button></div></div>'
    def check(id, label):
        return f'<label class="qrow qcheck"><div><b>{label}</b><span>{money(I_[id])}</span></div><input type="checkbox" data-id="{id}"><i aria-hidden="true"></i></label>'
    def group(gid, title, sub, inner):
        g = G[gid]
        return f'<div class="qgroup" data-group="{gid}"><label class="qhead"><span class="qi">{ic(g["icon"])}</span><span><b>{title}</b><small>{sub}</small></span><span class="switch"><input type="checkbox" aria-label="Include {title}"><i></i></span></label><div class="qbody">{inner}</div></div>'
    auths = "".join(f'<button type="button" data-a="{a}" aria-pressed="false">{t}</button>' for a, t in [("DET mainland", "Mainland (DET)"), ("DMCC", "DMCC"), ("IFZA", "IFZA"), ("Meydan Free Zone", "Meydan")])
    company_inner = f'''<div class="pkgs">
<label class="pkg"><input type="radio" name="pkg" value="mainland"><span><b>Mainland company formation</b><small>Package</small><em>AED 20,000</em></span></label>
<label class="pkg"><input type="radio" name="pkg" value="engineering"><span><b>Engineering &amp; construction</b><small>Formation and activity registration</small><em>AED 32,000</em></span></label>
<label class="pkg"><input type="radio" name="pkg" value="freezone"><span><b>Free zone company</b><small>DMCC, IFZA or Meydan</small><em>Quoted on request</em></span></label></div>
{check("quota", "Quota application")}
<div class="actf"><b>Business activities <small>· search {6669:,} official activities</small></b>
<div class="auths" id="actAuth">{auths}</div>
<input id="actQ" type="search" placeholder="Search activities, e.g. consultancy, clinic, e-commerce" autocomplete="off" aria-label="Search business activities">
<ul class="actres" id="actRes" aria-live="polite"></ul>
<p class="muted" id="actNone">No activities added yet — add up to 10.</p><ul class="actsel" id="actSel"></ul></div>'''
    builder = f'''<div class="qb" id="qb" data-wa="{WHATSAPP}">
<div class="qforms">
<div class="presets"><b>Start from a template</b><div><button type="button" data-preset="founder" aria-pressed="false">{ic("briefcase")}Founder + family</button><button type="button" data-preset="team" aria-pressed="false">{ic("users")}Company + 4 staff</button><button type="button" data-preset="doctor" aria-pressed="false">{ic("steth")}Doctor relocating</button><button type="button" data-preset="golden" aria-pressed="false">{ic("star")}Golden Visa investor</button><button type="button" id="qReset" class="reset">Clear all</button></div></div>
{group("company", "Company formation", "Mainland, engineering or free zone, plus your activities", company_inner)}
{group("visa", "Residency &amp; visas", "Investor, employee and family visas", step("investor", "Investor visa", mx=10) + step("first", "First employee visa", mx=1) + step("additional", "Additional employee visas", mx=50) + step("spouse", "Spouse residence visa", mx=4) + step("children", "Children's residence visa", "AED 4,000 · below 18 years", 10) + step("parents", "Parents residence visa", "AED 4,000 · 1 year", 4))}
{group("golden", "Golden Visa", "Investor / property owner — consultation and application", '<p class="qnote">Golden Visa Consultation &amp; Application (Investor / Property Owner) — <b>AED 15,000</b></p>')}
{group("medical", "Medical licensing", "DHA, DOH and MOHAP licensing support", step("medical", "Medical licensing package", "AED 20,000 per professional", 10))}
{group("bank", "Corporate banking &amp; tax", "Bank account opening and corporate tax compliance", check("bank", "Corporate bank account opening assistance") + step("tax", "Tax compliance services", "AED 6,000 per year", 5))}
{group("attest", "Document attestation", "Degrees, marriage and birth certificates", step("india", "Indian documents") + step("germany", "German documents") + step("uk", "UK documents") + step("eu", "Other EU countries' documents"))}
</div>
<aside class="qside"><div class="qsheet" id="qsheet">
<div class="q-top"><span class="q-brand">{MARK_W}<b>Vida Serena</b></span><span>Quotation<b class="q-ref"></b></span></div>
<div class="q-meta"><div><small>Date</small><b class="q-date"></b></div><div><small>Valid until</small><b class="q-valid"></b></div></div>
<table class="q-table"><thead><tr><th>Service</th><th>Amount</th></tr></thead><tbody class="q-lines"></tbody></table>
<div class="q-total"><span>Estimated total</span><b>AED 0</b></div>
<p class="q-fine">Indicative quotation based on Vida Serena's published service prices. Government fees, third-party charges and activity approvals can change the final amount, which we confirm in writing before you proceed. Bank accounts are subject to bank approval; quota and visa applications to regulatory approval.</p>
<div class="q-btns"><button type="button" class="btn q-act" id="qWa">{ic("chat")} Send on WhatsApp</button><button type="button" class="btn line q-act" id="qPrint">{ic("file")} Download PDF</button><button type="button" class="link q-act" id="qCopy">Copy quote link</button></div>
</div>
<form class="form qmail" id="qForm" data-lead="quote"><b class="full">Email me this quotation</b><input type="hidden" name="quote"><input class="full" name="name" placeholder="Full name" required aria-label="Full name"><input name="email" type="email" placeholder="Email" required aria-label="Email"><input name="phone" type="tel" placeholder="Phone / WhatsApp" aria-label="Phone"><button class="btn full" type="submit">Send my quotation {ARROW}</button></form>
</aside></div>
<div class="qbar-m"><span class="q-count">No items yet</span><a class="btn sm" href="#qsheet">View</a></div>'''
    price_cards = "".join(f'''<div class="pcard reveal"><div class="pc-h"><span class="qi">{ic(g["icon"])}</span><div><h3>{g["name"]}</h3><p>{g["blurb"]}</p></div></div>
<ul>{"".join(f'<li><span>{i["name"]}</span><b>{money(i)}</b></li>' for i in g["items"])}</ul>{"".join(f'<p class="pnote">{n}</p>' for n in g["notes"])}<a class="link" href="~/services/{g["slug"]}.html">About this service {ARROW}</a></div>''' for g in PRICING)
    pfaq = [("Are these prices fixed?", "They are Vida Serena's published service prices. Mainland formation can vary with the business activity, licensing authority and government requirements; we confirm the final figure in a written quotation before you pay anything."),
            ("What does the free zone option cost?", "Free zone packages differ by zone (DMCC, IFZA, Meydan and others), activity, office and visa allocation. Add your activities in the builder and we'll send a written free zone quote."),
            ("Can I save or share my quotation?", "Yes. Your selections are saved in the page link — use “Copy quote link”, send it on WhatsApp, or download it as a PDF."),
            ("How do I proceed?", "Send your quotation on WhatsApp or by email. A relocation manager will confirm eligibility, the final amount and your timeline, usually within one business day.")]
    body = phero([("Home", "index.html"), ("Pricing & quote", "")], "Pricing &amp; Instant Quotation", "Choose the services you need — company, visas, Golden Visa, licensing, banking and attestation — and get an itemised quotation in seconds. Download it as a PDF or send it to us on WhatsApp.",
                 f'<a class="btn" href="#qb">Build my quotation {ARROW}</a><a class="btn line" href="#prices-list">View price list</a>')
    body += f'''<section style="padding-top:72px"><div class="wrap">
<div class="sec-head reveal"><span class="label">Quotation builder</span><h2>Build Your Quotation</h2><p class="lede">Switch on each service you need and adjust the numbers. Your quotation updates as you go.</p></div>
{builder}</div></section>
<section class="soft" id="prices-list"><div class="wrap">
<div class="sec-head center reveal"><span class="label">Price list</span><h2>Our Services &amp; Pricing</h2><p class="lede">Clear, published prices for every service. No hidden fees — anything not listed is quoted in writing before you proceed.</p></div>
<div class="pgrid">{price_cards}</div></div></section>
<section><div class="wrap narrow"><div class="sec-head center reveal"><span class="label">Questions</span><h2>About Our Pricing</h2></div>{faq_html(pfaq)}</div></section>
{cta_band("Ready to get started?", "Book a free 30-minute consultation and we'll confirm your route, eligibility and a final written quotation.")}
<script type="application/json" id="prices">{_json.dumps(PRICING)}</script>
<script src="~/assets/js/quote.js" defer></script>'''
    page("costs.html", "Pricing & Instant Quotation — Dubai company setup, visas & licensing | Vida Serena", "Vida Serena price list and instant quotation builder: mainland company formation from AED 20,000, investor visa AED 5,000, Golden Visa AED 15,000, medical licensing, banking, tax and document attestation.", body, "costs")

    # pathway finder
    body = phero([("Home", "index.html"), ("Pathway finder", "")], "Find your route to Dubai in 60 seconds", "Four questions. A recommended route, realistic timeline and the first steps to take — plus the free Dubai Move Blueprint.")
    body += f'''<section><div class="wrap quiz-wrap"><div class="reveal"><h2>How it works</h2><ul class="ticks"><li>Tell us your profession, timing and who's moving</li><li>See the route that fits — company, licence or investment</li><li>Get your first three steps and a typical timeline</li><li>Optionally receive your plan and the Blueprint by email</li></ul>
<div class="note" style="margin-top:28px">{ic("info")}<span>Your result is guidance, not a decision on eligibility. We confirm eligibility in a free consultation before you spend anything.</span></div></div>
<div class="panel quiz reveal" id="quiz" aria-live="polite" style="--d:.1s"></div></div></section>
<section class="soft"><div class="wrap"><div class="sec-head reveal"><h2>Explore each route in depth</h2></div><div class="grid g4" data-stagger>{"".join(f'<a class="card" href="~/services/{s["slug"]}.html"><div class="ic">{ic(s["icon"])}</div><h3>{s["name"]}</h3><p>{s["blurb"]}</p></a>' for s in SERVICES[:4])}</div></div></section>
{cta_band()}'''
    page("pathway-finder.html", "Pathway finder — which Dubai relocation route fits you? | Vida Serena", "Answer four questions to find your best route to Dubai: company formation, DHA licensing, professional licensing or Golden Visa.", body)

    # about
    values = [("target", "Honest advice", "If Dubai isn't the right move, or a route doesn't fit, we'll tell you — before you spend money."),
              ("users", "One point of contact", "A single relocation manager who knows your file, your family and your timeline."),
              ("calc", "Transparent pricing", "Itemised quotes with government fees and our fee shown separately."),
              ("compass", "Both routes, one team", "Company formation and professional licensing under one roof, because many families need both."),
              ("shield", "Eligibility first", "We check the rules — PQR, visa criteria, activity lists — before we file anything."),
              ("home", "Life, not just paperwork", "Homes, schools and the first weeks matter as much as the licence.")]
    body = phero([("Home", "index.html"), ("About", "")], "We help people build a serene life in Dubai", "Vida Serena means “serene life”. That's what we're here to deliver: a calm, well-planned move to one of the world's most dynamic cities.")
    body += f'''<section><div class="wrap split"><div class="reveal"><h2>Why we started Vida Serena</h2>
<div class="prose" style="font-size:17px"><p>Moving to Dubai is one of the best decisions many people make — and one of the most confusing to execute. Free zones, mainland licences, PQR titles, DataFlow, Prometric, Golden Visa categories, attestation, Ejari: the information is scattered, often outdated and usually written by someone selling one specific product.</p>
<p>We built Vida Serena to be the advisor we would have wanted: one team that understands both ways people move here — by building a company or by bringing a profession — and that plans the whole move, family included.</p></div></div>
<div class="panel reveal" style="--d:.1s"><h3>What we don't do</h3><ul class="ticks"><li>Promise approvals — UAE authorities decide, and we say so</li><li>Hide fees inside "packages"</li><li>Push one free zone because it pays us more</li><li>Start applications before checking you're eligible</li></ul></div></div></section>
<section class="soft"><div class="wrap"><div class="sec-head center reveal"><h2>How we work</h2></div><div class="grid g3" data-stagger>{"".join(f'<div class="card"><div class="ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in values)}</div></div></section>
<section class="dark"><div class="wrap"><div class="sec-head reveal"><h2>The people we work with</h2></div>
<div class="stats" data-stagger><div><b>Founders</b><span>Launching or moving a business with a Dubai base</span></div><div><b>Doctors</b><span>Physicians, surgeons and dentists seeking DHA licences</span></div><div><b>Clinicians</b><span>Nurses, pharmacists and allied health professionals</span></div><div><b>Investors</b><span>Property and capital investors seeking the Golden Visa</span></div></div></div></section>
{cta_band("Let's talk about your move", "A free 30-minute consultation with a relocation manager — no obligation.")}'''
    page("about.html", "About Vida Serena — Dubai relocation advisory", "Vida Serena is a Dubai relocation advisory for founders, investors and licensed professionals — honest advice, itemised pricing and one point of contact.", body, "about")

    # FAQ
    groups = [("Getting started", GENERAL_FAQ[7:9] + [GENERAL_FAQ[4]]),
              ("Company setup", GENERAL_FAQ[0:2] + BY_SLUG["company-formation"]["faqs"][1:4]),
              ("Healthcare licensing", [GENERAL_FAQ[2]] + BY_SLUG["healthcare-licensing"]["faqs"]),
              ("Visas, Golden Visa & family", [GENERAL_FAQ[3], GENERAL_FAQ[5]] + BY_SLUG["golden-visa"]["faqs"][:2] + BY_SLUG["residence-visas"]["faqs"][:2]),
              ("Tax & banking", [GENERAL_FAQ[6]] + BY_SLUG["banking-tax"]["faqs"][:1])]
    nav = "".join(f'<a class="btn line sm" href="#g{n}">{g}</a>' for n, (g, _) in enumerate(groups))
    sec = "".join(f'<div id="g{n}" style="margin-bottom:56px"><h2 class="reveal" style="font-size:28px">{g}</h2>{faq_html(items)}</div>' for n, (g, items) in enumerate(groups))
    body = phero([("Home", "index.html"), ("FAQ", "")], "Frequently asked questions", "Straight answers about company setup, healthcare licensing, visas, the Golden Visa, tax and moving your family to Dubai.")
    body += f'<section><div class="wrap narrow"><div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:48px">{nav}</div>{sec}</div></section>{cta_band("Still have a question?", "Ask us directly — a relocation manager will reply within one business day.", soft=True)}'
    page("faq.html", "FAQ — moving to Dubai, company setup, DHA licensing & visas | Vida Serena", "Answers to common questions about Dubai company formation, DHA licensing for doctors, Golden Visa, family visas and tax.", body)

    # contact
    nxt = [("We review your enquiry", "A relocation manager reads your details and prepares.", "Within 1 business day"), ("Free consultation", "30 minutes by video or phone to understand your goals.", "At a time that suits you"), ("Your written plan", "Route, timeline and itemised quote in writing.", "Within 3 days")]
    body = phero([("Home", "index.html"), ("Contact", "")], "Talk to a relocation manager", "Book a free 30-minute consultation. Tell us where you are today and where you want to be — we'll tell you honestly whether Dubai works for you, and how.")
    body += f'''<section><div class="wrap split" style="align-items:start">
<div class="reveal"><h2>Get in touch</h2>
<div class="grid" style="gap:14px;margin:24px 0 40px">
<a class="card" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" style="display:grid;grid-template-columns:52px 1fr;gap:16px;align-items:center;padding:20px"><div class="ic" style="margin:0">{ic("chat")}</div><div><b style="color:var(--ink)">WhatsApp</b><div style="color:var(--mute)">{PHONE}</div></div></a>
<div class="card" style="display:grid;grid-template-columns:52px 1fr;gap:16px;align-items:center;padding:20px"><div class="ic" style="margin:0">{ic("mail")}</div><div><b style="color:var(--ink)">Email</b><div style="color:var(--mute)">{EMAIL}</div></div></div>
<div class="card" style="display:grid;grid-template-columns:52px 1fr;gap:16px;align-items:center;padding:20px"><div class="ic" style="margin:0">{ic("pin")}</div><div><b style="color:var(--ink)">Office</b><div style="color:var(--mute)">{ADDRESS}</div></div></div>
<div class="card" style="display:grid;grid-template-columns:52px 1fr;gap:16px;align-items:center;padding:20px"><div class="ic" style="margin:0">{ic("clock")}</div><div><b style="color:var(--ink)">Hours</b><div style="color:var(--mute)">{HOURS}</div></div></div>
</div>
<h3>What happens next</h3>{steps_html(nxt, "vert")}</div>
<div class="panel reveal" style="--d:.1s"><h3>Request your free consultation</h3><p style="color:var(--mute)">Takes two minutes. No obligation.</p>{lead_form()}</div>
</div></section>'''
    page("contact.html", "Contact Vida Serena — book a free Dubai relocation consultation", "Book a free 30-minute consultation about company formation, DHA licensing, Golden Visa or relocating your family to Dubai.", body, "contact")

    # free guide
    chapters = ["The one decision that shapes everything", "Route A: opening a company in Dubai", "Route B: getting licensed in your profession", "What it really costs", "Your 90-day move timeline", "The complete document checklist", "Seven mistakes that cost people months"]
    body = phero([("Home", "index.html"), ("Free guide", "")], "The Dubai Move Blueprint — free relocation guide", "Everything you need to plan a move to Dubai through a company or your profession, in nine clear pages.")
    body += f'''<section><div class="wrap split">
<div>{BOOK}</div>
<div class="reveal"><h2>Plan your move with confidence</h2><p class="lede">Written for founders, investors, doctors and licensed professionals. Instant access after sign-up.</p>
<div class="panel" style="margin-top:24px">{lead_form("blueprint")}</div></div></div></section>
<section class="soft"><div class="wrap split" style="align-items:start"><div class="reveal"><h2>What you'll learn</h2><p class="lede">Practical, plain-English chapters — no jargon, no sales pitch.</p></div>
<ol class="steps vert reveal">{"".join(f"<li><b>{c}</b></li>" for c in chapters)}</ol></div></section>
<section><div class="wrap"><div class="grid g3" data-stagger>
<div class="card"><div class="ic">{ic("building")}</div><h3>For founders</h3><p>Free zone vs mainland, visa quotas, banking and corporate tax — before you pay for a package.</p></div>
<div class="card"><div class="ic">{ic("steth")}</div><h3>For healthcare professionals</h3><p>The DHA path: PQR, DataFlow, Prometric, eligibility and the Golden Visa for doctors.</p></div>
<div class="card"><div class="ic">{ic("home")}</div><h3>For families</h3><p>Family visas, attestation, schools and housing — in the right order.</p></div>
</div></div></section>'''
    page("free-guide.html", "Free guide: The Dubai Move Blueprint | Vida Serena", "Download the free Dubai Move Blueprint — routes, costs, a 90-day timeline and the document checklist for relocating to Dubai.", body)

    # privacy
    body = phero([("Home", "index.html"), ("Privacy policy", "")], "Privacy policy", "How Vida Serena collects and uses your information.")
    body += '''<section><div class="wrap narrow prose">
<h2>Information we collect</h2><p>When you submit a form on this website we collect the details you provide — such as your name, email address, phone number, country and information about your relocation plans.</p>
<h2>How we use it</h2><p>We use your information to respond to your enquiry, send the resources you request (such as the Dubai Move Blueprint), and, if you agree, send occasional relocation insights. You can unsubscribe at any time.</p>
<h2>Sharing</h2><p>We do not sell your information. With your consent, we may share relevant details with partners (for example banks, accountants or schools) when needed to deliver a service you have asked for.</p>
<h2>Storage and security</h2><p>We keep your information only as long as needed for the purposes above and take reasonable measures to protect it.</p>
<h2>Your rights</h2><p>You can ask to access, correct or delete your information by contacting us at the email address on our contact page.</p>
<p class="disclaimer">This policy is a template and should be reviewed by a qualified adviser for your business before publishing.</p>
</div></section>'''
    page("privacy.html", "Privacy policy | Vida Serena", "How Vida Serena collects, uses and protects your personal information.", body)

# ── Blog ────────────────────────────────────────────────────────────────────
def build_blog():
    cats = ["all"] + sorted({p["cat"] for p in POSTS})
    filters = "".join(f'<button data-cat="{c}" aria-pressed="{str(c == "all").lower()}">{"All articles" if c == "all" else c}</button>' for c in cats)
    grid = post_card(POSTS[0], feature=True) + "".join(post_card(p) for p in POSTS[1:])
    body = phero([("Home", "index.html"), ("Insights", "")], "Insights for your move to Dubai", "Practical guides on company setup, healthcare licensing, visas and family life in Dubai — written by our relocation team.")
    body += f'''<section><div class="wrap"><div class="filters reveal">{filters}</div><div class="posts">{grid}</div></div></section>
<section class="soft"><div class="wrap"><div class="cta-band reveal"><div><h2>Get new guides by email</h2><p>One practical email a month on moving, working and living in Dubai.</p></div><form class="news" data-lead="newsletter" style="margin:0;max-width:440px;width:100%"><input name="email" type="email" placeholder="Your email" required aria-label="Email"><button class="btn white" type="submit">Subscribe</button></form></div></div></section>'''
    page("blog/index.html", "Insights — Dubai relocation, company setup & licensing guides | Vida Serena", "Guides on Dubai company formation, DHA licensing for doctors, the Golden Visa, corporate tax and moving to Dubai with family.", body, "blog")

    for n, p in enumerate(POSTS):
        toc = "".join(f'<a href="#{i}">{h}</a>' for i, h, _ in p["sections"])
        prose = "".join(f'<h2 id="{i}">{h}</h2>{c}' for i, h, c in p["sections"])
        related = [q for q in POSTS if q is not p][:3]
        svc = {"Healthcare": "healthcare-licensing", "Visas": "golden-visa", "Living in Dubai": "relocation"}.get(p["cat"], "company-formation")
        body = f'''<header class="art-head"><div class="wrap"><ol class="crumbs"><li><a href="~/index.html">Home</a></li><li><a href="~/blog/index.html">Insights</a></li><li>{p["cat"]}</li></ol>
<h1>{p["title"]}</h1><div class="byline"><span>By the Vida Serena team</span><span>{p["date"]}</span><span>{p["read"]}</span></div><div class="cover"><img src="{U(PIMG[p["slug"]], 1600, 610)}" alt=""></div></div></header>
<div class="wrap"><div class="article">
<article class="prose"><p class="lede" style="font-size:20px;color:var(--body)">{p["excerpt"]}</p>{prose}
<p class="disclaimer">This article is general information based on rules published at the time of writing, not legal, tax or immigration advice. UAE requirements and fees change — confirm current rules before acting.</p></article>
<aside class="toc"><div><h4>On this page</h4><nav>{toc}</nav></div>
<div class="mini-cta"><h4>Get a plan for your move</h4><p>Free 30-minute consultation with a relocation manager.</p><a class="btn" href="~/contact.html">Book a consultation</a><a class="btn line" style="margin-top:8px" href="~/services/{svc}.html">Related service</a></div></aside>
</div></div>
<section><div class="wrap"><div class="sec-head reveal"><h2>Keep reading</h2></div><div class="posts" data-stagger>{"".join(post_card(q) for q in related)}</div></div></section>
{blueprint_band()}'''
        page(f"blog/{p['slug']}.html", f"{p['title']} | Vida Serena", p["excerpt"], body, "blog", pre='<div class="progress" aria-hidden="true"></div>')

def build_meta():
    sm = "".join(f"<url><loc>{DOMAIN}/{p.replace('index.html', '')}</loc></url>" for p in PAGES)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")

if __name__ == "__main__":
    build_home(); build_services(); build_pages(); build_blog(); build_meta()
    print(f"Built {len(PAGES)} pages")
