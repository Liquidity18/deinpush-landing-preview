# Erzeugt preise.html und kontakt.html im neuen DeinPush-Design.
# Kopf, Abschluss-Banner, FAQ-Baustein, Footer und Skripte kommen aus der gebauten index.html,
# damit alles gleich aussieht. Aufruf nach node build/build.mjs: python3 tools/unterseiten.py
import json, os, re

R = os.path.abspath(os.path.dirname(__file__) + '/..') + '/'
idx = open(R + 'index.html').read()

def cut(start, end_marker, frm=0):
    i = idx.find(start, frm); j = idx.find(end_marker, i)
    return idx[i:j]

head = idx[:idx.find('<body')]
body_tag = re.search(r'<body[^>]*>', idx).group(0)
header = cut('<header>', '</header>') + '</header>'
final = cut('<section class="final2"', '</section>') + '</section>'
faq_sec = cut('<section', '</section>', idx.find('id="fl-fragen"') - 200)
faq_sec = faq_sec[faq_sec.find('<section'):] + '</section>'
ft_i = idx.find('<div class="ftv ftx"'); sc_i = idx.find('<script', ft_i)
footer = idx[ft_i:sc_i]
scripts = idx[sc_i:]

def local(h):
    return re.sub(r'href="#(fl-[a-z]+)"', r'href="index.html#\1"', h)
header, footer, final = local(header), local(footer), local(final)

SP = '<svg viewBox="0 0 24 26" fill="currentColor">' + re.sub(r'^<svg[^>]*>|</svg>\s*$', '', open(R + 'ki-spark.svg').read().strip()).replace('fill="#0176FB"', '') + '</svg>'
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
DASH = '<span class="no">—</span>'
ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m9 5 7 7-7 7"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>'
COPY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>'
EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"/></svg>'
SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>'
I_UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/></svg>'
I_ROCKET = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 15c-1.5 1.3-2 4-2 6 2 0 4.7-.5 6-2"/><path d="M9 15 6 12c1.5-5 5.5-9 13-9 0 7.5-4 11.5-9 13z"/><circle cx="14.5" cy="9.5" r="1.8"/></svg>'

LIVE_PRICING = 'https://deinpush.de/pricing'

PLANS = [
    dict(k='starter', n='Starter', ic=I_UP, d='Stetiges Wachstum für Konten, die gerade starten.', old='199',
         m=('49', '1,60'), y=('29', '0,90', '239'), hi='KI-gestützte Zielgruppensuche', inc='Das ist enthalten:',
         f=['Aktivierung innerhalb von 24 Stunden', 'Auswertung in Echtzeit', 'Jederzeit kündbar']),
    dict(k='plus', n='Plus', ic=SP, d='Stärkeres Wachstum mit KI-gestützter Ausrichtung.', old='399',
         m=('89', '2,90'), y=('59', '1,90', '339'), hi='Gezielte Sichtbarkeits-Automatik', inc='Alles aus Starter, dazu:',
         f=['DeinPush AI', 'Ausrichtung auf Mitbewerber', 'Passende Nische', 'Profil-Optimierer', '15 KI-Beiträge/Monat', 'Auswertung in Echtzeit', 'Jederzeit kündbar'], top=True),
    dict(k='pro', n='Pro', ic=I_ROCKET, d='Schnelleres Wachstum mit persönlicher Betreuung.', old='699',
         m=('299', '9,90'), y=('189', '6,30', '1.289'), hi='Erweiterte Sichtbarkeits-Automatik', inc='Alles aus Plus, dazu:',
         f=['DeinPush AI', 'Boost Post', 'Persönlicher Ansprechpartner', 'Inhalts-Vorlagen', '30 KI-Beiträge/Monat', 'Wöchentliche PDF-Berichte', 'Bevorzugter Support', 'Jederzeit kündbar']),
]

