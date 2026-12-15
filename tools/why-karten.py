# Zeichnet die Darum-Karten 1, 4, 5, 6 im UI-Stil von Karte 2 und 3
# (weißes Panel auf hellblauer Fläche, nah herangezoomt).
# Aufruf: python3 tools/why-karten.py  (im Repo-Ordner). Braucht playwright + Pillow.
import asyncio, base64, io, os, sys
from playwright.async_api import async_playwright
from PIL import Image

R = os.path.abspath(os.path.dirname(__file__) + '/..') + '/'
U = 'file://' + R

CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M7 7l10 10M17 7 7 17"/></svg>'
SP = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5c.5 4.6 2.4 6.6 7 7.1-4.6.5-6.5 2.5-7 7.1-.5-4.6-2.4-6.6-7-7.1 4.6-.5 6.5-2.5 7-7.1Z"/><path d="M19 14.5c.24 2.1 1.1 3 3.2 3.25-2.1.24-2.96 1.14-3.2 3.25-.24-2.1-1.1-3-3.2-3.25 2.1-.24 2.96-1.14 3.2-3.25Z" opacity=".55"/></svg>'
HEART = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.6a4.3 4.3 0 0 1 7.5 2.7c0 5.6-7.5 10.2-7.5 10.2Z"/></svg>'
EYE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="3"/></svg>'
UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l10.5-6.5Z"/></svg>'
LOGO = f'<img class="lg" src="{U}deinpush-logo.svg">'
def ic(n): return f'<img class="pi" src="{U}{n}-a.svg">'
def pic(n, c='av'): return f'<img class="{c}" src="{U}people/{n}.webp">'

CSS = f'''
@font-face{{font-family:F;src:url({U}figtree-500.woff2);font-weight:500}}
@font-face{{font-family:F;src:url({U}figtree-700.woff2);font-weight:700}}
@font-face{{font-family:F;src:url({U}figtree-800.woff2);font-weight:800}}
*{{box-sizing:border-box;margin:0}}
body{{width:800px;height:560px;overflow:hidden;background:#E9F2FF;font-family:F,sans-serif;color:#00053D;position:relative}}
.pn{{position:absolute;background:#fff;border-radius:22px;box-shadow:0 0 0 1px #E3EAF5,0 24px 48px -20px rgba(10,40,110,.22)}}
.hd{{display:flex;align-items:center;justify-content:space-between}}
.ttl{{font-weight:800;font-size:25px;letter-spacing:-.01em}}
.sub{{font-weight:500;font-size:16px;color:#7D849B;margin-top:5px}}
.pill{{display:inline-flex;align-items:center;gap:6px;padding:7px 13px;border-radius:99px;font-weight:800;font-size:15px}}
.pill svg{{width:15px;height:15px}}
.g{{background:#E6F6EC;color:#1DAC5C}} .b{{background:#EAF2FE;color:#0177FC}} .gr{{background:#F1F3F7;color:#6E7890}}
.pi{{width:18px;height:18px;border-radius:5px}}
.av{{width:54px;height:54px;border-radius:14px;object-fit:cover;flex:none}}
.st{{position:absolute;inset:0;transform:scale(1.14);transform-origin:50% 50%}}
.hr{{height:2px;background:#EEF1F6;margin:20px 0}}
'''

