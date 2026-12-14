src=open('/home/claude/gen/login.py').read()
exec(src.split('\nV=[')[0])
CSSL=src.split("CSSL='''")[1].split("'''")[0]
FAV='<span class="fav">d</span>'
IGW='<svg class="i" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="5.5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r="1.1" fill="#fff" stroke="none"/></svg>'
U={
 'a':f'<span class="url">{LOCK}dein-push.de/verbinden</span>',
 'b':f'<span class="url f">{FAV}<b>dein-push.de</b>/verbinden</span>',
 'c':f'<span class="url w">{LOCK}<b>dein-push.de</b>/verbinden</span>',
 'd':f'<span class="tab">{FAV}Konto verbinden · DeinPush</span>',
 'e':f'<span class="url f g">{LOCK}<b>dein-push.de</b></span>',
}
def frame2(inner,u='a',cls=''):
    return f'<div class="fr2 {cls}"><div class="tb2 {"tbt" if u=="d" else ""}"><i></i><i></i><i></i>{U[u]}</div><div class="in2">{inner}</div></div>'
IGB=lambda t='Mit Instagram fortfahren',c='igg':f'<span class="b2 {c}">{IGW if c=="igg" else pl("instagram","i")}{t}</span>'
TTB=lambda t='Mit TikTok fortfahren':f'<span class="b2 ttb">{pl("tiktok","i inv")}{t}</span>'
NOTE=f'<small class="nt2">{LOCK} Anmeldung direkt bei der Plattform</small>'
def md(ig='igg',note=True,extra='',sub='Mit deinem Konto verbinden'):
    return f'<div class="md2">{LOGO}<small class="sb2">{sub}</small>{IGB(c=ig)}{TTB()}{NOTE if note else ""}{extra}</div>'
V=[
('Adresse: Schloss + Pfad, Plattform-Knöpfe',frame2(md(),'a')),
('Adresse: Favicon, Domain fett',frame2(md(),'b')),
('Adresse: volle Breite, links',frame2(md(),'c')),
('Adresse als Browser-Tab',frame2(md(),'d')),
('Nur Domain, grünes Schloss',frame2(md(),'e')),
('Instagram mit Verlaufs-Rand',frame2(md('igo'),'b')),
('Hinweis als Chip, weitere Plattformen',frame2(md(note=False,extra=f'<div class="mo2"><span>Auch:</span>{pl("youtube","i")}{pl("facebook","i")}</div>'),'b')+f'<span class="ch2">{LOCK} Kein Passwort an DeinPush</span>'),
('Größer, ohne Untertitel',frame2(md(sub='',cls='') if False else f'<div class="md2 xl">{LOGO}{IGB()}{TTB()}{NOTE}</div>','b')),
]
CSS5='''.fr2{position:absolute;left:20px;top:8px;width:360px;padding:8px;border-radius:22px;background:#fff;box-shadow:0 0 0 1px #E3E8F1,0 24px 44px -30px rgba(0,16,75,.45)}.tb2{position:relative;display:flex;align-items:center;gap:5px;height:26px;padding:0 6px}.tb2 i{flex:none;width:7px;height:7px;border-radius:50%;background:#DCE1EA}
.url{font:500 9.5px/1 var(--font);color:#8A93A6;padding:5px 11px;border-radius:8px;top:3px}.url b{font-weight:600;color:#14182A}.url svg{width:9px}.url.w{position:static;transform:none;flex:1;margin-left:8px;justify-content:flex-start}.url.g svg{color:#18A957}.fav{display:inline-grid;place-items:center;width:12px;height:12px;border-radius:4px;background:#0176FB;color:#fff;font:800 8px/1 var(--font)}
.tbt{align-items:flex-end}.tab{flex:none;width:auto;display:inline-flex;align-items:center;gap:5px;margin:0 0 -4px 10px;padding:6px 12px 8px;border-radius:9px 9px 0 0;background:#E6F0FE;font:600 9.5px/1 var(--font);color:#14182A}
.in2{position:relative;height:224px;margin-top:4px;border-radius:14px;background:#E6F0FE;display:grid;place-items:center}
.md2{display:flex;flex-direction:column;align-items:stretch;gap:8px;width:238px;padding:16px;border-radius:16px;background:#fff;box-shadow:0 18px 30px -18px rgba(0,16,75,.3)}.md2 .lg{height:23px;align-self:center}.sb2{text-align:center;font:500 11px/1.2 var(--font);color:#7B849A;margin-bottom:2px}.sb2:empty{display:none}
.b2{display:flex;align-items:center;justify-content:center;gap:7px;height:36px;border-radius:10px;font:700 11.5px/1 var(--font);color:#fff}.b2 .i{width:15px;height:15px}.igg{background:linear-gradient(90deg,#FEB43F 0%,#F2295B 38%,#C42FA0 70%,#7A3BE6 100%)}.igo{color:#14182A;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(90deg,#FEB43F,#F2295B,#C42FA0,#7A3BE6) border-box;border:1.5px solid transparent}.ttb{background:#111318}.ttb .inv{filter:brightness(0) invert(1)}
.nt2{display:flex;align-items:center;justify-content:center;gap:4px;font:500 9.5px/1 var(--font);color:#18A957;margin-top:2px}.nt2 svg{width:9px}
.mo2{display:flex;align-items:center;justify-content:center;gap:6px;font:500 9.5px/1 var(--font);color:#8A93A6}.mo2 .i{width:13px;height:13px}
.ch2{position:absolute;left:50%;bottom:-2px;transform:translateX(-50%);display:inline-flex;align-items:center;gap:5px;padding:7px 12px;border-radius:99px;background:#fff;font:600 10px/1 var(--font);color:#14182A;white-space:nowrap;box-shadow:0 0 0 1px #E3E8F1,0 12px 22px -14px rgba(0,16,75,.45)}.ch2 svg{width:10px;color:#18A957}
.md2.xl{width:256px;gap:10px;padding:20px 18px}.md2.xl .lg{height:27px;margin-bottom:6px}.md2.xl .b2{height:40px;font-size:12.5px}'''
FIT='<script>const fit=()=>document.querySelectorAll(".stg").forEach(e=>{const p=e.parentElement;const s=Math.min(p.clientWidth/400,p.clientHeight/280);e.style.transform="translate(-50%,-50%) scale("+s+")"});addEventListener("load",fit);addEventListener("resize",fit);</script>'
body='<section class="vx"><div class="wrap"><div class="lab"><b>Karte 3 · Sichere Anbindung</b> · 3X.2 weiter: ohne Punkte, größeres Fenster, Knöpfe in Plattform-Farben, Varianten für die Adresse</div><div class="g6">'+''.join(f'<article class="cd6"><div class="art6"><div class="stg"><div class="s0">{h}</div></div></div><span class="wl2">3X.2.{k+1} · {t}</span></article>' for k,(t,h) in enumerate(V))+'</div></div></section>'
html=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – 3X.2 verbessert</title>
<link rel="stylesheet" href="shared/base.css?v=x2"><link rel="stylesheet" href="themes/deinpush.css?v=x2"><link rel="stylesheet" href="shared/variants.css?v=x2"><style>{CSS}{LAYS}.art6 .stg>div.s0{{position:relative;width:400px;height:280px;margin-top:0}}{CSSL}{CSS5}</style></head><body>
<div class="vhead"><h1>3X.2 · Hellblaue Fläche · verbessert</h1><p>Acht Varianten. Bitte 3X.2.1–3X.2.8 wählen.</p></div>{body}<div style="height:60px"></div>{FIT}</body></html>'''
open(R+'darum-3x2.html','w').write(html);print('ok')
