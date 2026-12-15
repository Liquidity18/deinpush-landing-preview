# Rechtsseiten im neuen DeinPush-Design. Texte: tools/recht/*.md (Stand dein-push.de, 15.12.2026).
# Aufruf nach node build/build.mjs: python3 tools/recht.py
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import unterseiten as U

R = U.R
DOCS = [
    ('impressum', 'impressum.html', 'Impressum', 'impressum.md'),
    ('datenschutz', 'datenschutz.html', 'Datenschutz', 'datenschutz.md'),
    ('agb', 'agb.html', 'AGB', 'agb.md'),
    ('widerruf', 'widerrufsbelehrung.html', 'Widerrufsbelehrung', 'widerruf.md'),
    ('vertrag', 'vertrag-widerrufen.html', 'Vertrag widerrufen', None),
]
ICON = {
    'impressum': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6"/></svg>',
    'datenschutz': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>',
    'agb': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
    'widerruf': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/></svg>',
    'vertrag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>',
}

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(https?://[^\s<]+?)(\.?)(?=\s|$)', lambda m: f'<a href="{m.group(1)}" target="_blank" rel="noopener">{m.group(1)}</a>{m.group(2)}', t)
    t = re.sub(r'([\w.+-]+@[\w-]+\.[\w.]+[a-z])', r'<a href="mailto:\1">\1</a>', t)
    return t

def slug(t):
    s = t.lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')):
        s = s.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def render(md):
    title = sub = ''
    out, toc, ul = [], [], []
    def flush():
        if ul:
            out.append('<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in ul) + '</ul>'); ul.clear()
    for block in md.strip().split('\n\n'):
        b = block.strip()
        if b.startswith('# '):
            title = b[2:].split('\n')[0]
            if '\n> ' in b: sub = b.split('\n> ', 1)[1]
            continue
        if b.startswith('> '):
            sub = b[2:]; continue
        if b.startswith('- '):
            ul.extend(x[2:] for x in b.split('\n') if x.startswith('- ')); continue
        flush()
        m = re.match(r'^(#{2,4}) (.+)$', b)
        if m:
            lv, txt = len(m.group(1)), m.group(2)
            if lv == 2:
                sid = slug(txt); toc.append((sid, txt))
                out.append(f'<h2 id="{sid}">{inline(txt)}</h2>')
            else:
                out.append(f'<h{lv}>{inline(txt)}</h{lv}>')
        else:
            out.append('<p>' + '<br>'.join(inline(x) for x in b.split('\n')) + '</p>')
    flush()
    return title, sub, ''.join(out), toc

CSS = '''
.legal-hero{padding:64px 0 34px;text-align:center;background:var(--sec-grad),#fff}
.legal-hero h1{margin:16px 0 0;font:900 clamp(32px,4.4vw,52px)/1.08 var(--font);letter-spacing:-.02em;color:var(--brand-navy)}
.legal-hero p{margin:12px 0 0;font:600 17px/1.5 var(--font);color:var(--muted)}
.legal-wrap{display:grid;grid-template-columns:260px minmax(0,1fr);gap:28px;max-width:1120px;margin:0 auto;padding:0 0 110px;align-items:start}
.legal-nav{position:sticky;top:88px;padding:10px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1}
.legal-nav a{display:flex;align-items:center;gap:10px;padding:11px 12px;border-radius:11px;font:700 14.5px/1.2 var(--font);color:var(--brand-navy);text-decoration:none}
.legal-nav a i{display:grid;place-items:center;flex:none;width:30px;height:30px;border-radius:9px;background:#F3F5F9;color:var(--muted)}.legal-nav a i svg{width:16px;height:16px}
.legal-nav a:hover{background:#F6F8FC}
.legal-nav a.on{background:var(--brand-sky);color:var(--brand-link,#0B4FB8)}.legal-nav a.on i{background:#fff;color:var(--brand-blue)}
.legal-nav .toc{margin:8px 4px 4px;padding:12px 8px 4px;border-top:1px solid #EEF1F6}
.legal-nav .toc small{display:block;margin:0 0 6px 4px;font:800 11.5px/1 var(--font);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.legal-nav .toc a{padding:7px 6px;font:600 13px/1.35 var(--font);color:var(--muted)}.legal-nav .toc a:hover{color:var(--brand-blue);background:none}
.legal-card{padding:40px 46px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 24px 48px -36px rgba(0,16,75,.35);color:#3D4566;font:500 15.5px/1.75 var(--font)}
.legal-card h2{margin:34px 0 10px;padding-top:6px;font:800 22px/1.3 var(--font);color:var(--brand-navy);scroll-margin-top:96px}
.legal-card h2:first-child{margin-top:0}
.legal-card h3{margin:22px 0 6px;font:800 17px/1.35 var(--font);color:var(--brand-navy)}
.legal-card h4{margin:18px 0 4px;font:700 15.5px/1.4 var(--font);color:var(--brand-navy)}
.legal-card p{margin:0 0 12px}
.legal-card ul{margin:0 0 14px;padding-left:20px}.legal-card li{margin:4px 0}
.legal-card a{color:var(--brand-blue);font-weight:600;text-decoration:none;word-break:break-word}.legal-card a:hover{text-decoration:underline}
.legal-meta{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 26px}
.legal-meta span{display:inline-flex;align-items:center;gap:6px;padding:7px 11px;border-radius:9px;background:#F3F5F9;font:700 12.5px/1 var(--font);color:var(--muted)}
.imp-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin:0 0 28px}
.imp-grid div{padding:16px 18px;border-radius:14px;background:#F6F8FC}
.imp-grid small{display:block;font:800 11.5px/1 var(--font);letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}
.imp-grid b{display:block;margin-top:8px;font:700 15px/1.5 var(--font);color:var(--brand-navy)}
.imp-grid b a{color:var(--brand-navy)}
.wd-form{display:grid;gap:14px;margin-top:6px}
.wd-form label{display:block;font:700 14px/1 var(--font);color:var(--brand-navy)}
.wd-form label span{color:var(--muted);font-weight:600}
.wd-form input,.wd-form textarea{width:100%;box-sizing:border-box;margin-top:8px;padding:13px 14px;border-radius:12px;border:1px solid #D9E0EC;background:#fff;font:500 15px/1.4 var(--font);color:var(--brand-navy);outline:none}
.wd-form input:focus,.wd-form textarea:focus{border-color:var(--brand-blue);box-shadow:0 0 0 4px rgba(1,119,252,.12)}
.wd-form textarea{min-height:110px;resize:vertical}
.wd-form button{height:52px;border:0;border-radius:12px;background:var(--brand-blue);color:#fff;font:800 16px/1 var(--font);cursor:pointer}
.wd-note{display:none;margin-top:4px;padding:12px 14px;border-radius:12px;background:#FFF7E6;color:#8A5A00;font:600 14px/1.5 var(--font)}
.wd-form.sent .wd-note{display:block}
.wd-two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:900px){.legal-wrap{grid-template-columns:1fr;padding:0 0 72px}.legal-nav{position:static;display:flex;flex-wrap:wrap;gap:4px}.legal-nav a{flex:1 1 auto}.legal-nav .toc{display:none}.legal-card{padding:26px 20px}.imp-grid,.wd-two{grid-template-columns:1fr}}
'''

def nav(cur, toc):
    items = ''.join(f'<a href="{f}" class="{"on" if k == cur else ""}"><i>{ICON[k]}</i>{lab}</a>' for k, f, lab, _ in DOCS)
    t = ''
    if toc and len(toc) > 2:
        t = '<div class="toc"><small>Auf dieser Seite</small>' + ''.join(f'<a href="#{s}">{x}</a>' for s, x in toc) + '</div>'
    return f'<aside class="legal-nav">{items}{t}</aside>'

def impressum_body(body):
    # Kontaktblock als Raster, der Rest als Fließtext
    grid = '''<div class="imp-grid"><div><small>Anschrift</small><b>WEBBUNNY GmbH<br>Bremer Heerstraße 79<br>26135 Oldenburg, Deutschland</b></div>
<div><small>Geschäftsführer</small><b>Tim Nicklas</b></div><div><small>Umsatzsteuer-ID</small><b>DE364238595</b></div>
<div><small>Handelsregister</small><b>Amtsgericht Oldenburg<br>HRB 219596</b></div><div><small>E-Mail-Adressen</small><b><a href="mailto:support@dein-push.de">support@dein-push.de</a></b></div>
<div><small>Telefon</small><b><a href="tel:+4944121218590">0441 / 21218590</a></b></div></div>'''
    rest = body[body.find('<p>Quellenangaben'):]
    return grid + rest

def page(key, fname, title, sub, card, toc):
    h = re.sub(r'<title>[^<]*</title>', f'<title>{title} | DeinPush – Vorschau</title>', U.head)
    h = h.replace('</head>', f'<link rel="stylesheet" href="themes/dp-sub.css"><link rel="stylesheet" href="themes/dp-legal.css"><style>.pill svg{{width:15px;height:16px}}</style></head>')
    main = f'''<section class="legal-hero"><div class="wrap"><span class="pill">{U.SP}Rechtliches</span><h1>{title}</h1>{f"<p>{sub}</p>" if sub else ""}</div></section>
<section class="legal-sec"><div class="wrap"><div class="legal-wrap">{nav(key, toc)}<article class="legal-card">{card}</article></div></div></section>'''
    return h + U.body_tag + '\n' + U.header + '\n<main>' + main + '</main>\n' + U.footer + U.scripts

for key, fname, lab, md in DOCS:
    if md:
        title, sub, body, toc = render(open(os.path.join(os.path.dirname(__file__), 'recht', md)).read())
        if key == 'impressum':
            body = impressum_body(body); toc = []
        card = body
    else:
        title, sub, toc = 'Vertrag widerrufen', 'Widerruf direkt online erklären', []
        card = '''<p>Hier kannst du einen mit uns geschlossenen Vertrag widerrufen. Nach dem Absenden bekommst du sofort eine Eingangsbestätigung per E-Mail.</p>
<form class="wd-form" id="wdForm" novalidate>
<div class="wd-two"><label>Name<input type="text" name="wd-name" required autocomplete="name"></label><label>Bestell- oder Vertragsnummer<input type="text" name="wd-order" required></label></div>
<label>E-Mail-Adresse<input type="email" name="wd-email" required autocomplete="email"></label>
<label>Grund <span>(optional)</span><textarea name="wd-grounds"></textarea></label>
<button type="submit">Widerruf bestätigen</button>
<p class="wd-note">Das ist die Vorschau: Hier wird nichts gesendet. Den Widerruf erklärst du auf <a href="https://dein-push.de/vertrag-widerrufen">dein-push.de/vertrag-widerrufen</a>.</p></form>'''
    html_ = page(key, fname, title, sub, card, toc)
    if key == 'vertrag':
        html_ = html_.replace('</body>', '<script>document.getElementById("wdForm").addEventListener("submit",e=>{e.preventDefault();e.target.classList.add("sent")})</script></body>')
    open(R + fname, 'w').write(html_)
open(R + 'themes/dp-legal.css', 'w').write('/* Rechtsseiten, erzeugt von tools/recht.py */\n' + CSS)
print('ok', ', '.join(d[1] for d in DOCS))