# 1 · Konkurrenz im Blick
C1 = '''
.p1{left:110px;top:58px;width:580px;padding:28px 30px 30px}
.tb{display:flex;gap:6px;padding:5px;border-radius:14px;background:#F1F4F9}
.tb span{padding:8px 13px;border-radius:10px;font-weight:700;font-size:15px;color:#7D849B}.tb .on{background:#fff;color:#0177FC;box-shadow:0 2px 6px rgba(10,40,110,.1)}
.rw{display:flex;align-items:center;gap:16px;padding:14px 16px;border-radius:18px}
.rw+.rw{margin-top:10px}.rw.top{background:#F3F8FF;box-shadow:inset 0 0 0 2px #CFE2FD}
.rw .tx{flex:1;min-width:0}.rw b{display:block;font-weight:800;font-size:19px}.rw small{display:flex;align-items:center;gap:7px;margin-top:5px;font-weight:500;font-size:15px;color:#7D849B}
.mt{display:flex;align-items:center;gap:6px;font-weight:800;font-size:17px;color:#00053D}.mt svg{width:17px;height:17px;color:#F2456B}
.rw:not(.top) .mt{color:#7D849B}.rw:not(.top) .mt svg{color:#C3C9D6}
.fade{opacity:.55}
.badge{position:absolute;right:-30px;bottom:-22px;display:flex;align-items:center;gap:8px;padding:12px 16px;border-radius:16px;background:#0177FC;color:#fff;font-weight:800;font-size:16px;box-shadow:0 16px 30px -12px rgba(1,119,252,.6)}
.badge svg{width:18px;height:18px}
'''
H1 = f'''<div class="pn p1">
<div class="hd"><div><div class="ttl">Deine Nische</div><div class="sub">Fitness · letzte 30 Tage</div></div>
<div class="tb"><span class="on">Top-Beiträge</span><span>Formate</span></div></div>
<div class="hr"></div>
<div class="rw top">{pic('lena')}<div class="tx"><b>@fitlab.berlin</b><small>{ic('instagram')}Reel · Morgenroutine</small></div><span class="mt">{HEART}12,4 Tsd.</span></div>
<div class="rw">{pic('jonas')}<div class="tx"><b>@studio.mira</b><small>{ic('tiktok')}Video · 3 Übungen</small></div><span class="mt">{HEART}8.200</span></div>
<div class="rw fade">{pic('mia')}<div class="tx"><b>@laufzeit</b><small>{ic('instagram')}Karussell · Plan</small></div><span class="mt">{HEART}5.100</span></div>
<div class="badge">{SP}Reels unter 30 Sek. laufen am besten</div>
</div>'''

# 4 · Content per KI
C4 = '''
.p4{left:90px;top:92px;width:620px;padding:26px 28px 28px}
.ki{display:inline-flex;align-items:center;gap:6px}.ki svg{width:16px;height:16px}
.bd{display:flex;gap:22px;margin-top:22px}
.ph{position:relative;flex:none;width:170px;height:226px;border-radius:18px;overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover}
.ph .pl{position:absolute;left:12px;top:12px;width:34px;height:34px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center;color:#00053D}.ph .pl svg{width:16px;height:16px;margin-left:2px}
.ph .dots{position:absolute;left:0;right:0;bottom:12px;display:flex;justify-content:center;gap:5px}.ph .dots i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.55)}.ph .dots i:first-child{background:#fff;width:18px;border-radius:4px}
.rt{flex:1;display:flex;flex-direction:column}
.lb{font-weight:700;font-size:14px;color:#7D849B;letter-spacing:.06em;text-transform:uppercase}
.cap{margin-top:9px;padding:14px 16px;border-radius:16px;background:#F5F7FB;font-weight:500;font-size:17px;line-height:1.45;color:#2A3150}
.cap i{display:inline-block;width:2.5px;height:19px;margin-left:2px;vertical-align:-3px;background:#0177FC;border-radius:2px}
.fm{display:flex;gap:8px;margin-top:16px}
.fm span{padding:9px 14px;border-radius:12px;font-weight:700;font-size:15px;background:#F1F4F9;color:#6E7890}.fm .on{background:#00053D;color:#fff}
.go{margin-top:14px;display:flex;align-items:center;justify-content:center;gap:9px;height:52px;border-radius:14px;background:#0177FC;color:#fff;font-weight:800;font-size:18px;box-shadow:0 12px 24px -12px rgba(1,119,252,.7)}.go svg{width:20px;height:20px}
'''
H4 = f'''<div class="pn p4">
<div class="hd"><div><div class="ttl">Neuer Beitrag</div><div class="sub">aus deiner Idee „Café-Test“</div></div><span class="pill b ki">{SP}KI-Entwurf</span></div>
<div class="bd"><div class="ph">{pic('luca','')}<span class="pl">{PLAY}</span><span class="dots"><i></i><i></i><i></i><i></i></span></div>
<div class="rt"><div class="lb">Text</div><div class="cap">3 Cafés, 1 Nachmittag: Welches hat den besten Flat White? ☕ Meine Wertung im Video<i></i></div>
<div class="fm"><span>Reel</span><span class="on">Diashow</span><span>Story</span></div>
<div class="go">{SP}Entwurf erstellen</div></div></div>
</div>'''

