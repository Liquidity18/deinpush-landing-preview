# Footer-Varianten Runde 7 -> footer-runde-7.html
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from runde7_darum import CK, SP, CHEV, ARROW, LOCK

R = os.path.abspath(os.path.dirname(__file__) + '/..') + '/'
SH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>'
Q = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M9.3 9.2a2.8 2.8 0 1 1 3.9 2.6c-.8.4-1.2 1-1.2 1.9M12 16.8v.01"/></svg>'
PLATS = [('instagram', 'Instagram'), ('tiktok', 'TikTok'), ('youtube', 'YouTube'), ('facebook', 'Facebook'), ('twitch', 'Twitch')]
DE = 'https://dein-push.de/'
COLS = {
    'Produkt': [('Funktionen', 'index.html#fl-warum'), ('Preise', 'preise.html'), ('So funktioniert’s', 'index.html#fl-ablauf'), ('Erfahrungen', 'index.html#fl-stimmen')],
    'Hilfe': [('FAQ', 'index.html#fl-fragen'), ('Kontakt', 'kontakt.html')],
    'Rechtliches': [('Impressum', 'https://deinpush.de/impressum'), ('Datenschutz', 'https://deinpush.de/privacy'), ('AGB', 'https://deinpush.de/terms-of-service'), ('Widerrufsbelehrung', 'https://deinpush.de/refund-policy'), ('Vertrag widerrufen', 'https://deinpush.de/vertrag-widerrufen')],
}
TRUST = ['DSGVO-konform', 'SOC 2 Typ II', 'Zahlungen nach PCI DSS', '256-Bit-Verschlüsselung']
TAG = 'DeinPush ist dein KI-Arbeitsplatz für Social Media: Konkurrenzanalyse, KI-Content, Planung und Auswertung an einem Ort.'
LEGAL = 'DeinPush ist eine Software für Social-Media-Analyse, KI-gestützte Content-Erstellung und Beitragsplanung. Meta, Google, Facebook, Instagram, TikTok, YouTube, Twitch und deren Tochterunternehmen sind weder mit DeinPush verbunden noch unterstützen oder sponsern sie DeinPush. Alle Logos, Marken und Markennamen gehören ihren jeweiligen Inhabern.'

def col(t, extra=''):
    return f'<div class="fc"><h4>{t}</h4>' + ''.join(f'<a href="{h}">{x}</a>' for x, h in COLS[t]) + extra + '</div>'
def platcol():
    return '<div class="fc"><h4>Plattformen</h4>' + ''.join(f'<a href="index.html#start"><img src="{f}-a.svg" alt="">{n}</a>' for f, n in PLATS) + '</div>'
LOC = f'<div class="loc"><span class="ddb">🇩🇪 Deutsch{CHEV}</span><span class="ddb">€ EUR{CHEV}</span></div>'
def trust(cls=''): return f'<span class="trs {cls}">' + ''.join(f'<span>{SH}{t}</span>' for t in TRUST) + '</span>'
COPY = '<span class="cp">© 2026 DeinPush. Alle Rechte vorbehalten.</span>'
LOGO = '<a href="index.html#start" style="display:inline-block;line-height:0"><img class="lg" src="deinpush-logo.svg" alt="DeinPush"></a>'
ICONS = ''.join(f'<img src="{f}-a.svg" alt="">' for f, _ in PLATS)
BTN = f'<a class="fbtn" href="https://deinpush.de/start#fl-plattform">Jetzt starten {ARROW}</a>'

