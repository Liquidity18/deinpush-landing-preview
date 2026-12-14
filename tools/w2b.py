SRCW=open('/home/claude/gen/w2.py').read()
exec(SRCW.split('\nV=[')[0])
CSSW=SRCW.split("CSSW='''")[1].split("'''")[0]
PC='<span class="pc17">60 %</span>'
rr=lambda th,n,m,st,pls,fmt:r(th,n,m,st,pls,fmt,right=(PC if st=='run' else None))
def segbar(kind):
    if kind=='fill':  # segments as progress bars with labels
        return '<div class="sf18">'+''.join(f'<div class="{c}"><em class="tr18"><u style="width:{w}%"></u></em><span>{ {"d":OK,"a":SP,"w":"<i class=em13></i>"}[c]} {t}</span></div>' for t,c,w in [("Text","d",100),("Bilder","a",60),("Musik","w",0)])+'</div>'
    if kind=='inner':  # active segment partially filled
        return '<div class="chs13 seg17 in18">'+''.join(f'<span class="{c}"{" style=--p:60%" if c=="a" else ""}>{ {"d":OK,"a":SP,"w":"<i class=em13></i>"}[c]} {t}</span>' for t,c in STEPS)+'</div>'
    return chips('seg17')
def combo(kind='seg',barpos='row',cls=''):
    out=''
    for th,n,m,st,pls,fmt in ROWS:
        if st=='run':
            bar='<i class="pb18"><u style="width:60%"></u></i>'
            inner=rr(th,n,m,st,pls,fmt)
            if barpos=='row': out+=f'<div class="ex14 rb">{inner}{segbar(kind)}</div>'
            elif barpos=='below': out+=f'<div class="ex14">{r(th,n,m,st,pls,fmt,right=PC)}{segbar(kind)}{bar}</div>'
            else: out+=f'<div class="ex14">{r(th,n,m,st,pls,fmt,right=PC)}{segbar(kind)}</div>'
        else: out+=r(th,n,m,st,pls,fmt)
    return card(H(),out,'fine bar '+cls)
V=[
('Balken in der Zeile + Mini-Leiste darunter', combo('seg','row')),
('Mini-Leiste, darunter Gesamtbalken', combo('seg','below','nob')),
('Leiste füllt sich selbst (Segmente als Balken)', combo('fill','none','nob')),
('Aktives Segment füllt sich zu 60 %', combo('inner','none','nob')),
('Wie 1, aber Leiste über volle Breite', combo('seg','row','wide')),
('Wie 3, Ring zeigt Prozent', combo('fill','none','nob').replace('<b>2/3</b>','<b>60%</b>')),
]
CSSB='''.nob .ex14 .r14::after{display:none}.rb .r14{padding-bottom:12px!important}.rb .seg17{margin-top:8px!important}.pb18{display:block;height:3px;margin:9px 0 0 45px;border-radius:3px;background:#E3ECFA;overflow:hidden}.pb18 u{display:block;height:100%;border-radius:3px;background:#0176FB}
.seg17 span{height:24px;padding:0 6px!important}
.sf18{display:flex;gap:4px;margin:4px 0 0 45px}.sf18>div{flex:1}.sf18 .tr18{display:block;height:4px;border-radius:3px;background:#E3ECFA;overflow:hidden}.sf18 .tr18 u{display:block;height:100%;background:#0176FB;border-radius:3px}.sf18 span{display:flex;align-items:center;gap:4px;margin-top:6px;font:600 9px/1 var(--font);color:#0B5BD3}.sf18 .w span{color:#9AA3B5}
.in18 .a{position:relative;overflow:hidden;background:#EAF2FE!important;color:#0176FB!important;box-shadow:inset 0 0 0 1px #CFE1FB}.in18 .a::before{content:"";position:absolute;inset:0;width:var(--p);background:#0176FB;opacity:.16}.in18 .a .sp13{border-color:#0176FB!important;border-right-color:transparent!important}
.wide .ex14 .chs13{margin-left:0}.wide .ex14 .r14::after{left:2px}'''
FITW='<script>const fit=()=>document.querySelectorAll(".stg").forEach(e=>{const p=e.parentElement;const s=Math.min(p.clientWidth/e.offsetWidth,(p.clientHeight-24)/e.offsetHeight,1.25);e.style.transform="translate(-50%,-50%) scale("+s+")"});addEventListener("load",fit);addEventListener("resize",fit);</script>'
body='<section class="vx"><div class="wrap"><div class="lab"><b>Schritt 03</b> · 3.W2.4 + 3.W2.7 kombiniert</div><div class="g2s">'+''.join(f'<div><div class="sq"><div class="art7"><div class="stg">{h}</div></div></div><span class="wl2">3.W2.K{k+1} · {t}</span></div>' for k,(t,h) in enumerate(V))+'</div></div></section>'
html=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – 3.W2 kombiniert</title>
<link rel="stylesheet" href="shared/base.css?v=w2b"><link rel="stylesheet" href="themes/deinpush.css?v=w2b"><link rel="stylesheet" href="shared/variants.css?v=w2b"><style>{CSS}{CSS2W}{CSS3_}{LAYW}{CSSW}{CSSB}</style></head><body>
<div class="vhead"><h1>3.W2.4 + 3.W2.7 · Balken + Mini-Leiste</h1><p>Sechs Varianten. Bitte 3.W2.K1–K6 wählen.</p></div>{body}<div style="height:60px"></div>{FITW}</body></html>'''
open(R+'schritt3-w2k.html','w').write(html);print('ok')