# 5 · Klare Auswertungen
C5 = '''
.p5{left:90px;top:68px;width:620px;padding:28px 30px 26px}
.kp{display:flex;align-items:flex-end;gap:14px;margin-top:18px}
.kp b{font-weight:800;font-size:46px;letter-spacing:-.02em;line-height:1}
.kp .pill{margin-bottom:6px}
.ch{position:relative;margin-top:18px;height:200px}
.ch svg.c{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.tip{position:absolute;left:373px;top:-22px;transform:translateX(-50%);display:flex;align-items:center;gap:10px;padding:8px 12px 8px 8px;border-radius:14px;background:#00053D;color:#fff;box-shadow:0 14px 26px -12px rgba(0,5,61,.6);white-space:nowrap}
.tip img{width:36px;height:36px;border-radius:10px;object-fit:cover}.tip b{display:block;font-weight:800;font-size:15px}.tip small{display:block;font-weight:500;font-size:13px;color:#A9B3CC;margin-top:2px}
.ax{display:flex;justify-content:space-between;margin:10px -8px 0;font-weight:700;font-size:14px;color:#9AA2B6}.ax .on{color:#0177FC}
'''
pts = [(0,150),(93,132),(186,140),(279,104),(372,112),(398,70),(465,58),(560,40)]
def path(p):
    d = f'M{p[0][0]},{p[0][1]}'
    for (x0,y0),(x1,y1) in zip(p,p[1:]):
        cx = (x0+x1)/2; d += f' C{cx},{y0} {cx},{y1} {x1},{y1}'
    return d
P = [(0,150),(93,128),(186,138),(280,100),(373,62),(467,74),(560,36)]
D = path(P)
H5 = f'''<div class="pn p5">
<div class="hd"><div><div class="ttl">Interaktionen</div><div class="sub">Letzte 7 Tage · alle Kanäle</div></div><div style="display:flex;gap:6px">{ic('instagram')}{ic('tiktok')}{ic('youtube')}</div></div>
<div class="kp"><b>4.820</b><span class="pill g">{UP}24 % zur Vorwoche</span></div>
<div class="ch"><svg class="c" viewBox="0 0 560 200" preserveAspectRatio="none">
<defs><linearGradient id="a" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0177FC" stop-opacity=".22"/><stop offset="1" stop-color="#0177FC" stop-opacity="0"/></linearGradient></defs>
<g stroke="#EEF1F6" stroke-width="2"><path d="M0 50H560M0 110H560M0 170H560"/></g>
<path d="{D} L560,200 L0,200Z" fill="url(#a)"/>
<path d="{D}" fill="none" stroke="#0177FC" stroke-width="4.5" stroke-linecap="round"/>
<path d="M373 62V200" stroke="#0177FC" stroke-width="2" stroke-dasharray="4 5" opacity=".5"/>
<circle cx="373" cy="62" r="11" fill="#0177FC" opacity=".18"/><circle cx="373" cy="62" r="6.5" fill="#fff" stroke="#0177FC" stroke-width="4"/>
</svg><div class="tip">{pic('anna','')}<div><b>Reel · Café-Test</b><small>dein stärkster Beitrag</small></div></div></div>
<div class="ax"><span>Mo</span><span>Di</span><span>Mi</span><span>Do</span><span class="on">Fr</span><span>Sa</span><span>So</span></div>
</div>'''

