SRC=open('/home/claude/gen/s3up3.py').read()
exec(SRC.split('\nV=[')[0])
CSS3_=SRC.split("CSS3='''")[1].split("'''")[0]
LAYW=open('/home/claude/gen/s3up2.py').read().split("LAY='''")[1].split("'''")[0]
CSS2W=open('/home/claude/gen/s3up2.py').read().split("CSS2='''")[1].split("'''")[0]
ROWS=[("anna","Reel · Morgenroutine","Fertig","ok",("instagram","tiktok"),"REEL"),("mia","Diashow · Café-Test","läuft · Bild 3 von 5","run",("instagram",),"DIA"),("luca","Story · Fragerunde","Wartet","wait",("instagram",),"STORY")]
STEPS=[("Text","d"),("Bilder","a"),("Musik","w")]
def chips(cls=''):return f'<div class="chs13 {cls}">'+''.join(f'<span class="{c}">{ {"d":OK,"a":SP,"w":"<i class=em13></i>"}[c]} {t}</span>' for t,c in STEPS)+'</div>'
def r(th,n,m,st,pls,fmt,cls='',right=None,thumb=None):
    s=right if right is not None else {'ok':f'<span class="s14 ok">{CK}</span>','run':f'<span class="s14 run">{SP}</span>','wait':'<span class="s14 w"></span>'}[st]
    t=thumb(th,fmt) if thumb else img(th,"t14")
    return f'<div class="r14 {cls}">{t}<div><b>{n}</b><small>{"".join(pl(p,"pi13") for p in pls)}<em>{m}</em></small></div>{s}</div>'
def card(head,rows_html,cls=''):return f'<div class="pn14 w2 {cls}">{head}{rows_html}</div>'
H=lambda lbl='2/3',pct=50,t='KI erstellt 3 Beiträge',s='noch etwa 1 Min.':head(t,s,pct,lbl)
def std(rowfn=r,chipcls='',excls='',head_=None,cls=''):
    out=''
    for th,n,m,st,pls,fmt in ROWS:
        if st=='run': out+=f'<div class="ex14 {excls}">{rowfn(th,n,m,st,pls,fmt)}{chips(chipcls)}</div>'
        else: out+=rowfn(th,n,m,st,pls,fmt)
    return card(head_ or H(),out,cls)