def plan(p):
    feats = ''.join(f'<li><i>{CK}</i>{x}</li>' for x in p['f'])
    return f'''<article class="plan{' top' if p.get('top') else ''}">{'<span class="ribbon">'+SP+'Am beliebtesten</span>' if p.get('top') else ''}
<div class="ph"><span class="pic">{p['ic']}</span><b>{p['n']}</b><span class="day" data-m="{p['m'][1]} €/Tag" data-y="{p['y'][1]} €/Tag">{p['m'][1]} €/Tag</span></div>
<p class="pd">{p['d']}</p>
<div class="pr"><s>{p['old']} €</s><b data-m="{p['m'][0]} €" data-y="{p['y'][0]} €">{p['m'][0]} €</b><span>/Monat</span></div>
<p class="bill" data-m="monatliche Abrechnung" data-y="jährliche Abrechnung · {p['y'][2]} € gespart">monatliche Abrechnung</p>
<a class="pbtn" href="{LIVE_PRICING}">Jetzt starten {ARR}</a>
<div class="feat"><i>{SP}</i>{p['hi']}</div>
<p class="inc">{p['inc']}</p><ul>{feats}</ul></article>'''

YES = f'<span class="yes">{CK}</span>'
CMP = [
    ('Wachstum & Interaktion', [
        ('Kern-Automatik', 'KI-gestützte Zielgruppensuche', 'Gezielte Sichtbarkeits-Automatik', 'Erweiterte Sichtbarkeits-Automatik'),
        ('Zielgruppensuche', YES, YES, YES), ('Wachstum rund um die Uhr', YES, YES, YES), ('DeinPush AI', DASH, YES, YES)]),
    ('KI & Ausrichtung', [
        ('Profil-Optimierer', DASH, YES, YES), ('Ausrichtung auf Mitbewerber & Nische', DASH, YES, YES),
        ('Ortsfilter', YES, YES, YES), ('Demografie-Filter', YES, YES, YES), ('Ausrichtung nach Sprache', YES, YES, YES),
        ('KI-Beiträge / Monat', DASH, '15/Monat', '30/Monat')]),
    ('Auswertung & Betreuung', [
        ('Auswertung in Echtzeit', YES, YES, YES), ('Boost Post', DASH, DASH, YES), ('Inhalts-Vorlagen', DASH, DASH, YES),
        ('Wöchentliche PDF-Berichte', DASH, DASH, YES), ('Persönlicher Ansprechpartner', DASH, DASH, YES)]),
]
def cmp_table():
    head = '<div class="cr ch"><span></span>' + ''.join(f'<span class="{"top" if p.get("top") else ""}"><b>{p["n"]}</b><em data-m="{p["m"][0]} €" data-y="{p["y"][0]} €">{p["m"][0]} €</em><small>/Monat</small><a href="{LIVE_PRICING}">Jetzt starten</a></span>' for p in PLANS) + '</div>'
    rows = ''
    for g, rs in CMP:
        rows += f'<div class="cg">{g}</div>' + ''.join('<div class="cr"><span>' + r[0] + '</span>' + ''.join(f'<span class="{"top" if k == 1 else ""}">{x}</span>' for k, x in enumerate(r[1:])) + '</div>' for r in rs)
    return f'<div class="cmp">{head}{rows}</div>'

FAQ_PRICING = [
    ['Ist DeinPush sicher für mein Social-Media-Konto?', 'Ja. DeinPush verbindet sich über sichere, offizielle Methoden. Du behältst die volle Kontrolle über dein Konto. Über 25.000 Konten vertrauen uns.'],
    ['Welche Tools sind bei DeinPush enthalten?', 'Wettbewerbsanalyse, KI-gestützte Content-Erstellung (Viral-Bibliothek, KI-Diashows und Remix), intelligente Planung und Performance-Analysen – alles auf einer Plattform.'],
    ['Wie funktioniert die Wettbewerbsanalyse?', 'DeinPush analysiert Konten von Wettbewerbern in deiner Nische und zeigt Muster bei Inhalten und Trends bei der Performance. Mit KI-Remix machst du aus erfolgreichen Ideen eigene Beiträge.'],
    ['Was unterscheidet DeinPush von anderen Social-Media-Tools?', 'Wir verbinden Wettbewerbsanalyse und KI-gestützte Content-Workflows auf einer Plattform. Deine Ergebnisse hängen von deiner Nische ab und davon, wie regelmäßig du veröffentlichst.'],
    ['Funktioniert das für jede Art von Konto?', 'Ja. Ob Fitness, Mode, Food oder ein anderes Thema – DeinPush passt die Tools an deine Nische an.'],
    ['Ist DeinPush eine Software für Social-Media-Management?', 'Ja. DeinPush ist eine Software für Wettbewerbsanalyse, KI-gestützte Content-Erstellung, Beitragsplanung und Workflow-Automatisierung. Es ist kein Marktplatz für Interaktionen, kein Bot-Dienst und kein Anbieter von Kennzahlen ohne Aussagekraft.'],
    ['Wie lauten eure Rückerstattungsbedingungen?', 'Du kannst innerhalb von 30 Tagen nach dem Kauf eine Rückerstattung beantragen. Unser Support-Team prüft den Antrag und entscheidet darüber. Rückerstattungen gelten nicht für Gratisguthaben oder Aktionsleistungen. DeinPush garantiert keine bestimmten Ergebnisse auf den Plattformen. Die vollständigen Bedingungen findest du in unseren Rückerstattungs- und Abrechnungsrichtlinien.'],
]

