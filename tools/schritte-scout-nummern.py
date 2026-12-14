import re
R='/home/claude/deinpush-landing-preview/'
s=open(R+'index.html').read()
i=s.index('id="fl-ablauf"');a=s.rfind('<section',0,i);b=s.index('</section>',i)+10
sec=s[a:b]
head=sec[sec.index('<div class="steps-head">'):sec.index('<div class="steps">')]
TX=re.findall(r'<h3>(.*?)</h3><p>(.*?)</p>',sec)
def grab(src,start):
    d=0;k=start
    for m in re.finditer(r'<(/?)div\b',src[start:]):
        d+=-1 if m.group(1) else 1
        if d==0:
            e=src.index('>',start+m.start())+1;return src[start:e]
MOCK=[];pos=0
while True:
    j=sec.find('<div class="mock">',pos)
    if j<0:break
    MOCK.append(grab(sec,j));pos=j+10
def ic(p):return f'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
ICO=[ic('<rect x="4" y="6" width="18" height="22" rx="3"/><path d="M9 12h8M9 17h5"/><circle cx="23" cy="21" r="5"/><path d="M21 21h4M23 19v4"/>'),
ic('<rect x="4" y="5" width="20" height="16" rx="3"/><path d="M4 10h20"/><circle cx="21" cy="22" r="5"/><path d="m25 26 3 3"/>'),
ic('<rect x="4" y="4" width="22" height="22" rx="3"/><path d="m16 9 1.6 4.4L22 15l-4.4 1.6L16 21l-1.6-4.4L10 15l4.4-1.6z"/>'),
ic('<rect x="4" y="6" width="22" height="20" rx="3"/><path d="M4 12h22M10 3v5M20 3v5"/><path d="m11 19 3 3 6-6"/>'),
ic('<rect x="4" y="4" width="22" height="22" rx="3"/><path d="M10 20v-4M15 20v-8M20 20v-6"/>'),
ic('<path d="M16 4a8 8 0 0 0-5 14v3h10v-3a8 8 0 0 0-5-14z"/><path d="M12 25h8M13 28h6"/>')]
V={
'A':('Icon + „Schritt 01“','Linien-Icon wie Scout, darüber kleine Nummer „Schritt 01 / 06“.'),
'B':('Große Nummer statt Icon','Blaue Nummer 01 groß, kein Icon.'),
'C':('Blaue Kachel + Nummer-Badge','Icon in hellblauer Kachel, kleine runde Nummer oben rechts.'),
'D':('Icon + Nummer nebeneinander','Icon im Rahmen, daneben „01“ und eine feine Linie.'),
'E':('Nummer auf der Linie','Links eine durchgehende feine Linie, darauf Kreise mit Nummer, daneben Icon + Text.'),
'F':('Gefülltes blaues Icon + Nummer im Titel','Blaue runde Fläche mit weißem Icon, Nummer vor dem Titel in Blau.'),
}
def headv(k,n,icon):
    N=f'{n+1:02d}'
    if k=='A':return f'<span class="sn-lb">Schritt {N} <em>/ 06</em></span><span class="sc-ic">{icon}</span>'
    if k=='B':return f'<span class="sn-big">{N}</span>'
    if k=='C':return f'<span class="sn-tile">{icon}<i>{n+1}</i></span>'
    if k=='D':return f'<span class="sn-row"><span class="sn-fr">{icon}</span><b>{N}</b><i></i></span>'
    if k=='E':return f'<span class="sn-dot">{n+1}</span><span class="sc-ic">{icon}</span>'
    if k=='F':return f'<span class="sn-fill">{icon}</span>'
