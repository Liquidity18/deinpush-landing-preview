SRC2=open('/home/claude/gen/login2.py').read()
exec(SRC2.split('\nV=[')[0])
CSS5=SRC2.split("CSS5='''")[1].split("'''")[0]
FIT=[l for l in SRC2.split('\n') if l.startswith("FIT='")][0][5:-1]
RL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M20 12a8 8 0 1 1-2.3-5.6M20 4v5h-5"/></svg>'
def fr(inner,cls='',right=''):
    return f'<div class="fr3 {cls}"><div class="tb3"><span class="dts"><i></i><i></i><i></i></span><span class="url3">{LOCK}<b>dein-push.de</b></span><span class="rt">{right}</span></div><div class="in3">{inner}</div></div>'
def md3(cls='',mid='',note='nt',sub='Mit deinem Konto verbinden'):
    n={'nt':f'<small class="nt3">{LOCK} Anmeldung direkt bei der Plattform</small>','pill':f'<small class="nt3 np3">{LOCK} Anmeldung direkt bei der Plattform</small>','':''}[note]
    return f'<div class="md3 {cls}">{LOGO}<small class="sb3">{sub}</small><div class="bs3">{IGB()}{mid}{TTB()}</div>{n}</div>'
OR='<span class="or3">oder</span>'
V=[
('Saubere Abstände (8er-Raster)',fr(md3())),
('Hinweis als grüne Pille',fr(md3(note='pill'))),
('Mit „oder“ zwischen den Knöpfen',fr(md3(mid=OR))),
('Breiteres Fenster, runde Knöpfe',fr(md3('wd'))),
('Adressleiste mit Neu-laden-Symbol',fr(md3(),right=RL)),
('Ohne Untertitel, mehr Luft',fr(md3('air',sub=''))),
]
CSS6='''.fr3{position:absolute;left:22px;top:10px;width:356px;height:260px;padding:0 6px 6px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px rgba(16,40,90,.09),0 1px 2px rgba(16,40,90,.05),0 22px 40px -26px rgba(16,40,90,.40)}
.tb3{display:grid;grid-template-columns:56px 1fr 56px;align-items:center;height:30px;padding:0 8px}.dts{display:flex;gap:5px}.dts i{width:7px;height:7px;border-radius:50%;background:#E2E6EE}
.url3{justify-self:center;display:inline-flex;align-items:center;gap:4px;height:20px;padding:0 10px 0 8px;border-radius:6px;background:#F2F4F8;font:600 9px/1 var(--font);letter-spacing:.01em;color:#2A3246}.url3 svg{width:8px;height:8px;color:#16A34A;stroke-width:2.6}.rt{justify-self:end;color:#A3ABBC}.rt svg{width:10px;display:block;stroke-width:2.2}
.in3{display:grid;place-items:center;height:224px;border-radius:13px;background:linear-gradient(180deg,#EDF3FE,#E3EDFD);box-shadow:inset 0 0 0 1px rgba(1,118,251,.06)}
.md3{display:flex;flex-direction:column;align-items:stretch;width:240px;padding:17px 16px 14px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px rgba(16,40,90,.07),0 1px 2px rgba(16,40,90,.05),0 14px 28px -16px rgba(16,40,90,.30)}
.md3 .lg{height:21px;align-self:center}.sb3{margin-top:7px;text-align:center;font:500 10.5px/1.3 var(--font);color:#737D92}.sb3:empty{display:none}
.bs3{display:flex;flex-direction:column;gap:7px;margin-top:14px}
.bs3 .b2{position:relative;height:36px;gap:7px;border-radius:10px;font:600 11px/1 var(--font);letter-spacing:-.005em}.bs3 .b2 .i{width:13px;height:13px}
.bs3 .igg{background:linear-gradient(95deg,#F9A33B 0%,#F2485F 36%,#D4358D 66%,#8A42E2 100%);box-shadow:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -1px 0 rgba(0,0,0,.06)}
.bs3 .ttb{background:#0F1115;box-shadow:inset 0 1px 0 rgba(255,255,255,.10)}.bs3 .ttb .i{width:12px;height:12px}
.nt3{display:flex;align-items:center;justify-content:center;gap:4px;margin-top:11px;font:500 9.5px/1 var(--font);color:#15944A}.nt3 svg{width:9px;height:9px;stroke-width:2.6}
.nt3.np3{align-self:center;height:20px;padding:0 9px;border-radius:99px;background:#E9F7EF;margin-top:10px;text-transform:none;letter-spacing:0;font-size:9.5px}
.or3{display:flex;align-items:center;gap:8px;margin:-1px 0;font:500 8px/1 var(--font);color:#A3ABBC}.or3::before,.or3::after{content:"";flex:1;height:1px;background:#EDF0F5}
.fr3:has(.or3) .md3,.fr3:has(.np3) .md3{padding-top:14px;padding-bottom:12px}.fr3:has(.or3) .bs3,.fr3:has(.np3) .bs3{margin-top:12px}
.wd{width:256px}.wd .bs3 .b2{border-radius:99px}
.air{width:248px;padding:20px 18px 16px}.air .lg{height:24px}.air .bs3{margin-top:17px;gap:8px}.air .bs3 .b2{height:38px}'''
body='<section class="vx"><div class="wrap"><div class="lab"><b>Karte 3 · Sichere Anbindung</b> · 3X.2.5 mit sauberen Abständen</div><div class="g6">'+''.join(f'<article class="cd6"><div class="art6"><div class="stg"><div class="s0">{h}</div></div></div><span class="wl2">3X.2.5.{k+1} · {t}</span></article>' for k,(t,h) in enumerate(V))+'</div></div></section>'
html=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – 3X.2.5 verbessert</title>
<link rel="stylesheet" href="shared/base.css?v=x3"><link rel="stylesheet" href="themes/deinpush.css?v=x3"><link rel="stylesheet" href="shared/variants.css?v=x3"><style>{CSS}{LAYS}.art6 .stg>div.s0{{position:relative;width:400px;height:280px;margin-top:0}}{CSSL}{CSS5}{CSS6}</style></head><body>
<div class="vhead"><h1>3X.2.5 · Nur Domain, grünes Schloss · verbessert</h1><p>Sechs Varianten. 3X.2.5.1 ist schon auf der Seite.</p></div>{body}<div style="height:60px"></div>{FIT}</body></html>'''
open(R+'darum-3x25.html','w').write(html);print('ok')