# 6 · Spart Zeit und Geld
C6 = '''
.p6{left:120px;top:50px;width:560px;padding:26px 28px 28px}
.ol{margin-top:12px}
.it{display:flex;align-items:center;gap:14px;padding:8px 4px}
.it+.it{border-top:2px dashed #EEF1F6}
.it .ico{width:40px;height:40px;border-radius:12px;background:#F1F4F9;display:grid;place-items:center;color:#A3ABBC;flex:none}.it .ico svg{width:20px;height:20px}
.it b{flex:1;font-weight:700;font-size:18px;color:#8A92A8;text-decoration:line-through;text-decoration-color:#C3C9D6;text-decoration-thickness:2px}
.it .x{width:26px;height:26px;border-radius:50%;background:#FDECEF;color:#F2456B;display:grid;place-items:center}.it .x svg{width:13px;height:13px}
.nw{display:flex;align-items:center;gap:16px;margin-top:14px;padding:16px 18px;border-radius:18px;background:#F3F8FF;box-shadow:inset 0 0 0 2px #0177FC}
.nw .lg{height:34px;width:auto}
.nw small{display:block;font-weight:500;font-size:15px;color:#5D6680;margin-top:3px}
.nw .tx{flex:1}.nw .tx b{font-weight:800;font-size:19px}
.nw .ok{width:36px;height:36px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center}.nw .ok svg{width:18px;height:18px}
'''
def it(icon, t): return f'<div class="it"><span class="ico">{icon}</span><b>{t}</b><span class="x">{X}</span></div>'
I_CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'
I_BAR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 20v-6M12 20V5M18 20v-9"/></svg>'
I_PEN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 5.5l4 4L9 19H5v-4Z"/></svg>'
I_TAB = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M3.5 15h17M10 4.5v15"/></svg>'
I_USR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="8" r="3.8"/><path d="M4.5 20c1.3-3.6 4.1-5.5 7.5-5.5s6.2 1.9 7.5 5.5"/></svg>'
H6 = f'''<div class="pn p6">
<div class="hd"><div><div class="ttl">Dein Werkzeugkasten</div><div class="sub">vorher und mit DeinPush</div></div></div>
<div class="ol">{it(I_CAL,'Planungs-Tool')}{it(I_BAR,'Analyse-Tool')}{it(I_PEN,'Design- und Text-App')}{it(I_USR,'Freelancer für Content')}</div>
<div class="nw">{LOGO}<div class="tx"><small>Alles an einem Ort, ein Konto</small></div><span class="ok">{CK}</span></div>
</div>'''

CARDS = {1: (C1, H1), 4: (C4, H4), 5: (C5, H5), 6: (C6, H6)}

async def main(only):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 800, 'height': 560}, device_scale_factor=2)
        for n, (c, h) in CARDS.items():
            if only and n not in only: continue
            tmp = R + '.why-tmp.html'; open(tmp, 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}{c}</style></head><body><div class="st">{h}</div></body></html>')
            await pg.goto('file://' + tmp)
            await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            png = await pg.screenshot()
            os.makedirs('/home/claude/ill', exist_ok=True)
            open(f'/home/claude/ill/new{n}.png', 'wb').write(png)
            buf = io.BytesIO(); Image.open(io.BytesIO(png)).convert('RGB').save(buf, 'WEBP', quality=88, method=6)
            b64 = base64.b64encode(buf.getvalue()).decode()
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 800 560"><image width="800" height="560" preserveAspectRatio="xMidYMid slice" href="data:image/webp;base64,{b64}"/></svg>'
            open(R + f'dp-why/why-{n}.svg', 'w').write(svg)
            print('why', n, len(svg) // 1024, 'KB')
        os.remove(R + '.why-tmp.html')
        await b.close()

asyncio.run(main([int(a) for a in sys.argv[1:]]))