CSS = '''
.sub-hero{position:relative;padding:72px 0 40px;text-align:center;background:var(--sec-grad),#fff}
.sub-hero .wrap{position:relative}
.sub-hero h1{margin:18px auto 0;max-width:900px;font:900 clamp(34px,5vw,60px)/1.08 var(--font);letter-spacing:-.02em;color:var(--brand-navy)}
.sub-hero h1 .hl{color:var(--brand-blue)}
.sub-hero .lead{max-width:640px;margin:18px auto 0;font:500 17px/1.6 var(--font);color:var(--brand-text,#3D4566)}
.sub-hero .fine{max-width:620px;margin:10px auto 0;font:500 13.5px/1.55 var(--font);color:var(--muted)}
.bill-sw{display:inline-flex;align-items:center;gap:4px;margin-top:28px;padding:5px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px #E3E8F1,0 10px 24px -16px rgba(10,40,110,.35)}
.bill-sw button{position:relative;height:42px;padding:0 20px;border:0;border-radius:10px;background:none;font:700 15px/1 var(--font);color:var(--muted);cursor:pointer}
.bill-sw button.on{background:var(--brand-navy);color:#fff}
.bill-sw em{margin-left:8px;padding:4px 8px;border-radius:99px;background:#E6F6EC;color:#16A34A;font:800 11.5px/1 var(--font);font-style:normal}
.bill-sw button.on em{background:#16A34A;color:#fff}
.plans{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;max-width:1120px;margin:36px auto 0;text-align:left;align-items:start}
.plan{position:relative;padding:26px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 24px 48px -32px rgba(0,16,75,.35)}
.plan.top{box-shadow:0 0 0 2px var(--brand-blue),0 30px 60px -30px rgba(1,119,252,.45)}
.ribbon{position:absolute;left:50%;top:-14px;transform:translateX(-50%);display:inline-flex;align-items:center;gap:6px;padding:7px 14px;border-radius:99px;background:var(--brand-blue);color:#fff;font:800 12px/1 var(--font);letter-spacing:.04em;text-transform:uppercase;white-space:nowrap}
.ribbon svg{width:13px;height:14px}
.ph{display:flex;align-items:center;gap:10px}
.ph .pic{display:grid;place-items:center;width:38px;height:38px;border-radius:11px;background:var(--brand-sky);color:var(--brand-blue)}.ph .pic svg{width:20px;height:20px}
.ph b{flex:1;font:800 20px/1 var(--font);color:var(--brand-navy)}
.ph .day{padding:6px 9px;border-radius:8px;background:#F3F5F9;font:700 12px/1 var(--font);color:var(--muted)}
.pd{margin:14px 0 0;font:500 14.5px/1.5 var(--font);color:var(--muted);min-height:44px}
.pr{display:flex;align-items:baseline;gap:8px;margin-top:16px}
.pr s{font:600 18px/1 var(--font);color:#A3ABBC}
.pr b{font:900 44px/1 var(--font);letter-spacing:-.02em;color:var(--brand-navy)}
.pr span{font:600 15px/1 var(--font);color:var(--muted)}
.bill{margin:8px 0 0;font:500 13px/1.4 var(--font);color:var(--muted);min-height:18px}
.pbtn{display:flex;align-items:center;justify-content:center;gap:8px;height:50px;margin-top:18px;border-radius:12px;background:var(--brand-navy);color:#fff;font:800 15.5px/1 var(--font);text-decoration:none;transition:transform .2s,box-shadow .2s}
.pbtn svg{width:16px;height:16px}
.plan.top .pbtn{background:var(--brand-blue)}
.pbtn:hover{transform:translateY(-1px);box-shadow:0 12px 22px -10px rgba(1,119,252,.55)}
.feat{display:flex;align-items:center;gap:9px;margin-top:18px;padding:11px 12px;border-radius:11px;background:#F3F8FF;font:700 13.5px/1.3 var(--font);color:#0B4FB8}
.feat i{display:grid;place-items:center;flex:none;width:24px;height:24px;border-radius:7px;background:#fff;color:var(--brand-blue)}.feat i svg{width:13px;height:14px}
.inc{margin:18px 0 10px;font:800 12.5px/1 var(--font);letter-spacing:.06em;text-transform:uppercase;color:var(--brand-navy)}
.plan ul{margin:0;padding:0;list-style:none}
.plan li{display:flex;align-items:center;gap:10px;padding:7px 0;font:500 14.5px/1.35 var(--font);color:var(--brand-text,#3D4566)}
.plan li i{display:grid;place-items:center;flex:none;width:20px;height:20px;border-radius:50%;background:#E6F6EC;color:#16A34A}.plan li i svg{width:11px;height:11px}
.guar{display:flex;justify-content:center;flex-wrap:wrap;gap:10px 26px;margin-top:30px;font:600 14px/1 var(--font);color:var(--muted)}
.guar span{display:inline-flex;align-items:center;gap:7px}.guar svg{width:17px;height:17px;color:#16A34A}
.cmp-sec{padding:96px 0 40px}
.cmp-sec .head{text-align:center}
.cmp-sec h2{margin-top:14px}
.cmp{max-width:1120px;margin:34px auto 0;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1;overflow:hidden;text-align:left}
.cr{display:grid;grid-template-columns:1.5fr repeat(3,1fr);align-items:center;border-top:1px solid #EEF1F6}
.cr>span{padding:14px 18px;font:500 14.5px/1.35 var(--font);color:var(--brand-text,#3D4566)}
.cr>span:not(:first-child){text-align:center;font-weight:700;color:var(--brand-navy)}
.cr>span.top{background:#F7FAFF}
.cr.ch{position:sticky;top:64px;z-index:2;border-top:0;background:#fff;box-shadow:0 1px 0 #EEF1F6}
.cr.ch>span{padding:20px 14px}
.cr.ch b{display:block;font:800 17px/1 var(--font);color:var(--brand-navy)}
.cr.ch em{display:inline-block;margin-top:8px;font:900 24px/1 var(--font);font-style:normal;color:var(--brand-navy)}
.cr.ch small{font:600 12.5px/1 var(--font);color:var(--muted);margin-left:3px}
.cr.ch a{display:flex;align-items:center;justify-content:center;height:38px;margin-top:12px;border-radius:10px;background:var(--brand-navy);color:#fff;font:800 13px/1 var(--font);text-decoration:none}
.cr.ch span.top a{background:var(--brand-blue)}
.cg{padding:16px 18px 10px;border-top:1px solid #EEF1F6;background:#FAFBFD;font:800 12.5px/1 var(--font);letter-spacing:.06em;text-transform:uppercase;color:var(--brand-navy)}
.yes{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:#E6F6EC;color:#16A34A}.yes svg{width:13px;height:13px}
.no{color:#C3C9D6;font-weight:600}
.pr-faq{padding-top:40px}
/* Kontakt */
.kt-card{max-width:560px;margin:36px auto 0;padding:34px 34px 30px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 30px 60px -36px rgba(0,16,75,.4);text-align:center}
.kt-card .ki{display:grid;place-items:center;width:58px;height:58px;margin:0 auto;border-radius:16px;background:var(--brand-sky);color:var(--brand-blue)}.kt-card .ki svg{width:28px;height:28px}
.kt-card small{display:block;margin-top:16px;font:700 13px/1 var(--font);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.kt-card .mail{display:block;margin-top:10px;font:900 clamp(22px,3.4vw,30px)/1.15 var(--font);letter-spacing:-.01em;color:var(--brand-navy);text-decoration:none;word-break:break-all}
.kt-btns{display:flex;justify-content:center;flex-wrap:wrap;gap:10px;margin-top:24px}
.kt-btns button,.kt-btns a{display:inline-flex;align-items:center;gap:8px;height:48px;padding:0 20px;border-radius:12px;border:0;font:800 15px/1 var(--font);cursor:pointer;text-decoration:none}
.kt-btns svg{width:18px;height:18px}
.kt-btns .pri{background:var(--brand-blue);color:#fff}
.kt-btns .sec{background:#fff;color:var(--brand-navy);box-shadow:inset 0 0 0 1.5px #D9E0EC}
.kt-btns .pri.done{background:#16A34A}
.kt-topics{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;max-width:860px;margin:28px auto 0;text-align:left}
.kt-topics div{padding:18px;border-radius:16px;background:#fff;box-shadow:0 0 0 1px #E6E9F1}
.kt-topics i{display:grid;place-items:center;width:36px;height:36px;border-radius:11px;background:var(--brand-sky);color:var(--brand-blue)}.kt-topics i svg{width:18px;height:18px}
.kt-topics b{display:block;margin-top:12px;font:800 15.5px/1.2 var(--font);color:var(--brand-navy)}
.kt-topics p{margin:6px 0 0;font:500 13.5px/1.5 var(--font);color:var(--muted)}
.kt-self{margin-top:26px;font:500 15px/1.5 var(--font);color:var(--muted)}.kt-self a{font-weight:800;color:var(--brand-navy)}
@media(max-width:960px){.plans{grid-template-columns:1fr;max-width:480px;gap:30px}.cr{grid-template-columns:1.2fr repeat(3,1fr)}.cr>span{padding:12px 8px;font-size:13px}.cr.ch em{font-size:18px}.cr.ch a{font-size:11.5px;height:34px}}
@media(max-width:640px){.sub-hero{padding:48px 0 24px}.kt-topics{grid-template-columns:1fr}.cmp{margin-left:-6px;margin-right:-6px}.cr{grid-template-columns:1.1fr repeat(3,.9fr)}.cr.ch a{display:none}.cr.ch{top:56px}}
'''

