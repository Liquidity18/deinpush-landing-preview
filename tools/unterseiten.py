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
    h = re.sub(r'href="#(fl-[a-z]+)"', r'href="index.html#\1"', h)
    return h.replace('href="#top"', 'href="index.html"')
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
I_ROCKET = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9 8 12.5l4-6 4 6L20 9l-1.6 9H5.6z"/><path d="M5.5 21h13"/><path d="M19.5 3v3M18 4.5h3"/></svg>'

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
.sub-hero{position:relative;padding:72px 0 40px;text-align:center;background:#F9FAFB url(../hero-bg.webp) top center/max(1920px,100%) auto no-repeat}
.sub-hero .wrap{position:relative;z-index:1}
.sub-hero::after{content:"";position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(to bottom,rgba(249,250,251,0),#fff);pointer-events:none}.kt2{position:relative}.kt2>.wrap{position:relative;z-index:1}
.sub-hero h1{margin:18px auto 0;max-width:900px;font:900 clamp(34px,5vw,60px)/1.08 var(--font);letter-spacing:-.02em;color:var(--brand-navy)}
.sub-hero h1 .hl{color:var(--brand-blue)}
.sub-hero .lead{max-width:640px;margin:18px auto 0;font:500 17px/1.6 var(--font);color:var(--brand-text,#3D4566)}
.sub-hero h1 sup{font-size:.45em;vertical-align:top;position:relative;top:.3em;margin-left:2px}
.fnote{max-width:760px;margin:22px auto 0;padding-top:16px;border-top:1px solid rgba(0,5,61,.08);text-align:center;font:500 12.5px/1.6 var(--font);color:var(--muted)}.fnote sup{margin-right:3px}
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
.cmp-sec{padding:80px 0 80px;background:var(--sec-grad),#fff}
@media(max-width:640px){.cmp-sec{padding:48px 0 48px}}
.cmp-sec .head{text-align:center}
.cmp-sec h2{margin-top:14px}
.cmp{max-width:1260px;margin:34px auto 0;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1;overflow:hidden;text-align:left}
.cr{display:grid;grid-template-columns:1.5fr repeat(3,1fr);align-items:center;border-top:1px solid #EEF1F6}
.cr>span{padding:14px 18px;font:500 14.5px/1.35 var(--font);color:var(--brand-text,#3D4566)}
.cr>span:not(:first-child){text-align:center;font-weight:700;color:var(--brand-navy)}
.cr>span.top{background:#F7FAFF}
.cr.ch{border-top:0;background:#fff;box-shadow:0 1px 0 #EEF1F6}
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
/* Kontakt wie dein-push.de */
.kt2{padding:80px 0 80px;background:var(--sec-grad),#fff}
.kt2-hd{text-align:center}.kt2-hd h1{margin:0;font:900 clamp(36px,5vw,62px)/1.08 var(--font);letter-spacing:-.02em;color:var(--brand-navy)}.kt2 .hl{color:var(--brand-blue)}
.kt2-hd p{margin:18px auto 0;max-width:620px;font:500 16.5px/1.6 var(--font);color:#2E3769}
.kt2-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:24px;max-width:1260px;margin:48px auto 0}
.kc{display:flex;flex-direction:column;padding:12px;border-radius:24px;background:#fff;box-shadow:0 0 0 1px #E6E9F1}
.kc .kb{display:flex;flex:1;flex-direction:column;align-items:center;padding:22px 18px 16px;text-align:center}
.kc h2{margin:0;font:900 clamp(24px,2.3vw,32px)/1.15 var(--font);color:var(--brand-navy)}
.kc .kb>p:not(.hrs){flex:1;margin:12px 0 0;font:500 15.5px/1.6 var(--font);color:#3D4566}
.kbtn{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;max-width:300px;height:54px;margin-top:24px;border-radius:12px;background:var(--brand-blue);color:#fff;font:700 16px/1 var(--font);text-decoration:none}.kbtn svg{width:20px;height:20px}
.hrs{display:flex;align-items:center;gap:6px;margin:12px 0 0;font:600 13px/1 var(--font);color:var(--muted)}.hrs svg{width:14px;height:14px}
.ill{position:relative;height:160px;border-radius:16px;background:#E9F2FF;overflow:hidden}
.lm{display:grid;place-items:center;flex:none;width:28px;height:28px;border-radius:50%;background:var(--brand-blue);color:#fff}.lm svg{width:13px;height:14px}
.ill.ph .dev{position:absolute;left:50%;top:18px;width:min(58%,250px);height:170px;transform:translateX(-50%);padding:10px 14px;border-radius:26px;background:#fff;box-shadow:0 0 0 3px #D4E4FB}
.ill.ph .notch{display:block;width:44px;height:8px;margin:0 auto 12px;border-radius:9px;background:#E3ECF9}
.ill.ph .call{display:flex;align-items:center;gap:10px}.ill.ph .lm{width:36px;height:36px}.ill.ph .lm svg{width:16px;height:18px}
.ill.ph small{display:block;font:600 10px/1 var(--font);color:var(--muted)}.ill.ph b{display:block;margin-top:3px;font:800 14px/1 var(--font);color:var(--brand-navy)}
.ill.ph .keys{display:flex;justify-content:space-between;margin-top:18px}.ill.ph .keys span{display:flex;flex-direction:column;align-items:center;gap:4px;font:600 8.5px/1 var(--font);color:var(--muted)}.ill.ph .keys i{width:26px;height:26px;border-radius:50%;background:#EEF2F8}
.ill.ml .win{position:absolute;left:50%;width:min(calc(100% - 28px),420px);transform:translateX(-50%);top:14px;bottom:-10px;padding:12px 14px;border-radius:12px;background:#fff;box-shadow:0 0 0 1px #D9E5F7}
.ill.ml .wh{display:flex;justify-content:space-between;align-items:center;padding-bottom:10px;border-bottom:1px solid #EEF1F6}.ill.ml .wh b{font:800 12px/1 var(--font);color:var(--brand-navy)}.ill.ml .wh span{width:16px;height:16px;border-radius:5px;background:var(--brand-blue)}
.ill.ml .row{display:flex;align-items:center;gap:10px;margin-top:10px}.ill.ml small{width:62px;font:700 11.5px/1 var(--font);color:var(--brand-navy)}
.ill.ml em{flex:1;padding:7px 9px;border-radius:7px;box-shadow:0 0 0 1px #E3E8F1;font:600 11px/1 var(--font);font-style:normal;color:var(--brand-navy)}
.ill.ml em.ln{height:24px;background:linear-gradient(#E7ECF4,#E7ECF4) 9px 50%/60% 6px no-repeat}.ill.ml em.b{background:linear-gradient(var(--brand-blue),var(--brand-blue)) 9px 9px/40% 5px no-repeat,linear-gradient(#E7ECF4,#E7ECF4) 9px 18px/70% 5px no-repeat}
.ill.ch{display:flex;flex-direction:column;justify-content:center;gap:9px;padding:14px 16px}
.ill.ch .m{display:flex;align-items:center;gap:8px}.ill.ch .m.r{justify-content:flex-end}
.ill.ch .m>span:not(.lm){padding:8px 12px;border-radius:10px;background:#fff;box-shadow:0 1px 2px rgba(0,16,75,.08);font:600 12.5px/1.2 var(--font);color:var(--brand-navy)}
.ill.ch .m.r>span{background:var(--brand-blue);color:#fff}
.kt2-row{display:grid;grid-template-columns:1.15fr 1fr;gap:24px;max-width:1260px;margin:48px auto 0;align-items:start}
.kc.one .kb>p:not(.hrs){flex:none}.kc.one .kbtn+.hrs+.kbtn{margin-top:18px}.kc.one .kb{padding-bottom:22px}
.kt2-info,.kt2-form{padding:34px 38px;border-radius:24px;background:#fff;box-shadow:0 0 0 1px #E6E9F1}
.kt2-info{text-align:center}
.kt2-info h2,.kt2-form h2{margin:0;font:900 clamp(24px,2.4vw,32px)/1.2 var(--font);color:var(--brand-navy)}
.kt2-info>p{margin:14px 0 0;font:500 15.5px/1.6 var(--font);color:#3D4566}
.faqb{display:flex;align-items:center;justify-content:center;gap:8px;height:52px;margin-top:22px;border-radius:12px;background:var(--brand-blue);color:#fff;font:700 16px/1 var(--font);text-decoration:none}.faqb svg{width:18px;height:18px}
.kt2-info ul{margin:24px 0 0;padding:0;list-style:none;text-align:left}.kt2-info li{display:flex;justify-content:space-between;gap:12px;padding:14px 0;border-top:1px solid #EEF1F6;font:500 14.5px/1.4 var(--font);color:#3D4566}.kt2-info li b{color:var(--brand-navy)}
.kt2-form{text-align:center}
.kt2-form .tg{display:inline-block;margin-bottom:14px;padding:6px 10px;border-radius:7px;background:var(--brand-sky);color:var(--brand-blue);font:800 13px/1 var(--font)}
.kt2-form .s{margin:12px 0 0;font:500 15.5px/1.6 var(--font);color:#3D4566}
.kt2-form form{display:grid;gap:18px;margin-top:26px;text-align:left}
.kt2-form .two{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.kt2-form label{display:block;font:700 15px/1 var(--font);color:var(--brand-navy)}
.kt2-form input:not([type=checkbox]),.kt2-form textarea{display:block;width:100%;box-sizing:border-box;margin-top:10px;padding:14px 16px;border-radius:10px;border:1px solid #D9E0EC;background:#fff;font:500 15px/1.4 var(--font);color:var(--brand-navy);outline:none}
.kt2-form textarea{min-height:150px;resize:vertical}
.kt2-form input:focus,.kt2-form textarea:focus{border-color:var(--brand-blue);box-shadow:0 0 0 4px rgba(1,119,252,.12)}
.kt2-form.tried :invalid,.kt2-form form.tried :invalid{border-color:#E5484D}
.kt2-form .cb{display:flex;gap:10px;font:500 13.5px/1.5 var(--font);color:#3D4566}.kt2-form .cb input{flex:none;width:17px;height:17px;margin:2px 0 0;accent-color:var(--brand-blue)}.kt2-form .cb a{color:var(--brand-navy);font-weight:700}
.kt2-form button{display:flex;align-items:center;justify-content:center;gap:8px;height:54px;border:0;border-radius:12px;background:var(--brand-blue);color:#fff;font:700 16.5px/1 var(--font);cursor:pointer}.kt2-form button svg{width:18px;height:18px}
.kt2-form .err{margin:0;font:600 13.5px/1.4 var(--font);color:#C2272D}
.kv-row{display:flex;align-items:center;gap:14px;margin-top:12px;padding:16px 18px;border-radius:16px;background:#fff;box-shadow:0 0 0 1px #E6E9F1;text-decoration:none;text-align:left;transition:box-shadow .15s}
.kv-row:hover{box-shadow:0 0 0 2px var(--brand-blue)}
.kv-row>i{display:grid;place-items:center;flex:none;width:48px;height:48px;border-radius:14px;background:var(--brand-blue);color:#fff}.kv-row>i svg{width:22px;height:22px}.kv-row.ph>i svg{width:26px;height:26px}
.kv-row>span{flex:1;min-width:0}.kv-row small{display:block;font:700 12px/1 var(--font);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.kv-row b{display:block;margin-top:6px;font:800 19px/1.2 var(--font);color:var(--brand-navy);white-space:nowrap;overflow-wrap:normal}
.kv-row em{display:flex;align-items:center;gap:5px;margin-top:6px;font:600 12.5px/1 var(--font);font-style:normal;color:var(--muted)}.kv-row em svg{width:13px;height:13px}
.kv-row .ch{flex:none;width:18px;height:18px;color:var(--brand-blue)}
.kc.kv6 .kb{align-items:stretch;text-align:center;padding:30px 30px 28px}.kc.kv6 .tg{align-self:center;padding:6px 10px;border-radius:7px;background:var(--brand-sky);color:var(--brand-blue);font:800 13px/1 var(--font)}.kc.kv6 h2{margin-top:14px}.kc.kv6 .kb>p{flex:none;margin-bottom:10px}
@media(max-width:960px){.kt2-grid,.kt2-row{grid-template-columns:1fr}.kt2-grid{max-width:520px}}
@media(max-width:560px){.kc.kv6 .kb{padding:24px 14px 20px}.kv-row{padding:14px 12px;gap:12px}.kv-row>i{width:42px;height:42px}.kv-row b{font-size:17px}.kv-row em{font-size:12px}.kt2{padding:52px 0 48px}.kt2-form .two{grid-template-columns:1fr}.kt2-info,.kt2-form{padding:26px 20px}}
@media(max-width:960px){.plans{grid-template-columns:1fr;max-width:480px;gap:30px}.cr{grid-template-columns:1.2fr repeat(3,1fr)}.cr>span{padding:12px 8px;font-size:13px}.cr.ch em{font-size:18px}.cr.ch a{font-size:11.5px;height:34px}}
@media(max-width:640px){.sub-hero{padding:48px 0 24px}.kt-topics{grid-template-columns:1fr}.cmp{margin-left:-6px;margin-right:-6px}.cr{grid-template-columns:1.1fr repeat(3,.9fr)}.cr.ch a{display:none}}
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
<h1>In 30 Tagen zufrieden –<br><span class="hl">oder Geld zurück.<sup>*</sup></span></h1>
<p class="lead">Überzeugt dich der Service in den ersten 30 Tagen nicht, kannst du eine volle Erstattung anfragen (siehe <a href="agb.html">AGB</a>).</p>
<div class="bill-sw" role="tablist"><button type="button" class="on" data-k="m">Monatlich</button><button type="button" data-k="y">Jährlich<em>41 % sparen</em></button></div>
<div class="plans">{''.join(plan(p) for p in PLANS)}</div>
<div class="guar"><span>{SHIELD}30 Tage Geld-zurück</span><span>{SHIELD}Jederzeit kündbar</span><span>{SHIELD}Aktivierung innerhalb von 24 Stunden</span></div>
<p class="fnote"><sup>*</sup>Followerzahlen und Interaktionen lassen sich nicht zusagen. Ergebnisse hängen von Inhalt, Nische und weiteren Faktoren ab. Pläne ab 1,60 € pro Tag. Jederzeit kündbar.</p>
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
PHONE = ('0441 / 21218585', '+4944121218585')
I_PHONE = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
I_MAILF = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 6.5A2.5 2.5 0 0 1 5.5 4h13A2.5 2.5 0 0 1 21 6.5v.3l-9 5.6-9-5.6z"/><path d="M3 9.1V17.5A2.5 2.5 0 0 0 5.5 20h13a2.5 2.5 0 0 0 2.5-2.5V9.1l-8.5 5.3a1 1 0 0 1-1 0z"/></svg>'
I_CHATF = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><circle cx="8" cy="11" r="1.4" fill="#fff"/><circle cx="12" cy="11" r="1.4" fill="#fff"/><circle cx="16" cy="11" r="1.4" fill="#fff"/></svg>'
I_SENDA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>'
LOGO_M = '<span class="lm">' + SP + '</span>'
ILL_PHONE = f'''<div class="ill ph" aria-hidden="true"><div class="dev"><i class="notch"></i><div class="call">{LOGO_M}<div><small>00:08</small><b>DeinPush</b></div></div>
<div class="keys"><span><i></i>Stumm</span><span><i></i>Ziffernblock</span><span><i></i>Lautsprecher</span></div></div></div>'''
ILL_MAIL = f'''<div class="ill ml" aria-hidden="true"><div class="win"><div class="wh"><b>E-Mail schreiben</b><span></span></div>
<div class="row"><small>An:</small><em>{MAILADR}</em></div><div class="row"><small>Betreff:</small><em class="ln"></em></div><div class="row"><small>Nachricht:</small><em class="ln b"></em></div></div></div>'''
ILL_CHAT = f'''<div class="ill ch" aria-hidden="true"><div class="m l">{LOGO_M}<span>Wie können wir helfen?</span></div><div class="m r"><span>Frage zu meinem Plan.</span></div><div class="m l">{LOGO_M}<span>Ich helfe gerne!</span></div></div>'''
I_CHEV = '<svg class="ch" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m9.5 6 6 6-6 6"/></svg>'
def krow(ic, small, big, href, hrs, cls=''):
    return f'<a class="kv-row {cls}" href="{href}"><i>{ic}</i><span><small>{small}</small><b>{big}</b><em>{I_CLOCK}{hrs}</em></span>{I_CHEV}</a>'
def kcard(ill, t, d, href, ic, lab, hours, cls=''):
    return f'''<article class="kc {cls}">{ill}<div class="kb"><h2>{t}</h2><p>{d}</p><a class="kbtn" href="{href}">{ic}<span>{lab}</span></a><p class="hrs">{I_CLOCK}{hours}</p></div></article>'''
kontakt_main = f'''
<section class="kt2" id="kontakt"><div class="wrap">
<div class="kt2-hd"><h1><span class="hl">Kontaktiere</span> uns!</h1><p>Du hast Fragen zu DeinPush oder Probleme mit deinem Konto?<br>Unser Team steht dir gerne zur Verfügung.</p></div>
<div class="kt2-row">
<article class="kt2-form"><span class="tg">Support</span><h2>Wir freuen uns auf deine Nachricht</h2><p class="s">Unser Support-Team steht dir gerne zur Verfügung. Kontaktiere uns gerne über das Formular.</p>
<form id="ktForm" novalidate><div class="two"><label>Dein Name *<input name="name" required placeholder="Max Mustermann" autocomplete="name"></label><label>Bestell-ID<input name="order" placeholder="#123456"></label></div>
<label>Deine E-Mail-Adresse *<input name="email" type="email" required placeholder="max@mustermann.de" autocomplete="email"></label>
<label>Deine Nachricht *<textarea name="msg" required></textarea></label>
<label class="cb"><input type="checkbox" name="ok" required><span>Ja, ich habe die Hinweise zum <a href="datenschutz.html">Datenschutz</a> zur Kenntnis genommen und bin damit einverstanden, dass meine Angaben zur Kontaktaufnahme verarbeitet werden.</span></label>
<button type="submit">Nachricht senden {I_SENDA}</button><p class="err" hidden>Bitte fülle alle Pflichtfelder aus und bestätige den Datenschutz-Hinweis.</p></form></article>
<article class="kc one kv6"><div class="kb"><span class="tg">Direkt erreichen</span><h2>Ruf an oder schreib uns</h2><p>Unser Team ist persönlich für dich da und kümmert sich zeitnah um dein Anliegen.</p>
{krow(I_PHONE, 'Telefon', PHONE[0], 'tel:'+PHONE[1], 'Mo.–Fr.: 9:00 – 18:00 Uhr', 'ph')}{krow(I_MAILF, 'E-Mail', MAILADR, 'mailto:'+MAILADR, 'Täglich: 9:00 – 23:00 Uhr')}</div></article>
</div></div></section>'''
FORM_JS = '''<script>(function(){const f=document.getElementById('ktForm');if(!f)return;f.addEventListener('submit',e=>{e.preventDefault();const er=f.querySelector('.err');if(!f.checkValidity()){er.hidden=false;f.classList.add('tried');return}er.hidden=true;const d=Object.fromEntries(new FormData(f));const sub='Kontaktanfrage'+(d.order?' · Bestellung '+d.order:'');const body='Name: '+d.name+'\\nE-Mail: '+d.email+(d.order?'\\nBestell-ID: '+d.order:'')+'\\n\\n'+d.msg;location.href='mailto:support@dein-push.de?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body)})})();</script>'''
html = page('Kontakt | DeinPush – Vorschau', kontakt_main).replace('</body>', FORM_JS + '</body>')
open(R + 'kontakt.html', 'w').write(html)
open(R + 'themes/dp-sub.css', 'w').write('/* Unterseiten Preise und Kontakt, erzeugt von tools/unterseiten.py */\n' + CSS)
print('ok preise.html kontakt.html')
