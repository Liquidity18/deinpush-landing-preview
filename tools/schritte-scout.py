import re
s=open('/home/claude/deinpush-landing-preview/index.html').read()
i=s.index('id="fl-ablauf"');a=s.rfind('<section',0,i);b=s.index('</section>',i)+10
sec=s[a:b]
head=sec[sec.index('<div class="steps-head">'):sec.index('<div class="steps">')]
TX=re.findall(r'<h3>(.*?)</h3><p>(.*?)</p>',sec)
def ic(p):return f'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
ICO=[ic('<rect x="4" y="6" width="18" height="22" rx="3"/><path d="M9 12h8M9 17h5"/><circle cx="23" cy="21" r="5"/><path d="M21 21h4M23 19v4"/>'),
ic('<rect x="4" y="5" width="20" height="16" rx="3"/><path d="M4 10h20"/><circle cx="21" cy="22" r="5"/><path d="m25 26 3 3"/>'),
ic('<rect x="4" y="4" width="22" height="22" rx="3"/><path d="m16 9 1.6 4.4L22 15l-4.4 1.6L16 21l-1.6-4.4L10 15l4.4-1.6z"/>'),
ic('<rect x="4" y="6" width="22" height="20" rx="3"/><path d="M4 12h22M10 3v5M20 3v5"/><path d="m11 19 3 3 6-6"/>'),
ic('<rect x="4" y="4" width="22" height="22" rx="3"/><path d="M10 20v-4M15 20v-8M20 20v-6"/>'),
ic('<path d="M16 4a8 8 0 0 0-5 14v3h10v-3a8 8 0 0 0-5-14z"/><path d="M12 25h8M13 28h6"/>')]
SPIN='<i class="spn"></i>';CK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
SPK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/></svg>'
pi=lambda n:f'<img class="pl" src="{n}-a.svg" alt="">'
def card(inner,cls=''):return f'<div class="sc-c {cls}">{inner}</div>'
def pill(t,ok=False):return f'<div class="sc-pw"><span class="sc-pill">{CK if ok else SPIN}{t}</span></div>'
def li(rows):return card(''.join(f'<div class="sc-li">{a}<span>{b}</span>{c}</div>' for a,b,c in rows),'li')
DPI='<img class="pl" src="ki-spark.svg" alt="">'
M=[
'<div class="flt l">'+''.join(f'<span style="left:{x}px;top:{y}px">{pi(n)}</span>' for x,y,n in [(30,0,'twitch'),(0,46,'facebook'),(54,46,'youtube'),(30,92,'instagram')])+'</div><div class="flt r">'+''.join(f'<span style="left:{x}px;top:{y}px">{pi(n)}</span>' for x,y,n in [(30,0,'tiktok'),(0,46,'instagram'),(54,46,'facebook'),(30,92,'youtube')])+'</div>'+
card('<b class="ttl">Deine Konten</b><small class="sub">Verbunden über offizielle Schnittstellen</small>'+''.join(f'<div class="sc-r">{pi(n)}<span><em>{t}</em><u style="width:{w}%;background:{c}"></u></span><b class="{k}">{v}</b></div>' for n,t,w,c,v,k in [('instagram','Instagram',30,'#DD2A7B','Verbunden','g'),('tiktok','TikTok',40,'#111','Verbunden','g'),('youtube','YouTube',25,'#FF0000','Verbunden','g'),('facebook','Facebook',12,'#1877F2','Verbinden','b')]),'stk'),
card('<div class="ctr">'+pi('instagram')+'<b class="num">12,4 Tsd.</b><span class="cap">Reel · Morgenroutine</span><small class="sub">@fitlab.berlin · deine Nische</small></div>','stk')+pill('KI analysiert den Beitrag …')+li([(DPI,'DeinPush KI',''),(SPIN,'Hook in den ersten 2 Sekunden',''),(SPIN,'Thema: Morgenroutine',''),(SPIN,'Format: Reel, 25 Sek.','')]),
li([(DPI,'DeinPush KI',''),(f'<i class="okc">{CK}</i>','Caption geschrieben','<em class="gr">fertig</em>'),(f'<i class="okc">{CK}</i>','5 Bilder erstellt','<em class="gr">fertig</em>')])+pill('Entwurf fertig',True)+card('<div class="ctr">'+pi('instagram')+'<b class="num">Café-Test</b><span class="cap">Karussell · 5 Bilder</span><small class="sub">Entwurf · in deinem Stil</small></div>','stk'),
card('<b class="ttl">Diese Woche</b><small class="sub">3 Beiträge geplant</small>'+''.join(f'<div class="sc-r">{pi(n)}<span><em>{t}</em><u style="width:{w}%;background:#0176FB"></u></span><b class="n">{v}</b></div>' for n,t,w,v in [('instagram','Reel · Morgenroutine',100,'Mo 18:00'),('tiktok','Café-Test',60,'Mi 12:30'),('instagram','Story · Q&amp;A',30,'Fr 19:00')]),'stk')+pill('Automatisch posten aktiv',True)+card('<div class="ctr">'+pi('tiktok')+'<b class="num">Mi, 12:30</b><span class="cap">Café-Test wird veröffentlicht</span><small class="sub">auch wenn du offline bist</small></div>','stk'),
card('<b class="ttl">Deine Beiträge</b><small class="sub">Letzte 30 Tage</small>'+''.join(f'<div class="sc-r">{pi(n)}<span><em>{t}</em><u style="width:{w}%;background:{c}"></u></span><b class="n">{v}</b></div>' for n,t,w,c,v in [('instagram','Reel · Morgenroutine',90,'#18A957','12,4 Tsd.'),('tiktok','Café-Test',62,'#0176FB','8,1 Tsd.'),('instagram','Karussell · Tipps',40,'#7C5CFF','4,9 Tsd.'),('youtube','Short · Q&amp;A',18,'#F5A524','2,2 Tsd.')]),'stk'),
card('<div class="ctr"><span class="kic">'+SPK+'</span><b class="num s">Café-Reels laufen +38 % besser</b><small class="sub">Vorschlag: Serie „Neue Cafés“, freitags 18 Uhr</small></div>','stk')+pill('Ideen übernehmen',True)+li([(f'<i class="okc">{CK}</i>','Idee in Entwürfe übernehmen','<em class="gr">+1</em>'),(f'<i class="okc">{CK}</i>','Fr 18:00 einplanen','<em class="gr">+1</em>')]),
]
rows=''.join(f'<div class="sc-row reveal"><div class="sc-pan"><div class="sc-stage">{M[k]}</div></div><div class="sc-tx"><span class="sc-ic">{ICO[k]}</span><h3>{t}</h3><p>{p}</p>{"<i class=sc-ln></i>" if k<5 else ""}</div></div>' for k,(t,p) in enumerate(TX))
new=f'<section class="sec" id="fl-ablauf"><div class="wrap">{head}<div class="sc">{rows}</div></div></section>'
CSS='''
#fl-ablauf .sc{display:flex;flex-direction:column;gap:12px;margin-top:56px}
.sc-row{display:grid;grid-template-columns:700px 1fr;gap:110px;align-items:center}
.sc-pan{position:relative;height:540px;border-radius:28px;background:#F6F7F9;display:grid;place-items:center;overflow:hidden}
.sc-stage{position:relative;width:300px;display:flex;flex-direction:column;align-items:stretch}
.sc-c{position:relative;padding:22px 22px 18px;border-radius:16px;background:#fff;border:1px solid #ECEEF2;box-shadow:0 1px 2px rgba(16,24,40,.04),0 14px 30px -18px rgba(16,24,40,.22)}
.sc-c.stk::before,.sc-c.stk::after{content:"";position:absolute;left:10px;right:10px;height:12px;border:1px solid #ECEEF2;background:#fff;z-index:-1}
.sc-c.stk::before{top:-11px;border-radius:12px 12px 0 0;border-bottom:0}.sc-c.stk::after{bottom:-11px;border-radius:0 0 12px 12px;border-top:0}
.sc-c.li{padding:0}.sc-li{display:flex;align-items:center;gap:12px;padding:14px 18px;border-top:1px solid #F0F1F4;font:600 13px/1.2 var(--font);color:var(--brand-navy)}.sc-li:first-child{border-top:0}.sc-li>span{flex:1}.sc-li .pl{width:16px;height:16px}
.ttl{display:block;font:700 18px/1.2 var(--font);color:var(--brand-navy)}.sub{display:block;margin-top:4px;font:500 11.5px/1.3 var(--font);color:#8A93A6}
.sc-r{display:flex;align-items:center;gap:12px;margin-top:16px}.sc-r .pl{width:18px;height:18px;flex:none}.sc-r>span{flex:1;min-width:0}.sc-r em{display:block;font:600 12.5px/1 var(--font);font-style:normal;color:var(--brand-navy);margin-bottom:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.sc-r u{display:block;height:3px;border-radius:9px;text-decoration:none}.sc-r>span{background:linear-gradient(90deg,#E6E8EE 50%,transparent 0) 0 100%/6px 1px repeat-x}
.sc-r>b{font:700 11.5px/1 var(--font);white-space:nowrap}.sc-r>b.g{color:#18A957}.sc-r>b.b{color:var(--brand-blue)}.sc-r>b.n{color:var(--brand-navy)}
.ctr{display:flex;flex-direction:column;align-items:center;text-align:center;gap:4px;padding:6px 0}.ctr .pl{width:26px;height:26px;margin-bottom:6px}.num{font:600 24px/1.1 var(--font);color:var(--brand-navy)}.num.s{font-size:17px;font-weight:700;margin-top:4px}.cap{font:600 12.5px/1.2 var(--font);color:var(--brand-navy);margin-top:4px}.ctr .sub{margin-top:0}
.sc-pw{position:relative;display:flex;justify-content:center;padding:18px 0;margin:0 12px;border-left:1px solid #ECEEF2;border-right:1px solid #ECEEF2;background:#fff}
.sc-pill{display:inline-flex;align-items:center;gap:8px;padding:11px 20px;border-radius:999px;background:linear-gradient(180deg,#2A8BFF,#0166E0);color:#fff;font:700 13px/1 var(--font);box-shadow:0 0 0 6px rgba(1,118,251,.1),0 0 0 13px rgba(1,118,251,.05),0 10px 22px -8px rgba(1,118,251,.7)}.sc-pill svg{width:14px;height:14px}
.spn{display:inline-block;width:14px;height:14px;flex:none;border-radius:50%;background:conic-gradient(currentColor 0 25%,transparent 0 37%,currentColor 0 62%,transparent 0 75%,currentColor 0);-webkit-mask:radial-gradient(circle,transparent 3px,#000 3.5px);mask:radial-gradient(circle,transparent 3px,#000 3.5px);opacity:.55;animation:spn 1.2s linear infinite}.sc-li .spn{color:#9AA3B8}@keyframes spn{to{transform:rotate(360deg)}}
.okc{display:grid;place-items:center;width:18px;height:18px;border-radius:50%;background:var(--brand-blue);color:#fff;flex:none}.okc svg{width:10px}.gr{font:700 11px/1;font-style:normal;color:#18A957;padding:4px 7px;border-radius:6px;background:#E8F7EE}
.kic{display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:#EAF2FE;color:var(--brand-blue)}.kic svg{width:20px}
.flt{position:absolute;top:50%;width:94px;height:130px;margin-top:-65px}.flt.l{left:-150px}.flt.r{right:-150px}.flt span{position:absolute;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:#fff;box-shadow:0 6px 14px -8px rgba(16,24,40,.25)}.flt img{width:18px;height:18px}.flt.l span:nth-child(odd),.flt.r span:nth-child(even){opacity:.45;filter:grayscale(1)}
.sc-tx{position:relative;align-self:stretch;display:flex;flex-direction:column;justify-content:center;max-width:420px}
.sc-ic{display:block;width:40px;height:40px;margin-bottom:22px;color:var(--brand-navy)}.sc-ic svg{width:40px;height:40px}
.sc-tx h3{margin:0;font:800 30px/1.18 var(--font);color:var(--brand-navy)}.sc-tx p{margin:14px 0 0;font:500 16px/1.6 var(--font);color:var(--brand-text)}
.sc-ln{position:absolute;left:20px;bottom:-12px;height:calc(50% - 150px);width:1px;background:#E3E6EC}.sc-ln::after{content:"";position:absolute;left:-4px;top:50%;width:7px;height:7px;border-right:1px solid #B9C0CE;border-bottom:1px solid #B9C0CE;transform:rotate(45deg);background:#fff;box-shadow:0 0 0 6px #fff}
@media(max-width:1300px){.sc-row{grid-template-columns:1.2fr 1fr;gap:56px}}
@media(max-width:900px){.sc-row{grid-template-columns:1fr;gap:28px}.sc-tx{order:-1;max-width:none}.sc-ln{display:none}.sc-pan{height:auto;padding:40px 0}.flt{display:none}#fl-ablauf .sc{gap:56px}.sc-tx h3{font-size:24px}}
@media(max-width:420px){.sc-stage{width:280px}}
'''
banner='<div style="position:fixed;left:16px;bottom:16px;z-index:9999;max-width:420px;padding:14px 16px;border-radius:14px;background:#0E1A3A;color:#fff;font:600 13px/1.45 Figtree,system-ui,sans-serif"><b>Schritte · Stil wie Scout</b><br>Links helle Flächen mit gestapelten Karten und leuchtendem Status-Knopf, rechts Icon, Titel, Text und feine Linie mit Pfeil zum nächsten Schritt.</div>'
h=s[:a]+new+s[b:]
h=h.replace('</head>',f'<style>{CSS}</style></head>',1).replace('</body>',banner+'<script>addEventListener("load",()=>{document.querySelectorAll("#fl-ablauf .reveal").forEach(e=>e.classList.add("in"));setTimeout(()=>document.querySelector("#fl-ablauf").scrollIntoView(),60)})</script></body>',1)
h=re.sub(r'<title>.*?</title>','<title>DeinPush – Schritte Scout-Stil</title>',h)
open('/home/claude/deinpush-landing-preview/schritte-scout.html','w').write(h);print('ok')
