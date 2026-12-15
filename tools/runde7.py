# Erzeugt: themes/dp-art.css, themes/dp-s7.css, build/brands/dp-why.json,
# darum-runde-7.html, schritte-runde-7.html
# Aufruf im Repo-Ordner: python3 tools/runde7.py  (danach node build/build.mjs)
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import runde7_darum as D
import runde7_schritte as S

KEEP = {'wa', 'ui'}
def pcss(css):
    # nur Selektoren anfassen, nicht die Werte
    return re.sub(r'([^{}]+)\{', lambda m: re.sub(r'\.([a-zA-Z][\w-]*)', lambda n: n.group(0) if n.group(1) in KEEP else '.z-' + n.group(1), m.group(1)) + '{', css)
def phtml(h):
    return re.sub(r'class="([^"]*)"', lambda m: 'class="' + ' '.join(c if c in KEEP else 'z-' + c for c in m.group(1).split()) + '"', h)
R = os.path.abspath(os.path.dirname(__file__) + '/..') + '/'
w = lambda p, s: open(R + p, 'w').write(s)

w('themes/dp-art.css', '/* Darum-Karten als HTML, erzeugt von tools/runde7.py */\n' + pcss(D.CSS) + '\n')
w('themes/dp-s7.css', '/* Schritt-Varianten Runde 7, erzeugt von tools/runde7.py */\n' + pcss(S.CSS) + '\n')
w('build/brands/dp-step2.html', phtml(S.S2F12))
w('build/brands/dp-step6.html', phtml(S.S6F_FULL))
w('build/brands/dp-step3.html', phtml(S.S3F1P))
w('build/brands/dp-step5.html', phtml(S.S5F3))
w('build/brands/dp-why.json', json.dumps([phtml(D.wrap(h)) for h in D.PAGE], ensure_ascii=False))

HEAD = lambda t: '''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>@@T</title>
<link rel="stylesheet" href="shared/base.css?v=r7"><link rel="stylesheet" href="themes/deinpush.css?v=r7"><link rel="stylesheet" href="themes/dp-steps.css?v=r7"><link rel="stylesheet" href="themes/dp-ui.css?v=r7"><link rel="stylesheet" href="themes/dp-art.css?v=r7"><link rel="stylesheet" href="themes/dp-s7.css?v=r7"><link rel="stylesheet" href="shared/variants.css?v=r7">
<style>
.vsec{max-width:1320px;margin:0 auto;padding:34px 30px 0}
.vsec h2{display:flex;align-items:center;gap:10px;margin:0 0 16px;font:900 24px/1.2 var(--font);color:var(--brand-navy);text-align:left}
.vsec h2 small{font:600 15px/1.2 var(--font);color:var(--muted)}
.vg{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 24px;text-align:left}
.vg.four{grid-template-columns:repeat(4,1fr)}
@media(max-width:1100px){{.vg,.vg.four{{grid-template-columns:repeat(2,1fr)}}}}
@media(max-width:640px){{.vg,.vg.four{{grid-template-columns:1fr}}}}
.cap{display:flex;gap:8px;align-items:baseline;margin:12px 4px 0;font:500 14px/1.4 var(--font);color:var(--muted)}
.cap b{flex:none;padding:4px 8px;border-radius:7px;background:var(--brand-blue);color:#fff;font:900 12px/1 var(--font)}
.cap.now b{background:#9AA2B6}
#fl-warum.vw{background:none;padding:0!important}
#fl-warum.vw .card{opacity:1;transform:none}
#fl-ablauf.vw{padding:0!important}
#fl-ablauf.vw .mock .art{min-height:460px}
#fl-ablauf.vw .vg.four{grid-template-columns:repeat(2,minmax(0,1fr))}
.vg>div{min-width:0}
@media(max-width:800px){#fl-ablauf.vw .vg.four{grid-template-columns:1fr}}
</style></head><body class="brand-deinpush">'''.replace('{{', '{').replace('}}', '}').replace('@@T', t)

# ---- Darum-Varianten ----
def card(title, html):
    return f'<article class="card"><div class="art wa">{phtml(D.wrap(html))}</div><div class="tx2"><h3>{title}</h3></div></article>'
