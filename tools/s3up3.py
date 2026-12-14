src=open('/home/claude/gen/s3up2.py').read()
exec(src.split('\nV=[')[0])
CSS2_=src.split("CSS2='''")[1].split("'''")[0]
LAY_=src.split("LAY='''")[1].split("'''")[0]
CAL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4"/></svg>'
def ring(pct,lbl,size=46):
    d=round(94.2*pct/100,1)
    return f'<span class="rg14" style="width:{size}px;height:{size}px"><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15" fill="none" stroke="#EEF1F6" stroke-width="3.5"/><circle cx="18" cy="18" r="15" fill="none" stroke="#0176FB" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="{d} 95" transform="rotate(-90 18 18)"/></svg><b>{lbl}</b></span>'
def head(t,s,pct,lbl):return f'<div class="ph14">{ring(pct,lbl)}<span><b>{t}</b><small>{s}</small></span></div>'
def mrow(th,name,meta,state,pls=('instagram',)):
    st={'ok':f'<span class="s14 ok">{CK}</span>','run':f'<span class="s14 run">{SP}</span>','wait':'<span class="s14 w"></span>'}[state]
    return f'<div class="r14">{img(th,"t14")}<div><b>{name}</b><small>{"".join(pl(p,"pi13") for p in pls)}<em>{meta}</em></small></div>{st}</div>'
CHS=lambda items:'<div class="chs13">'+''.join(f'<span class="{c}">{ {"d":OK,"a":SP,"w":"<i class=em13></i>"}[c]} {t}</span>' for t,c in items)+'</div>'
def prev(big=False):
    ims=["mia","anna","lena","sophie","luca"]
    return f'<div class="pv14{" bg" if big else ""}">'+''.join(img(p,"") for p in ims)+'</div>'