PILL = lambda t: f'<span class="pill">{SP}{t}</span>'
TOGGLE_JS = '''<script>(function(){const sw=document.querySelector('.bill-sw');if(!sw)return;sw.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;sw.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('[data-m][data-y]').forEach(el=>{el.textContent=el.dataset[k]})})})();</script>'''

def page(title, main, extra_js=''):
    h = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', head)
    h = h.replace('</head>', f'<link rel="stylesheet" href="themes/dp-sub.css"><style>.pill svg{{width:15px;height:16px}}</style>\n</head>')
    return h + body_tag + '\n' + header + '\n<main>' + main + '</main>\n' + final + '\n' + footer + extra_js + scripts

# ---- Preise ----
faq_pr = faq_sec.replace('id="fl-fragen"', 'id="fl-fragen" data-pricing="1"')
faq_js = f'<script>typeof D !== "undefined" && (D.faq = {json.dumps(FAQ_PRICING, ensure_ascii=False)});</script>'
preise_main = f'''
<section class="sub-hero" id="preise"><div class="wrap">
{PILL('Preise')}
<h1>In 30 Tagen zufrieden – <span class="hl">oder Geld zurück.</span></h1>
<p class="lead">Überzeugt dich der Service in den ersten 30 Tagen nicht, kannst du eine volle Erstattung anfragen (siehe <a href="https://deinpush.de/terms-of-service">AGB</a>).</p>
<p class="fine">Followerzahlen und Interaktionen lassen sich nicht zusagen. Ergebnisse hängen von Inhalt, Nische und weiteren Faktoren ab. Pläne ab 1,60 € pro Tag. Jederzeit kündbar.</p>
<div class="bill-sw" role="tablist"><button type="button" class="on" data-k="m">Monatlich</button><button type="button" data-k="y">Jährlich<em>41 % sparen</em></button></div>
<div class="plans">{''.join(plan(p) for p in PLANS)}</div>
<div class="guar"><span>{SHIELD}30 Tage Geld-zurück</span><span>{SHIELD}Jederzeit kündbar</span><span>{SHIELD}Aktivierung innerhalb von 24 Stunden</span></div>
</div></section>
<section class="cmp-sec"><div class="wrap"><div class="head">{PILL('Vergleich')}<h2>Pläne <span class="hl">vergleichen</span></h2></div>{cmp_table()}</div></section>
{faq_pr}'''
# FAQ-Daten müssen vor landing.js gesetzt sein
pre_scripts = scripts.replace('<script src="shared/landing.js', faq_js + '<script src="shared/landing.js', 1)
html = page('Preise | DeinPush – Vorschau', preise_main)
html = html.replace(scripts, pre_scripts) + ''
html = html.replace('</body>', TOGGLE_JS + '</body>')
open(R + 'preise.html', 'w').write(html)