V = []
# 1 CTA-Leiste oben im Footer
V.append(('F1', 'Abschluss-Leiste oben, darunter wie bisher', f'''<footer class="fx v1"><div class="top"><div><b>Bereit für deinen nächsten Post?</b><span>Konto erstellen, Profil verbinden, die KI legt los.</span></div><div class="pls">{ICONS}</div>{BTN}</div>
<div class="main"><div class="brand">{LOGO}<p>{TAG}</p>{LOC}</div>{col("Produkt")}{col("Hilfe")}{col("Rechtliches")}</div>
<div class="bot">{COPY}{trust()}</div></footer>'''))
# 2 Plattformen-Spalte + Hilfe-Karte
V.append(('F2', 'Vier volle Spalten: Plattformen dazu, Hilfe als Karte', f'''<footer class="fx v2"><div class="main"><div class="brand">{LOGO}<p>{TAG}</p>{LOC}</div>{col("Produkt")}{platcol()}{col("Rechtliches")}
<div class="help"><span class="hi">{Q}</span><b>Fragen?</b><p>Antworten auf die häufigsten Fragen findest du im FAQ. Sonst schreib uns.</p><a class="fbtn sm" href="https://deinpush.de/contact">{MAIL}Kontakt</a><a class="lk" href="index.html#fl-fragen">Zum FAQ {ARROW}</a></div></div>
<div class="bot">{COPY}{trust()}</div></footer>'''))
# 3 Navy mit großer Wortmarke
V.append(('F3', 'Dunkel wie der Abschluss-Block, große Wortmarke unten', f'''<footer class="fx v3"><div class="main"><div class="brand"><b class="cl">Mach aus Ideen fertige Posts.</b><p>{TAG}</p>{BTN}</div>{col("Produkt")}{col("Hilfe")}{col("Rechtliches")}</div>
<div class="bot">{COPY}{trust("lt")}</div><div class="big">deinpush</div></footer>'''))
# 4 Produktvorschau links
MINI = f'''<div class="mini"><div class="mh"><b>Diese Woche</b><span class="g">{CK}3 geplant</span></div>
<div class="mr"><img src="people/mia.webp" alt=""><span><b>Reel · Morgenroutine</b><small><img src="instagram-a.svg" alt="">Mo, 18:00</small></span><i class="on"></i></div>
<div class="mr"><img src="people/luca.webp" alt=""><span><b>Karussell · Café-Test</b><small><img src="tiktok-a.svg" alt="">Mi, 12:30</small></span><i class="on"></i></div></div>'''
V.append(('F4', 'Links Marke mit kleiner Produktvorschau, rechts die Spalten', f'''<footer class="fx v4"><div class="main"><div class="brand">{LOGO}<p>{TAG}</p>{MINI}</div>
<div class="cols">{col("Produkt")}{col("Hilfe")}{col("Rechtliches")}<div class="trbox">{trust("stk")}</div></div></div>
<div class="bot">{COPY}{LOC}</div></footer>'''))
# 5 Zentriert, kompakt
V.append(('F5', 'Kompakt und zentriert: Logo, Link-Zeile, Vertrauen als Chips', f'''<footer class="fx v5"><div class="c">{LOGO}<p>{TAG}</p><div class="pls">{ICONS}</div>
<nav>{"".join(f'<a href="{h}">{x}</a>' for k in ("Produkt","Hilfe") for x,h in COLS[k])}</nav>
{trust("chip")}<div class="hr"></div><div class="bot">{COPY}<nav class="sm">{"".join(f'<a href="{h}">{x}</a>' for x,h in COLS["Rechtliches"])}</nav>{LOC}</div></div></footer>'''))