def sched(t='Mi, 12:30'):return f'<div class="bts"><span>Bearbeiten</span><span class="p">{CAL} Einplanen · {t}</span></div>'
V=[
('3.V3+ · Ring mit Prozent, Vorschaubilder, Status rechts',
 f'<div class="pn14">{head("KI erstellt 3 Beiträge","noch etwa 1 Min.",66,"66 %")}{mrow("anna","Reel · Morgenroutine","Fertig","ok",("instagram","tiktok"))}{mrow("mia","Diashow · Café-Test","Bilder 3 von 5","run")}{mrow("luca","Story · Fragerunde","Wartet","wait")}</div>'),
('3.V3+ · Ring + aktive Zeile aufgeklappt mit Schritten',
 f'<div class="pn14">{head("KI erstellt 3 Beiträge","noch etwa 1 Min.",50,"2/3")}{mrow("anna","Reel · Morgenroutine","Fertig","ok",("instagram","tiktok"))}<div class="ex14">{mrow("mia","Diashow · Café-Test","läuft","run")}{CHS([("Text","d"),("Bilder","a"),("Musik","w")])}</div>{mrow("luca","Story · Fragerunde","Wartet","wait")}</div>'),
('3.V3+ · Kompakt: großer Ring + drei Kacheln',
 f'<div class="pn14 cm">{head("Diese Woche","3 Beiträge in Arbeit",66,"2/3")}<div class="tl14">'+''.join(f'<div class="{c}">{img(p,"")}<i>{i}</i></div>' for p,c,i in [("anna","ok",CK),("mia","run",SP),("luca","w","")])+'</div></div>'),
('3.V6+ · Schritte als Liste mit Haken',
 f'<div class="pn14">{mrow("anna","Reel · Morgenroutine","KI arbeitet · 60 %","run",("instagram","tiktok"))}<i class="pb13"><u style="width:60%"></u></i><ul class="sl14">'+''.join(f'<li class="{c}">{ {"d":OK,"a":SP,"w":"<i class=em13></i>"}[c]}<b>{t}</b><em>{e}</em></li>' for t,c,e in [("Hook geschrieben","d","„Kennst du das?“"),("Untertitel","d","Deutsch"),("Schnitt","a","läuft"),("Musik","w","")])+'</ul></div>'),
('3.V6+ · Video-Vorschau links, Chips rechts',
 f'<div class="pn14 sd">{img("anna","vd14")}<div><b class="nm14">Reel · Morgenroutine</b><small class="mt14">{pl("instagram","pi13")}{pl("tiktok","pi13")} 0:24 · KI arbeitet</small>{CHS([("Text","d"),("Untertitel","d"),("Schnitt","a"),("Musik","w")])}<i class="pb13"><u style="width:60%"></u></i></div></div>'),
('3.V5+ · Fertig: großes Titelbild, Caption, Plattformen',
 f'<div class="pn14">{mrow("mia","KI-Diashow · Café-Test","5 Bilder · Musik","ok")}{prev(True)}<p class="cp14">„3 Cafés, die du diese Woche testen musst ☕️“</p>{sched()}</div>'),
('3.V5+ · Fertig + alle Schritte erledigt',
 f'<div class="pn14">{mrow("mia","KI-Diashow · Café-Test","Bereit","ok",("instagram","tiktok"))}{CHS([("Text","d"),("Bilder","d"),("Musik","d"),("Caption","d")])}{prev()}{sched()}</div>'),
('Ablauf: in Arbeit → fertig (V6 oben, V5 unten)',
 f'<div class="stk14"><div class="pn14 sm">{mrow("anna","Reel · Morgenroutine","Schnitt läuft","run",("instagram","tiktok"))}{CHS([("Text","d"),("Schnitt","a"),("Musik","w")])}</div><div class="pn14 sm">{mrow("mia","Diashow · Café-Test","Fertig","ok")}{prev()}{sched("Mi, 12:30")}</div></div>'),
]
CSS3='''.pn14{width:340px;padding:14px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 18px 36px -24px rgba(0,16,75,.45)}.ph14{display:flex;align-items:center;gap:12px;padding:2px 2px 10px;border-bottom:1px solid #EEF1F6;margin-bottom:4px}.rg14{position:relative;flex:none}.rg14 svg{width:100%;height:100%}.rg14 b{position:absolute;inset:0;display:grid;place-items:center;font:700 10.5px/1 var(--font);color:#14182A}.ph14>span:last-child b{display:block;font:700 13.5px/1.2 var(--font);color:#14182A}.ph14 small{display:block;margin-top:3px;font:500 10.5px/1 var(--font);color:#7B849A}
.r14{display:flex;align-items:center;gap:10px;padding:8px 2px}.r14+.r14{border-top:1px solid #F1F3F8}.t14{flex:none;width:34px;height:40px;border-radius:8px;object-fit:cover}.r14>div{flex:1;min-width:0}.r14 b{display:block;font:600 12px/1.2 var(--font);color:#14182A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.r14 small{display:flex;align-items:center;gap:4px;margin-top:4px}.r14 em{margin-left:3px;font:500 10px/1 var(--font);font-style:normal;color:#7B849A}
.s14{flex:none;display:grid;place-items:center;width:22px;height:22px;border-radius:50%}.s14.ok{background:#0176FB;color:#fff}.s14.ok svg{width:11px}.s14.run{background:#EAF2FE}.s14.w{border:1.5px dashed #C9D2E4}
.ex14{margin:2px -6px;padding:2px 6px 10px;border-radius:12px;background:#F5F9FF;box-shadow:inset 0 0 0 1px #DCE9FB}.ex14 .r14{border:0}.ex14 .chs13{margin:2px 0 0 44px}.ex14 .chs13 .d{background:#fff}
.cm .tl14{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}.tl14>div{position:relative;aspect-ratio:4/5;border-radius:10px;overflow:hidden}.tl14 img{width:100%;height:100%;object-fit:cover}.tl14 .w img{filter:grayscale(.6) opacity(.55)}.tl14 i{position:absolute;right:6px;top:6px;display:grid;place-items:center;width:20px;height:20px;border-radius:50%;background:#fff;color:#0176FB;box-shadow:0 2px 6px rgba(0,16,75,.2)}.tl14 .ok i{background:#0176FB;color:#fff}.tl14 i svg{width:10px}.tl14 .w i{background:rgba(255,255,255,.85);border:1.5px dashed #C9D2E4;box-shadow:none}
.sl14{list-style:none;margin:10px 0 0;padding:0}.sl14 li{display:flex;align-items:center;gap:8px;padding:6px 2px;font:500 11px/1 var(--font);color:#14182A}.sl14 li b{font-weight:600}.sl14 li em{margin-left:auto;font-style:normal;color:#7B849A;font-size:10px}.sl14 li.w{color:#8A93A6}.sl14 li.w b{color:#8A93A6}.sl14 li.a em{color:#0176FB}.pn14>.pb13{margin:2px 2px 0}
.sd{display:flex;gap:12px;align-items:stretch}.vd14{flex:none;width:86px;height:118px;border-radius:12px;object-fit:cover}.sd>div{flex:1;min-width:0;display:flex;flex-direction:column}.nm14{font:700 12.5px/1.2 var(--font);color:#14182A}.mt14{display:flex;align-items:center;gap:4px;margin-top:5px;font:500 10px/1 var(--font);color:#7B849A}.sd .chs13{margin:10px 0 auto}.sd .pb13{margin-top:10px}
.pv14{display:flex;gap:5px;margin:6px 0 0}.pv14 img{flex:1;min-width:0;height:58px;border-radius:8px;object-fit:cover}.pv14.bg{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:48px 48px;gap:5px}.pv14.bg img{height:100%;width:100%}.tl14 .run i .sp13{width:10px;height:10px}.tl14 .run i{background:#fff}.pv14.bg img:first-child{grid-row:span 2}
.cp14{margin:10px 2px 0;font:500 11px/1.4 var(--font);color:#4A5268}.pn14 .bts{margin-top:12px}.pn14 .chs13{margin:4px 0 0}
.stk14{display:flex;flex-direction:column;gap:10px}.pn14.sm{padding:10px 12px}.pn14.sm .pv14 img{height:44px}.pn14.sm .bts{margin-top:8px}.pn14.sm .bts span{padding:8px}'''
body='<section class="vx"><div class="wrap"><div class="lab"><b>Schritt 03</b> · 3.V3, 3.V5 und 3.V6 verbessert (Rahmen 5:4)</div><div class="g2s">'+''.join(f'<div><div class="sq"><div class="art7"><div class="stg">{h}</div></div></div><span class="wl2">3.W{k+1} · {t}</span></div>' for k,(t,h) in enumerate(V))+'</div></div></section>'
FIT='<script>const fit=()=>document.querySelectorAll(".stg").forEach(e=>{const p=e.parentElement;const s=Math.min(p.clientWidth/e.offsetWidth,(p.clientHeight-24)/e.offsetHeight,1.25);e.style.transform="translate(-50%,-50%) scale("+s+")"});addEventListener("load",fit);addEventListener("resize",fit);</script>'
html=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – Schritt 3 · Varianten W</title>
<link rel="stylesheet" href="shared/base.css?v=u5"><link rel="stylesheet" href="themes/deinpush.css?v=u5"><link rel="stylesheet" href="shared/variants.css?v=u5"><style>{CSS}{CSS2_}{CSS3}{LAY_}</style></head><body>
<div class="vhead"><h1>Schritt 3 · Ring, Arbeitsschritte, Fertig-Vorschau · verbessert</h1><p>Acht Varianten aus 3.V3, 3.V5 und 3.V6. Bitte 3.W1–3.W8 wählen.</p></div>{body}<div style="height:60px"></div>{FIT}</body></html>'''
open(R+'schritt3-upload-3.html','w').write(html);print('ok')