# ---- Kontakt ----
I_USER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="8" r="3.8"/><path d="M4.5 20c1.3-3.6 4.1-5.5 7.5-5.5s6.2 1.9 7.5 5.5"/></svg>'
I_BAG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 0 1 6 0"/></svg>'
I_COG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M12 3v2.5M12 18.5V21M3 12h2.5M18.5 12H21M5.6 5.6l1.8 1.8M16.6 16.6l1.8 1.8M5.6 18.4l1.8-1.8M16.6 7.4l1.8-1.8"/></svg>'
MAILADR = 'support@dein-push.de'
kontakt_main = f'''
<section class="sub-hero" id="kontakt"><div class="wrap">
{PILL('Kontakt')}
<h1>Wir sind <span class="hl">für dich da</span></h1>
<p class="lead">Fragen zu DeinPush, zu deiner Bestellung oder zur Einrichtung deines Kontos? Schreib unserem Team direkt – wir lesen jede Nachricht und antworten so schnell wie möglich.</p>
<div class="kt-card"><span class="ki">{MAIL}</span><small>Support-E-Mail</small><a class="mail" href="mailto:{MAILADR}">{MAILADR}</a>
<div class="kt-btns"><button type="button" class="pri" id="ktCopy">{COPY}<span>Adresse kopieren</span></button><a class="sec" href="mailto:{MAILADR}">{EXT}Im Mail-Programm öffnen</a></div></div>
<div class="kt-topics"><div><i>{I_BAG}</i><b>Deine Bestellung</b><p>Fragen zu Plan, Zahlung oder Rechnung.</p></div><div><i>{I_COG}</i><b>Einrichtung</b><p>Hilfe beim Verbinden deines Kontos.</p></div><div><i>{I_USER}</i><b>Dein Konto</b><p>Einstellungen, Kündigung und Daten.</p></div></div>
<p class="kt-self">Lieber selbst nachlesen? <a href="index.html#fl-fragen">Zu den häufigen Fragen</a></p>
</div></section>'''
COPY_JS = f'''<script>(function(){{const b=document.getElementById('ktCopy');if(!b)return;b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText('{MAILADR}')}}catch(e){{const t=document.createElement('textarea');t.value='{MAILADR}';document.body.appendChild(t);t.select();try{{document.execCommand('copy')}}catch(_){{}}t.remove()}}b.classList.add('done');b.querySelector('span').textContent='Kopiert';setTimeout(()=>{{b.classList.remove('done');b.querySelector('span').textContent='Adresse kopieren'}},1800)}})}})();</script>'''
html = page('Kontakt | DeinPush – Vorschau', kontakt_main).replace('</body>', COPY_JS + '</body>')
open(R + 'kontakt.html', 'w').write(html)
open(R + 'themes/dp-sub.css', 'w').write('/* Unterseiten Preise und Kontakt, erzeugt von tools/unterseiten.py */\n' + CSS)
print('ok preise.html kontakt.html')