CSS = '''
body{background:#F6F7FB}
.vsec{max-width:1320px;margin:0 auto;padding:40px 30px 0}
.cap{display:flex;gap:8px;align-items:baseline;margin:0 0 14px;font:600 15px/1.4 var(--font);color:var(--muted)}
.cap b{padding:5px 9px;border-radius:7px;background:var(--brand-blue);color:#fff;font:900 13px/1 var(--font)}
.cap.now b{background:#9AA2B6}
.lgl{margin:14px 4px 0;font:500 12px/1.6 var(--font);color:#8A92A8}
.fx{--n:#00053D;--b:#0177FC;--m:#5D6680;position:relative;overflow:hidden;padding:56px 56px 0;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E8EBF3;font-family:var(--font);color:var(--n);text-align:left}
.fx a{color:inherit;text-decoration:none}
.fx .lg{height:40px;width:auto;display:block}
.fx .main{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:40px}
.fx .brand p{margin:16px 0 20px;max-width:340px;font:500 15px/1.6 var(--font);color:var(--m)}
.fx h4{margin:4px 0 18px;font:800 13px/1 var(--font);letter-spacing:.08em;text-transform:uppercase}
.fx .fc a{display:flex;align-items:center;gap:10px;margin-bottom:13px;font:500 16px/1.3 var(--font);color:var(--m)}
.fx .fc a:hover{color:var(--b)}
.fx .fc a img{width:20px;height:20px;border-radius:5px}
.fx .loc{display:flex;gap:10px}
.fx .ddb{display:inline-flex;align-items:center;gap:8px;padding:9px 12px;border-radius:11px;box-shadow:inset 0 0 0 1px #E3E7EF;font:700 14px/1 var(--font)}.fx .ddb svg{width:14px;height:14px;color:#8A92A8}
.fx .bot{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-top:40px;padding:22px 0 26px;border-top:1px solid #EDF0F5}
.fx .cp{font:700 14px/1 var(--font)}
.fx .trs{display:flex;flex-wrap:wrap;gap:8px 22px}
.fx .trs span{display:inline-flex;align-items:center;gap:7px;font:600 13px/1 var(--font);color:var(--m)}.fx .trs svg{width:17px;height:17px;color:#16A34A}
.fx .fbtn{display:inline-flex;align-items:center;justify-content:center;gap:9px;height:52px;padding:0 24px;border-radius:14px;background:var(--b);color:#fff!important;font:800 16px/1 var(--font);white-space:nowrap}
.fx .fbtn svg{width:18px;height:18px}
.fx .fbtn.sm{height:42px;padding:0 16px;font-size:14px;border-radius:11px}
.fx .pls{display:flex;gap:8px}.fx .pls img{width:36px;height:36px;padding:7px;border-radius:11px;background:#fff;box-shadow:0 0 0 1px #E3E7EF}

/* F1 */
.v1 .top{display:flex;align-items:center;gap:28px;margin-bottom:48px;padding:26px 28px;border-radius:14px;background:linear-gradient(100deg,#EAF2FE,#F3F0FF)}
.v1 .top>div:first-child{flex:1}.v1 .top b{display:block;font:800 22px/1.2 var(--font)}.v1 .top span{display:block;margin-top:6px;font:500 15px/1.4 var(--font);color:var(--m)}

/* F2 */
.v2 .main{grid-template-columns:1.4fr 1fr 1fr 1fr 1.25fr;gap:32px}
.v2 .help{align-self:start;padding:22px;border-radius:20px;background:#F5F8FE;box-shadow:inset 0 0 0 1px #E3ECFA}
.v2 .help .hi{display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:#fff;color:var(--b);box-shadow:0 0 0 1px #E3ECFA}.v2 .help .hi svg{width:22px;height:22px}
.v2 .help b{display:block;margin-top:14px;font:800 18px/1.2 var(--font)}
.v2 .help p{margin:6px 0 16px;font:500 14px/1.5 var(--font);color:var(--m)}
.v2 .help .lk{display:inline-flex;align-items:center;gap:6px;margin-left:14px;font:700 14px/1 var(--font);color:var(--b)}.v2 .help .lk svg{width:14px;height:14px}

/* F3 */
.v3{background:#00053D;color:#fff;box-shadow:none;--m:#AEB7CF}
.v3 .cl{display:block;font:800 30px/1.15 var(--font);max-width:360px}
.v3 .brand p{margin:14px 0 24px}
.v3 h4{color:#fff}.v3 .fc a:hover{color:#fff}
.v3 .bot{border-color:rgba(255,255,255,.12)}
.v3 .trs.lt svg{color:#6EE7A0}
.v3 .cp{color:#fff}
.v3 .big{margin:4px -6px -0.21em;font:900 clamp(90px,17vw,238px)/1 var(--font);letter-spacing:-.05em;color:transparent;background:linear-gradient(180deg,rgba(1,119,252,.55),rgba(1,119,252,0) 85%);-webkit-background-clip:text;background-clip:text;text-align:center;user-select:none}

/* F4 */
.v4 .main{grid-template-columns:1.1fr 2fr;gap:56px}
.v4 .cols{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}
.v4 .trbox{grid-column:1/-1;padding:18px 20px;border-radius:16px;background:#F6F8FC}
.v4 .trs.stk{gap:10px 26px}
.v4 .mini{max-width:340px;padding:16px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 22px 40px -26px rgba(0,16,75,.45)}
.v4 .mini .mh{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}.v4 .mini .mh b{font:800 14px/1 var(--font)}
.v4 .mini .g{display:inline-flex;align-items:center;gap:4px;padding:5px 9px;border-radius:99px;background:#E6F6EC;color:#16A34A;font:800 11px/1 var(--font)}.v4 .mini .g svg{width:11px;height:11px}
.v4 .mini .mr{display:flex;align-items:center;gap:10px;padding:9px 0;border-top:1px solid #F0F2F7}
.v4 .mini .mr>img{width:34px;height:42px;border-radius:8px;object-fit:cover}
.v4 .mini .mr span{flex:1}.v4 .mini .mr b{display:block;font:700 12.5px/1.2 var(--font)}
.v4 .mini .mr small{display:flex;align-items:center;gap:5px;margin-top:4px;font:500 11px/1 var(--font);color:var(--m)}.v4 .mini .mr small img{width:13px;height:13px}
.v4 .mini .mr i{width:30px;height:18px;border-radius:99px;background:var(--b);position:relative}.v4 .mini .mr i::after{content:"";position:absolute;right:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#fff}

/* F5 */
.v5 .c{display:flex;flex-direction:column;align-items:center;text-align:center}
.v5 .c>p{margin:14px 0 22px;max-width:520px;font:500 15px/1.6 var(--font);color:var(--m)}
.v5 nav{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 28px;margin-top:26px}
.v5 nav a{font:700 16px/1 var(--font)}.v5 nav a:hover{color:var(--b)}
.v5 .trs.chip{justify-content:center;margin-top:28px;gap:10px;padding:0;border:0;box-shadow:none;background:none}
.v5 .trs.chip span{padding:9px 14px;border-radius:99px;background:#F3FBF6;box-shadow:inset 0 0 0 1px #D5F0DF;color:#127A3D}
.v5 .hr{align-self:stretch;height:1px;margin-top:36px;background:#EDF0F5}
.v5 .bot{align-self:stretch;margin-top:0;border:0}
.v5 nav.sm{margin:0;gap:8px 18px}.v5 nav.sm a{font:500 13.5px/1 var(--font);color:var(--m)}

@media(max-width:1000px){.fx{padding:36px 24px 0}.fx .main,.v2 .main{grid-template-columns:1fr 1fr}.fx .brand,.v2 .help{grid-column:1/-1}.v4 .main{grid-template-columns:1fr}.v4 .cols{grid-template-columns:1fr 1fr}.v1 .top{flex-wrap:wrap}}
'''