body = ''
for title, vs in D.VARIANTS:
    four = ' four' if len(vs) == 4 else ''
    body += f'<section class="vsec"><h2>{title}</h2><div id="fl-warum" class="why vw"><div class="vg{four}">' + ''.join(
        f'<div>{card(title.split(" · ")[0], h)}<p class="cap"><b>{k}</b>{t}</p></div>' for k, t, h in vs) + '</div></div></section>'
w('darum-runde-7.html', HEAD('DeinPush – Darum, Runde 7') + f'''
<div class="vhead"><h1>Darum DeinPush · Runde 7</h1><p>Alle Bilder sind jetzt echtes HTML statt Bilddatei: gestochen scharf auf jedem Bildschirm, Schrift größer. Oben in der Seite stehen A, B1 und C; unten D1, E1 und F1. Die anderen Buchstaben sind Alternativen.</p>
<nav><a href="index.html">Zur Seite</a><a href="schritte-runde-7.html">Schritte · Runde 7</a></nav></div>{body}<div style="height:80px"></div></body></html>''')

# ---- Schritt-Varianten ----
# aktuelle Schritt-Bilder so, wie die Seite sie nach dem Skript zeigt
from playwright.sync_api import sync_playwright
with sync_playwright() as p_:
    b_ = p_.chromium.launch(); pg_ = b_.new_page()
    pg_.goto('file://' + R + 'index.html'); pg_.wait_for_timeout(500)
    cur = pg_.eval_on_selector_all('#fl-ablauf .sc-row .ui', 'els => els.map(e => e.innerHTML)')
    b_.close()
cur = [c.replace('file://' + R, '') for c in cur]
num = {'02': 1, '03': 2, '05': 4, '06': 5}
body = ''
for n, title, vs in S.VARIANTS:
    cells = ''
    for k, t, h in vs:
        h = phtml(h) if h else cur[num[n]]
        cells += f'<div><div class="mock"><div class="art"><div class="ui">{h}</div></div></div><p class="cap{" now" if k.endswith("A") else ""}"><b>{k}</b>{t}</p></div>'
    body += f'<section class="vsec"><h2>Schritt {n} <small>{title}</small></h2><div id="fl-ablauf" class="vw"><div class="vg four">{cells}</div></div></section>'
w('schritte-runde-7.html', HEAD('DeinPush – Schritte, Runde 7') + f'''
<div class="vhead"><h1>Schritte 02, 03, 05, 06 · Runde 7</h1><p>Je Schritt links die aktuelle Fassung (grau), daneben drei neue Varianten. Texte der Schritte bleiben gleich.</p>
<nav><a href="index.html">Zur Seite</a><a href="darum-runde-7.html">Darum · Runde 7</a></nav></div>{body}<div style="height:80px"></div></body></html>''')
print('ok', len(cur))

# ---- Runde 8 ----
body = ''
for title, vs in D.VARIANTS8:
    cl = ' four' if len(vs) == 4 else ''
    body += f'<section class="vsec"><h2>{title}</h2><div id="fl-warum" class="why vw"><div class="vg{cl}">' + ''.join(
        f'<div>{card(title.split(" · ")[0], h)}<p class="cap{" now" if "bisher" in t or "gewählt" in t else ""}"><b>{k}</b>{t}</p></div>' for k, t, h in vs) + '</div></div></section>'
w('darum-runde-8.html', HEAD('DeinPush – Darum, Runde 8').replace('.vg.four{grid-template-columns:repeat(4,1fr)}', '.vg.four{grid-template-columns:repeat(2,minmax(0,1fr))}') + f"""
<div class="vhead"><h1>Darum DeinPush · Runde 8</h1><p>B1 ist gesetzt. Konkurrenz und Content: links die bisherige Fassung (grau), daneben drei überarbeitete. Spart Zeit und Geld: vier neue Ideen.</p>
<nav><a href="index.html">Zur Seite</a><a href="darum-runde-7.html">Runde 7</a></nav></div>{body}<div style="height:80px"></div></body></html>""")
print('r8 ok')

# ---- Schritte Runde 8 ----
body = ''
for n, title, vs in S.VARIANTS8:
    cells = ''
    for k, t, h in vs:
        if h is None:
            h = phtml(S.REF8[k]) if k in S.REF8 else cur[num[n]]
            now = True
        else:
            h = phtml(h); now = False
        cells += f'<div><div class="mock"><div class="art"><div class="ui">{h}</div></div></div><p class="cap{" now" if now else ""}"><b>{k}</b>{t}</p></div>'
    body += f'<section class="vsec"><h2>Schritt {n} <small>{title}</small></h2><div id="fl-ablauf" class="vw"><div class="vg four">{cells}</div></div></section>'