PILL={'ok':'<span class="pl17 g">Fertig</span>','run':'<span class="pl17 b">Läuft</span>','wait':'<span class="pl17">Wartet</span>'}
TH=lambda th,fmt:f'<span class="th17">{img(th,"")}<b>{fmt}</b></span>'
V=[
('Feiner: Typo, Abstände, dünnerer Ring', std(cls='fine')),
('Status als Text-Pille rechts', std(rowfn=lambda *a:r(*a,right=PILL[a[3]]),cls='fine')),
('Größere Vorschaubilder mit Format-Etikett', std(rowfn=lambda *a:r(*a,thumb=TH),cls='fine big')),
('Aktive Zeile mit Balken statt Spinner', std(rowfn=lambda th,n,m,st,pls,fmt:r(th,n,m,st,pls,fmt,right=('<span class="pc17">60 %</span>' if st=='run' else None)),cls='fine bar')),
('Kopf mit Format-Zählern', std(head_=H()+'<div class="cnt17"><span>1 Reel</span><span>1 Diashow</span><span>1 Story</span></div>',cls='fine')),
('Fertige Zeile gedämpft, aktive betont', std(cls='fine dim')),
('Schritte als Mini-Leiste', std(chipcls='seg17',cls='fine')),
('Ohne Trennlinien, Zeilen als Kacheln', std(cls='fine tiles')),
]
CSSW='''.w2.fine{width:340px;padding:16px}.fine .ph14{padding:0 2px 12px;margin-bottom:6px;border-color:#F0F2F6}.fine .rg14 svg circle:last-child{stroke-width:3}.fine .rg14 svg circle:first-child{stroke-width:3;stroke:#EDF1F7}.fine .rg14 b{font:700 10px/1 var(--font);color:#1F2638}.fine .ph14>span:last-child b{font:700 13px/1.2 var(--font);color:#141A2B;letter-spacing:-.01em}.fine .ph14 small{font:500 10px/1 var(--font);color:#7E879A;margin-top:4px}
.fine .r14{gap:11px;padding:9px 2px}.fine .r14+.r14{border-top:1px solid #F2F4F8}.fine .t14{width:34px;height:40px;border-radius:9px}.fine .r14 b{font:600 11.5px/1.2 var(--font);color:#141A2B}.fine .r14 small{margin-top:5px;gap:3px}.fine .pi13{width:12px;height:12px}.fine .r14 em{font:500 9.5px/1 var(--font);color:#7E879A;margin-left:4px}
.fine .s14{width:20px;height:20px}.fine .s14.ok svg{width:10px}.fine .ex14{margin:4px -8px;padding:2px 8px 11px;border-radius:12px;background:#F6F9FF;box-shadow:inset 0 0 0 1px #E1ECFC}.fine .ex14 .chs13{margin:3px 0 0 45px;gap:5px}.fine .chs13 span{padding:5px 8px;font:600 9.5px/1 var(--font)}.fine .chs13 .d{background:#fff;color:#0B5BD3;box-shadow:inset 0 0 0 1px #DCE9FB}.fine .chs13 .a{background:#0176FB;color:#fff;border:0}.fine .chs13 .a .sp13{border-color:#fff;border-right-color:transparent}.fine .chs13 .w{background:#fff;color:#9AA3B5;box-shadow:inset 0 0 0 1px #EDF0F5}
.pl17{padding:5px 8px;border-radius:99px;background:#F2F4F8;color:#8A93A6;font:700 9px/1 var(--font)}.pl17.g{background:#E8F7EE;color:#15944A}.pl17.b{background:#EAF2FE;color:#0176FB}
.th17{position:relative;flex:none;width:40px;height:50px}.th17 img{width:100%;height:100%;border-radius:10px;object-fit:cover}.th17 b{position:absolute!important;left:50%;bottom:-5px;transform:translateX(-50%);padding:2.5px 5px;border-radius:5px;background:#fff;color:#0176FB!important;font:800 7px/1 var(--font)!important;letter-spacing:.04em;box-shadow:0 2px 5px rgba(16,40,90,.15);white-space:nowrap}.big .ex14 .chs13{margin-left:51px}
.pc17{font:700 10px/1 var(--font);color:#0176FB}.bar .ex14 .r14{position:relative}.bar .ex14 .r14::after{content:"";position:absolute;left:47px;right:2px;bottom:0;height:3px;border-radius:3px;background:linear-gradient(90deg,#0176FB 60%,#E3ECFA 60%)}
.cnt17{display:flex;gap:5px;margin:-4px 0 8px 2px}.cnt17 span{padding:4px 7px;border-radius:6px;background:#F4F6FA;font:600 9px/1 var(--font);color:#5D667A}
.dim>.r14:nth-child(2){opacity:.5}.dim .ex14{box-shadow:inset 0 0 0 1.5px #0176FB,0 8px 18px -10px rgba(1,118,251,.45);background:#fff}
.seg17{display:flex!important;gap:3px!important}.seg17 span{flex:1;justify-content:center;border-radius:6px!important}
.tiles .r14+.r14{border:0}.tiles>.r14{margin-top:6px;padding:8px;border-radius:12px;background:#F7F8FB}.tiles .ex14{margin:6px 0;padding:0 0 10px}.tiles .ex14 .r14{padding:8px}.tiles .ex14 .chs13{margin-left:53px}'''
body='<section class="vx"><div class="wrap"><div class="lab"><b>Schritt 03</b> · 3.W2 ist auf der Seite · Varianten für das UI</div><div class="g2s">'+''.join(f'<div><div class="sq"><div class="art7"><div class="stg">{h}</div></div></div><span class="wl2">3.W2.{k+1} · {t}</span></div>' for k,(t,h) in enumerate(V))+'</div></div></section>'
FITW='<script>const fit=()=>document.querySelectorAll(".stg").forEach(e=>{const p=e.parentElement;const s=Math.min(p.clientWidth/e.offsetWidth,(p.clientHeight-24)/e.offsetHeight,1.25);e.style.transform="translate(-50%,-50%) scale("+s+")"});addEventListener("load",fit);addEventListener("resize",fit);</script>'
html=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – 3.W2 verbessert</title>
<link rel="stylesheet" href="shared/base.css?v=w2"><link rel="stylesheet" href="themes/deinpush.css?v=w2"><link rel="stylesheet" href="shared/variants.css?v=w2"><style>{CSS}{CSS2W}{CSS3_}{LAYW}{CSSW}</style></head><body>
<div class="vhead"><h1>3.W2 · Ring + aktive Zeile · UI verbessert</h1><p>Acht Varianten. 3.W2 steht schon auf der Seite.</p></div>{body}<div style="height:60px"></div>{FITW}</body></html>'''
open(R+'schritt3-w2.html','w').write(html);print('ok')