def page():
    cur = open(R + 'index.html').read()
    i = cur.find('<footer'); j = cur.find('</footer>') + 9
    now = f'<section class="vsec"><p class="cap now"><b>F0</b>aktuell auf der Seite</p><div class="ftv"><div class="wrap" style="padding:0;max-width:none">{cur[i:j]}</div></div></section>'
    body = now + ''.join(f'<section class="vsec"><p class="cap"><b>{k}</b>{t}</p>{h}<p class="lgl">{LEGAL}</p></section>' for k, t, h in V)
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – Footer, Runde 7</title>
<link rel="stylesheet" href="shared/base.css?v=r7"><link rel="stylesheet" href="themes/deinpush.css?v=r7"><link rel="stylesheet" href="shared/variants.css?v=r7"><style>{CSS}</style></head><body class="brand-deinpush">
<div class="vhead"><h1>Footer · Runde 7</h1><p>Oben die aktuelle Fassung, darunter fünf Varianten mit denselben Links und Texten.</p><nav><a href="index.html">Zur Seite</a><a href="darum-runde-7.html">Darum · Runde 7</a><a href="schritte-runde-7.html">Schritte · Runde 7</a></nav></div>{body}<div style="height:80px"></div></body></html>'''

open(R + 'footer-runde-7.html', 'w').write(page())
print('ok')

# =================== Runde 8 · F1 weiter ===================
def seccol(title='Sicherheit'):
    return f'<div class="fc scol"><h4>{title}</h4>' + ''.join(f'<span>{SH}{t}</span>' for t in TRUST) + '</div>'
AVS = '<span class="avs">' + ''.join(f'<img src="people/{n}.webp" alt="">' for n in ('lena', 'jonas', 'sophie', 'luca')) + '</span>'
GHOST = f'<a class="fbtn gh" href="index.html#fl-ablauf">So funktioniert’s</a>'
V8 = []
V8.append(('F6', 'Wie F1, Vertrauen als eigene Spalte „Sicherheit“', f'''<footer class="fx v1 v6"><div class="top"><div><b>Bereit für deinen nächsten Post?</b><span>Konto erstellen, Profil verbinden, die KI legt los.</span></div><div class="pls">{ICONS}</div>{BTN}</div>
<div class="main m5"><div class="brand">{LOGO}<p>{TAG}</p>{LOC}</div>{col("Produkt")}{col("Hilfe")}{col("Rechtliches")}{seccol()}</div>
<div class="bot">{COPY}<div class="pls">{ICONS}</div></div></footer>'''))
V8.append(('F7', 'Dunkle Abschluss-Leiste, Sicherheit als Spalte, Sprache unten rechts', f'''<footer class="fx v7"><div class="top dk"><div><b>Mach aus Ideen fertige Posts.</b><span>Analysiere, erstelle und plane deine Inhalte an einem Ort.</span></div>{BTN}</div>
<div class="main m5"><div class="brand">{LOGO}<p>{TAG}</p><div class="pls">{ICONS}</div></div>{col("Produkt")}{col("Hilfe")}{col("Rechtliches")}{seccol()}</div>
<div class="bot">{COPY}{LOC}</div></footer>'''))
V8.append(('F8', 'Leiste mit Creator-Avataren und zwei Knöpfen, Vertrauen als Chips unter der Marke', f'''<footer class="fx v1 v8"><div class="top"><div class="who">{AVS}<div><b>Bereit für deinen nächsten Post?</b><span>25.000+ Creator planen schon mit DeinPush.</span></div></div><div class="two">{GHOST}{BTN}</div></div>
<div class="main"><div class="brand">{LOGO}<p>{TAG}</p>{trust("chip2")}</div>{col("Produkt")}{col("Hilfe")}{col("Rechtliches")}</div>
<div class="bot">{COPY}{LOC}</div></footer>'''))
V8.append(('F9', 'Leiste als Karte über dem Rand, fünf Spalten inkl. Sicherheit', f'''<div class="lift fx0"><div class="top fl"><div><b>Bereit für deinen nächsten Post?</b><span>Konto erstellen, Profil verbinden, die KI legt los.</span></div><div class="pls">{ICONS}</div>{BTN}</div>
<footer class="fx v9"><div class="main m5"><div class="brand">{LOGO}<p>{TAG}</p></div>{col("Produkt")}{col("Hilfe")}{col("Rechtliches")}{seccol("Sicher & geprüft")}</div>
<div class="bot">{COPY}{LOC}</div></footer></div>'''))

CSS8 = '''
.fx .main.m5{grid-template-columns:1.45fr 1fr .9fr 1.05fr 1.2fr;gap:32px}
.fx .fc.scol span{display:flex;align-items:center;gap:9px;margin-bottom:13px;font:600 15px/1.3 var(--font);color:var(--m)}
.fx .fc.scol svg{flex:none;width:18px;height:18px;color:#16A34A}
.fx .mu{font:500 13.5px/1 var(--font);color:var(--m)}
.v7 .top.dk{display:flex;align-items:center;gap:28px;margin-bottom:48px;padding:28px 30px;border-radius:14px;background:#00053D;background-image:radial-gradient(120% 140% at 100% 0,rgba(1,119,252,.45),transparent 55%)}
.v7 .top.dk>div{flex:1}.v7 .top.dk b{display:block;font:800 24px/1.2 var(--font);color:#fff}.v7 .top.dk span{display:block;margin-top:6px;font:500 15px/1.4 var(--font);color:#B9C3DD}
.v7 .brand .pls{margin-top:4px}
.v8 .top .who{flex:1;display:flex;align-items:center;gap:16px}
.v8 .top .avs{display:flex;flex:none;padding-left:10px}.v8 .avs img{width:42px;height:42px;border-radius:50%;object-fit:cover;margin-left:-10px;border:3px solid #fff}
.v8 .two{display:flex;gap:10px}
.fx .fbtn.gh{background:#fff;color:var(--n)!important;box-shadow:inset 0 0 0 1px #D9E0EC}
.fx .trs.chip2{flex-direction:column;align-items:flex-start;gap:8px}
.fx .trs.chip2 span{padding:8px 12px;border-radius:10px;background:#F3FBF6;box-shadow:inset 0 0 0 1px #D5F0DF;color:#127A3D}
.lift{position:relative;padding-top:60px}
.lift .top.fl{position:absolute;left:48px;right:48px;top:0;z-index:2;display:flex;align-items:center;gap:28px;padding:26px 30px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E3E9F4,0 30px 60px -30px rgba(10,40,110,.35)}
.lift .top.fl>div:first-child{flex:1}.lift .top.fl b{display:block;font:800 22px/1.2 var(--font)}.lift .top.fl span{display:block;margin-top:6px;font:500 15px/1.4 var(--font);color:#5D6680}
.lift .pls{display:flex;gap:8px}.lift .pls img{width:36px;height:36px;padding:7px;border-radius:11px;background:#fff;box-shadow:0 0 0 1px #E3E7EF}
.lift .fbtn{display:inline-flex;align-items:center;justify-content:center;gap:9px;height:52px;padding:0 24px;border-radius:14px;background:#0177FC;color:#fff;font:800 16px/1 var(--font);white-space:nowrap;text-decoration:none}.lift .fbtn svg{width:18px;height:18px}
.lift .top.fl b,.lift .top.fl span{font-family:var(--font);color:#00053D}.lift .top.fl span{color:#5D6680}
.v9{padding-top:120px;background:linear-gradient(180deg,#F1F6FF,#fff 160px)}
@media(max-width:1000px){.fx .main.m5{grid-template-columns:1fr 1fr}.v7 .top.dk,.v8 .top,.v8 .two{flex-wrap:wrap}.lift .top.fl{position:static;flex-wrap:wrap}.lift{padding-top:0}.v9{padding-top:36px}}
'''
def page8():
    body = ''.join(f'<section class="vsec"><p class="cap{" now" if k == "F1" else ""}"><b>{k}</b>{t}</p>{h}<p class="lgl">{LEGAL}</p></section>' for k, t, h in [V[0]] + V8)
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – Footer, Runde 8</title>
<link rel="stylesheet" href="shared/base.css?v=r8"><link rel="stylesheet" href="themes/deinpush.css?v=r8"><link rel="stylesheet" href="shared/variants.css?v=r8"><style>{CSS}{CSS8}</style></head><body class="brand-deinpush">
<div class="vhead"><h1>Footer · Runde 8</h1><p>F1 (grau) ist die Basis. F6, F7 und F9 haben die Vertrauens-Punkte als eigene Spalte wie Produkt, Hilfe und Rechtliches.</p><nav><a href="index.html">Zur Seite</a><a href="footer-runde-7.html">Runde 7</a></nav></div>{body}<div style="height:80px"></div></body></html>'''
open(R + 'footer-runde-8.html', 'w').write(page8())
print('f8 ok')

# ---- F9 für die Seite ----
def f9_page():
    h = [x for x in V8 if x[0] == 'F9'][0][2]
    # ohne die schwebende Abschluss-Karte: normaler Footer
    h = h[h.find('<footer'):h.rfind('</div>')]
    h = h.replace('<footer class="fx v9">', '<footer class="fx v9 plain">', 1)
    h = h.replace('index.html#', '#').replace(LOC, '{{LOC}}')
    h = h.replace('<a href="#start" style=', '<a href="#top" style=')
    return h + f'<p class="legal-out">{LEGAL}</p>'
open(R + 'build/brands/dp-footer.html', 'w').write(f9_page())
import re as _re
page_css = CSS.split('.fx{--n:', 1)[1]
page_css = '.fx{--n:' + page_css
open(R + 'themes/dp-footer.css', 'w').write('/* Footer F9, erzeugt von tools/footer7.py */\n' + page_css + CSS8 + '\n.ftx .fx{overflow:visible}.ftx .wrap{padding-top:0}.ftx .legal-out{margin:14px 4px 0}\n.ftv.ftx footer.fx.v9{padding:120px 56px 0}\n.ftv.ftx footer.fx.v9.plain{padding:56px 56px 0;background:#fff;border:1px solid var(--line);box-shadow:none}\n.ftx .fx .fc{display:block;gap:0}.ftx .fx .fc h4{margin-bottom:16px}.ftx .fx .fc a,.ftx .fx .fc.scol span{display:flex;align-items:center;margin:0 0 11px;padding:0;min-height:20px;font:500 15px/1.3 var(--font)}.ftx .fx .fc.scol span{font-weight:600}.ftx .fx .brand p{font-size:14px;line-height:1.6}.ftx .fx .ddb{padding:7px 10px;border:1px solid var(--line);border-radius:10px;box-shadow:none;font:700 13px/1 var(--font)}\n@media(max-width:1000px){.ftv.ftx footer.fx.v9,.ftv.ftx footer.fx.v9.plain{padding:36px 24px 0}}\n')
print('f9 page ok')