w('schritte-runde-8.html', HEAD('DeinPush – Schritte, Runde 8') + f"""
<div class="vhead"><h1>Schritte · Runde 8</h1><p>Grau: Ausgangsfassung. Daneben die Verbesserungen. Bei Schritt 06 sind 6C und 6D zu einer Ansicht vereint.</p>
<nav><a href="index.html">Zur Seite</a><a href="schritte-runde-7.html">Runde 7</a><a href="darum-runde-8.html">Darum · Runde 8</a></nav></div>{body}<div style="height:80px"></div></body></html>""")
print('s8 ok')

# ---- Darum Runde 9 ----
body = ''
for title, vs in D.VARIANTS9:
    cl = ' four' if len(vs) != 3 else ''
    body += f'<section class="vsec"><h2>{title}</h2><div id="fl-warum" class="why vw"><div class="vg{cl}">' + ''.join(
        f'<div>{card(title.split(" · ")[0], h)}<p class="cap{" now" if t == "vorher" else ""}"><b>{k}</b>{t}</p></div>' for k, t, h in vs) + '</div></div></section>'
w('darum-runde-9.html', HEAD('DeinPush – Darum, Runde 9').replace('.vg.four{grid-template-columns:repeat(4,1fr)}', '.vg.four{grid-template-columns:repeat(2,minmax(0,1fr))}') + f"""
<div class="vhead"><h1>Darum DeinPush · Runde 9</h1><p>Auf der Seite stehen jetzt D7, E7.1 und H1. Fotos für Content per KI und die Verbindung von G3 + G4 zur Auswahl.</p>
<nav><a href="index.html">Zur Seite</a><a href="darum-runde-8.html">Runde 8</a></nav></div>{body}<div style="height:80px"></div></body></html>""")
print('r9 ok')

# ---- Schritte Runde 9 ----
body = ''
for n, title, vs in S.VARIANTS9:
    cells = ''.join(f'<div><div class="mock"><div class="art"><div class="ui">{phtml(h)}</div></div></div><p class="cap{" now" if "Runde" in t else ""}"><b>{k}</b>{t}</p></div>' for k, t, h in vs)
    body += f'<section class="vsec"><h2>Schritt {n} <small>{title}</small></h2><div id="fl-ablauf" class="vw"><div class="vg four">{cells}</div></div></section>'
w('schritte-runde-9.html', HEAD('DeinPush – Schritte, Runde 9') + f"""
<div class="vhead"><h1>Schritte · Runde 9</h1><p>2F und 6F stehen auf der Seite. Grau: Fassung aus Runde 8, daneben die Verbesserungen.</p>
<nav><a href="index.html">Zur Seite</a><a href="schritte-runde-8.html">Runde 8</a><a href="darum-runde-9.html">Darum · Runde 9</a></nav></div>{body}<div style="height:80px"></div></body></html>""")
print('s9 ok')

# ---- Darum Runde 10 ----
body = ''
for title, vs in D.VARIANTS10:
    cl = ' four' if len(vs) != 3 else ''
    body += f'<section class="vsec"><h2>{title}</h2><div id="fl-warum" class="why vw"><div class="vg{cl}">' + ''.join(
        f'<div>{card(title.split(" · ")[0], h)}<p class="cap{" now" if t == "vorher" else ""}"><b>{k}</b>{t}</p></div>' for k, t, h in vs) + '</div></div></section>'
w('darum-runde-10.html', HEAD('DeinPush – Darum, Runde 10').replace('.vg.four{grid-template-columns:repeat(4,1fr)}', '.vg.four{grid-template-columns:repeat(2,minmax(0,1fr))}') + f"""
<div class="vhead"><h1>Darum DeinPush · Runde 10</h1><p>Auf der Seite: D7a, E7.5 mit deinem Foto, H2 mit €-Stufen.</p>
<nav><a href="index.html">Zur Seite</a><a href="darum-runde-9.html">Runde 9</a></nav></div>{body}<div style="height:80px"></div></body></html>""")
print('r10 ok')