def title(k,n,t):return f'<h3>{"<b class=sn-t>%02d</b>"%(n+1) if k=="F" else ""}{t}</h3>'
CSS='''
#fl-ablauf .sc{display:flex;flex-direction:column;gap:120px;margin-top:56px}
.sc-row{display:grid;grid-template-columns:700px 1fr;gap:110px;align-items:center}
.sc-row .mock{margin:0}
.sc-tx{position:relative;align-self:stretch;display:flex;flex-direction:column;justify-content:center;max-width:430px}
.sc-ic{display:block;width:40px;height:40px;margin-bottom:22px;color:var(--brand-navy)}.sc-ic svg{width:40px;height:40px}
.sc-tx h3{margin:0;font:800 30px/1.18 var(--font);color:var(--brand-navy)}.sc-tx p{margin:14px 0 0;font:500 16px/1.6 var(--font);color:var(--brand-text)}
.sc-ln{position:absolute;left:20px;top:calc(50% + 170px);height:calc(50% - 110px);width:1px;background:#E3E6EC}.sc-ln::after{content:"";position:absolute;left:-4px;top:50%;width:7px;height:7px;border-right:1px solid #B9C0CE;border-bottom:1px solid #B9C0CE;transform:rotate(45deg);background:#fff;box-shadow:0 0 0 6px #fff}
.sn-lb{display:block;margin-bottom:16px;font:800 13px/1 var(--font);letter-spacing:.08em;text-transform:uppercase;color:var(--brand-blue)}.sn-lb em{font-style:normal;color:#B3BACB}
.sn-big{display:block;margin-bottom:16px;font:900 56px/1 var(--font);color:var(--brand-blue);letter-spacing:-.02em}
.sn-tile{position:relative;display:grid;place-items:center;width:60px;height:60px;margin-bottom:24px;border-radius:16px;background:#EAF2FE;color:var(--brand-blue)}.sn-tile svg{width:30px;height:30px}.sn-tile i{position:absolute;right:-8px;top:-8px;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--brand-blue);color:#fff;font:800 12px/1 var(--font);font-style:normal;box-shadow:0 0 0 3px #fff}
.sn-row{display:flex;align-items:center;gap:14px;margin-bottom:24px}.sn-fr{display:grid;place-items:center;width:52px;height:52px;border-radius:14px;border:1px solid #E3E6EC;color:var(--brand-navy)}.sn-fr svg{width:28px;height:28px}.sn-row b{font:800 18px/1 var(--font);color:var(--brand-blue)}.sn-row i{flex:1;max-width:120px;height:1px;background:#E3E6EC}
.sn-fill{display:grid;place-items:center;width:56px;height:56px;margin-bottom:22px;border-radius:50%;background:var(--brand-blue);color:#fff;box-shadow:0 10px 20px -8px rgba(1,118,251,.55)}.sn-fill svg{width:28px;height:28px}.sn-t{margin-right:10px;color:var(--brand-blue)}
.vE .sc-tx{padding-left:64px}.vE .sn-dot{position:absolute;left:0;top:50%;display:grid;place-items:center;width:36px;height:36px;margin-top:-18px;border-radius:50%;background:#fff;border:1.5px solid var(--brand-blue);color:var(--brand-blue);font:800 14px/1 var(--font);z-index:2}
.vE .sc{position:relative}.vE .sc-tx::before{content:"";position:absolute;left:18px;top:-60px;bottom:-60px;width:1px;background:#E3E6EC}.vE .sc-row:first-child .sc-tx::before{top:50%}.vE .sc-row:last-child .sc-tx::before{bottom:50%}.vE .sc-ln{display:none}
@media(max-width:1300px){.sc-row{grid-template-columns:1.2fr 1fr;gap:56px}}
@media(max-width:900px){.sc-row{grid-template-columns:minmax(0,1fr);gap:28px}.sc-row .mock{min-width:0;max-width:100%}.sc-tx{order:-1;max-width:none}.sc-ln{display:none}#fl-ablauf .sc{gap:72px}.sc-tx h3{font-size:24px}.sn-big{font-size:44px}.vE .sc-tx{padding-left:52px}}
'''
for k,(name,desc) in V.items():
    rows=''.join(f'<div class="sc-row reveal">{MOCK[n]}<div class="sc-tx">{headv(k,n,ICO[n])}{title(k,n,t)}<p>{p}</p>{"<i class=sc-ln></i>" if n<5 else ""}</div></div>' for n,(t,p) in enumerate(TX))
    new=f'<section class="sec v{k}" id="fl-ablauf"><div class="wrap">{head}<div class="sc">{rows}</div></div></section>'
    banner=f'<div style="position:fixed;left:16px;bottom:16px;z-index:9999;max-width:440px;padding:14px 16px;border-radius:14px;background:#0E1A3A;color:#fff;font:600 13px/1.45 Figtree,system-ui,sans-serif"><b style="font-size:14px">Scout {k} · {name}</b><br>{desc}<div style="margin-top:8px;display:flex;flex-wrap:wrap;gap:6px">'+''.join(f'<a href="schritte-scout-{x.lower()}.html" style="padding:4px 9px;border-radius:8px;background:{"#0176FB" if x==k else "rgba(255,255,255,.12)"};color:#fff;text-decoration:none">{x}</a>' for x in V)+'</div></div>'
    h=s[:a]+new+s[b:]
    h=re.sub(r'<script src="themes/dp-linie.js[^"]*"></script>','',h)
    h=h.replace('</head>',f'<style>{CSS}</style></head>',1).replace('</body>',banner+'<script>addEventListener("load",()=>{document.querySelectorAll("#fl-ablauf .reveal").forEach(e=>e.classList.add("in"));setTimeout(()=>document.querySelector("#fl-ablauf").scrollIntoView(),60)})</script></body>',1)
    h=re.sub(r'<title>.*?</title>',f'<title>DeinPush – Schritte Scout {k}</title>',h)
    open(R+f'schritte-scout-{k.lower()}.html','w').write(h)
print(len(MOCK))
