exec(open('/home/claude/gen/z2.py').read().split('V=[')[0])
CSS2_=open('/home/claude/gen/z2.py').read().split("CSS2='''")[1].split("'''")[0]
LAY_=open('/home/claude/gen/z2.py').read().split("LAY='''")[1].split("'''")[0]
CH=lambda t='Verbunden':f'<span class="zs"><i></i>{t}</span>'
LK='<span class="zk">'+LOCK+'</span>'
VB='<span class="zv">Verbinden</span>'
def c(n,on,x,y,r,w,h,sub,extra='',cls='big'):
    if n!='instagram' and 'fr' not in cls: cls+=' bk'
    return card(n,on,x,y,r,w,h,sub,extra,cls)
V=[
('Basis: Chip + Schloss, große Logos',
 c('tiktok',1,176,38,8,170,100,'Verbunden',CH())+c('instagram',1,46,14,-6,200,118,'Offizielle API',CH()+LK)),
('Hinten noch nicht verbunden',
 c('tiktok',0,176,38,8,170,100,'Nicht verbunden',VB)+c('instagram',1,46,14,-6,200,118,'Offizielle API',CH()+LK)),
('Drei Plattformen im Fächer',
 c('youtube',0,236,56,12,150,88,'Aus',VB,'big sm2')+c('tiktok',1,150,32,4,160,96,'Verbunden',CH(),'big sm2')+c('instagram',1,22,14,-6,195,118,'Offizielle API',CH()+LK)),
('Gerader, ruhiger',
 c('tiktok',1,182,44,5,165,98,'Verbunden',CH())+c('instagram',1,56,18,-3,200,118,'Offizielle API',CH()+LK,'big soft')),
('Schloss im Text, Chip unten',
 c('tiktok',1,176,38,8,170,100,'Verbunden','<span class="zs bt"><i></i>Aktiv</span>')+c('instagram',1,46,14,-6,200,118,'<span class="lk">'+LOCK+'</span>Offizielle API','<span class="zs bt"><i></i>Verbunden</span>')),
('Mit Sicherheits-Badge',
 c('tiktok',1,176,38,8,170,100,'Verbunden',CH())+c('instagram',1,46,14,-6,200,118,'Offizielle API',CH()+LK)+'<span class="sb">'+LOCK+'<b>Kein Passwort nötig</b></span>'),
]
CSS3='''.bk .zb{place-items:center end;padding-right:22px}.bk .zs,.bk .zv{left:auto;right:10px;transform:none;top:auto;bottom:8px}.bk .zf b,.bk .zf small{visibility:hidden}.bk .zs.bt{left:auto;right:10px;transform:none}.sm2.bk .zb{padding-right:14px}
.zf small{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-right:42px}.zf small .lk{display:inline-grid;vertical-align:-2px;margin-right:4px;color:#18A957}.zf small .lk svg{width:10px}
.big .zl{width:70px;height:70px}.big .zl img{width:56px;height:56px}.sm2 .zl img{width:42px;height:42px}.sm2 .zf b{font-size:11.5px}
.zs{box-shadow:0 4px 10px -6px rgba(0,16,75,.3)}.zs.bt{top:auto;bottom:8px;left:50%;transform:translateX(-50%)}.zk{box-shadow:0 4px 10px -6px rgba(0,16,75,.3)}
.zc{box-shadow:0 1px 0 rgba(0,16,75,.04),0 26px 44px -24px rgba(0,16,75,.5)}.zc+.zc{z-index:2}.soft{box-shadow:0 0 0 1px #E3EAF6,0 30px 50px -26px rgba(1,118,251,.45)}
.zc.off .zb{opacity:1;filter:grayscale(.35)}.zc.off .zl{opacity:.55}.zv{box-shadow:0 6px 14px -6px rgba(1,118,251,.6)}
.sb{position:absolute;right:30px;bottom:-6px;z-index:3;display:inline-flex;align-items:center;gap:6px;padding:7px 11px;border-radius:999px;background:#fff;color:#18A957;box-shadow:0 0 0 1px #E3EAF6,0 12px 24px -14px rgba(0,16,75,.45)}.sb svg{width:12px}.sb b{font:700 10.5px/1 var(--font);color:#14182A}'''
body='<section class="vx"><div class="wrap"><div class="lab"><b>Karte 3 · Sichere Anbindung</b> · 3Z2.2 + 3Z2.3 kombiniert</div><div class="g6">'+''.join(f'<article class="cd6"><div class="art6"><div class="stg"><div>{h}</div></div></div><span class="wl2">3Z3.{k+1} · {t}</span></article>' for k,(t,h) in enumerate(V))+'</div></div></section>'
FIT='<script>const fit=()=>document.querySelectorAll(".stg").forEach(e=>{const p=e.parentElement;const s=Math.min(p.clientWidth/400,p.clientHeight/280);e.style.transform="translate(-50%,-50%) scale("+s+")"});addEventListener("load",fit);addEventListener("resize",fit);</script>'
html=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – 3Z3 kombiniert</title>
<link rel="stylesheet" href="shared/base.css?v=z3"><link rel="stylesheet" href="themes/deinpush.css?v=z3"><link rel="stylesheet" href="shared/variants.css?v=z3"><style>{CSS}{CSS2_}{CSS3}{LAY_}</style></head><body>
<div class="vhead"><h1>3Z3 · Status-Chip + große Logos · kombiniert</h1><p>Sechs Varianten aus 3Z2.2 und 3Z2.3. Bitte 3Z3.1–3Z3.6 wählen.</p></div>{body}<div style="height:60px"></div>{FIT}</body></html>'''
open(R+'darum-3z3.html','w').write(html);print('ok')
