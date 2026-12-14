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
CSS6='''.fr3{position:absolute;left:24px;top:6px;width:352px;padding:6px 8px 8px;border-radius:22px;background:#fff;box-shadow:0 0 0 1px #E3E8F1,0 24px 44px -30px rgba(0,16,75,.45)}
.tb3{display:grid;grid-template-columns:60px 1fr 60px;align-items:center;height:30px;padding:0 6px}.dts{display:flex;gap:5px}.dts i{width:7px;height:7px;border-radius:50%;background:#DCE1EA}.url3{justify-self:center;display:inline-flex;align-items:center;gap:5px;padding:6px 12px;border-radius:8px;background:#F1F3F7;font:600 9.5px/1 var(--font);color:#14182A}.url3 svg{width:9px;color:#18A957}.rt{justify-self:end;color:#9AA3B5}.rt svg{width:11px;display:block}
.in3{display:grid;place-items:center;padding:14px 0;margin-top:4px;border-radius:14px;background:#E6F0FE}
.md3{display:flex;flex-direction:column;align-items:stretch;width:236px;padding:16px 16px 14px;border-radius:16px;background:#fff;box-shadow:0 1px 2px rgba(0,16,75,.06),0 18px 32px -20px rgba(0,16,75,.3)}.md3 .lg{height:22px;align-self:center}.sb3{margin-top:8px;text-align:center;font:500 10.5px/1.2 var(--font);color:#7B849A}.sb3:empty{display:none}.bs3{display:flex;flex-direction:column;gap:8px;margin-top:14px}.bs3 .b2{height:36px;font-size:11px;border-radius:10px}
.nt3{display:flex;align-items:center;justify-content:center;gap:4px;margin-top:10px;font:500 9.5px/1 var(--font);color:#18A957}.nt3 svg{width:9px}.nt3.np3{text-transform:none;letter-spacing:0;font-size:9.5px;align-self:center;padding:6px 10px;border-radius:99px;background:#E8F7EE}
.or3{margin:-2px 0;display:flex;align-items:center;gap:8px;font:500 9px/1 var(--font);color:#9AA3B5}.or3::before,.or3::after{content:"";flex:1;height:1px;background:#EEF1F6}
.fr3:has(.np3) .in3,.fr3:has(.or3) .in3{padding:8px 0}.fr3:has(.np3) .md3,.fr3:has(.or3) .md3{padding-top:12px;padding-bottom:12px}.fr3:has(.np3) .sb3,.fr3:has(.or3) .sb3{margin-top:6px}.fr3:has(.np3) .bs3,.fr3:has(.or3) .bs3{margin-top:10px}.wd{width:256px}.wd .bs3 .b2{border-radius:99px}.air{padding:18px 18px 16px}.air .bs3{margin-top:16px;gap:10px}.air .lg{height:25px}'''
body='<section class="vx"><div class="wrap"><div class="lab"><b>Karte 3 · Sichere Anbindung</b> · 3X.2.5 mit sauberen Abständen</div><div class="g6">'+''.join(f'<article class="cd6"><div class="art6"><div class="stg"><div class="s0">{h}</div></div></div><span class="wl2">3X.2.5.{k+1} · {t}</span></article>' for k,(t,h) in enumerate(V))+'</div></div></section>'
html=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – 3X.2.5 verbessert</title>
<link rel="stylesheet" href="shared/base.css?v=x3"><link rel="stylesheet" href="themes/deinpush.css?v=x3"><link rel="stylesheet" href="shared/variants.css?v=x3"><style>{CSS}{LAYS}.art6 .stg>div.s0{{position:relative;width:400px;height:280px;margin-top:0}}{CSSL}{CSS5}{CSS6}</style></head><body>
<div class="vhead"><h1>3X.2.5 · Nur Domain, grünes Schloss · verbessert</h1><p>Sechs Varianten. 3X.2.5.1 ist schon auf der Seite.</p></div>{body}<div style="height:60px"></div>{FIT}</body></html>'''
open(R+'darum-3x25.html','w').write(html);print('ok')
