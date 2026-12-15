# Darum-Karten als echtes HTML (scharf auf jedem Bildschirm).
# Maße sind auf eine 800 × 560 große Fläche geschrieben (px) und werden beim
# Erzeugen in em umgerechnet: 1em = 1/50 der Kartenbreite (Container-Einheit).

import os, re

def em(s):
    return re.sub(r'(-?\d*\.?\d+)px', lambda m: f'{float(m.group(1)) / 16:.4g}em', s)

# ---------- Symbole ----------
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
XX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M7 7l10 10M17 7 7 17"/></svg>'
SP = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5c.5 4.6 2.4 6.6 7 7.1-4.6.5-6.5 2.5-7 7.1-.5-4.6-2.4-6.6-7-7.1 4.6-.5 6.5-2.5 7-7.1Z"/><path d="M19 14.5c.24 2.1 1.1 3 3.2 3.25-2.1.24-2.96 1.14-3.2 3.25-.24-2.1-1.1-3-3.2-3.25 2.1-.24 2.96-1.14 3.2-3.25Z" opacity=".55"/></svg>'
HEART = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.6a4.3 4.3 0 0 1 7.5 2.7c0 5.6-7.5 10.2-7.5 10.2Z"/></svg>'
UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'
LOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
RELOAD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M19.5 4.5v4h-4"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l10.5-6.5Z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'
I_BAR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 20v-6M12 20V5M18 20v-9"/></svg>'
I_PEN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 5.5l4 4L9 19H5v-4Z"/></svg>'
I_TAB = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M3.5 15h17M10 4.5v15"/></svg>'
I_USR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="8" r="3.8"/><path d="M4.5 20c1.3-3.6 4.1-5.5 7.5-5.5s6.2 1.9 7.5 5.5"/></svg>'
I_TXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M5 6h14M5 11h14M5 16h9"/></svg>'

def pi(n): return f'<img class="pi" src="{n}-a.svg" alt="">'
def ph(n, c=''): return f'<img class="{c}" src="people/{n}.webp" alt="">'

# ---------- Grundstil ----------
BASE = '''
.wa{position:relative;container-type:inline-size;background:#E9F2FF!important;padding:0!important;display:block!important}
.wa>.s{position:absolute;inset:0;font-size:calc(100cqw / 50);font-family:var(--font);color:#00053D;text-align:left;line-height:1.2;overflow:hidden}
.wa .s *{box-sizing:border-box;line-height:inherit;letter-spacing:inherit}
.wa .s p{margin:0}
.wa .s b{font-weight:inherit}
.wa .s img{display:block;max-width:none}
.wa .s svg{display:block}
.wa .p{position:absolute;background:#fff;border-radius:28px;box-shadow:0 0 0 2px #E1E8F4,0 30px 60px -28px rgba(10,40,110,.30)}
.wa .hd{display:flex;align-items:center;justify-content:space-between;gap:16px}
.wa .t{display:block;font-weight:800;font-size:34px;letter-spacing:-.01em;line-height:1.1;white-space:nowrap}
.wa .st{display:block;margin-top:6px;font-weight:500;font-size:23px;color:#7D849B}
.wa .pl{display:inline-flex;align-items:center;gap:7px;padding:9px 15px;border-radius:99px;font-weight:800;font-size:21px;white-space:nowrap;line-height:1}
.wa .pl svg{width:20px;height:20px}
.wa .g{background:#E6F6EC;color:#16A34A}.wa .b{background:#EAF2FE;color:#0177FC}.wa .gr{background:#F1F3F7;color:#6E7890}.wa .bf{background:#0177FC;color:#fff}
.wa .pi{width:30px;height:30px;border-radius:8px}
.wa .hr{height:2px;background:#EEF1F6}
.wa .btn{display:flex;align-items:center;justify-content:center;gap:12px;height:76px;border-radius:20px;background:#0177FC;color:#fff;font-weight:800;font-size:27px;box-shadow:none}
.wa .btn svg{width:26px;height:26px}
'''

# ---------- A · Planung ohne Chaos ----------
A_CSS = '''
.a1{left:56px;top:50%;transform:translateY(-50%) scale(.9);transform-origin:50% 50%;width:688px;padding:28px 34px 28px}
.a1 .seg{display:flex;gap:4px;padding:6px;border-radius:18px;background:#F1F4F9}
.a1 .seg span{width:58px;height:46px;display:grid;place-items:center;border-radius:13px;font-weight:700;font-size:21px;color:#8A92A8}
.a1 .seg .on{background:#fff;color:#0177FC;box-shadow:0 3px 8px rgba(10,40,110,.12)}
.a1 .hr{margin:20px 0 18px}
.a1 .dy{display:grid;grid-template-columns:76px minmax(0,1fr);gap:16px}
.a1 .dl small{display:block;font-weight:800;font-size:20px;letter-spacing:.06em;color:#0177FC}
.a1 .dl b{display:block;margin-top:4px;font-weight:800;font-size:44px;line-height:1}
.a1 .dy.fd .dl small,.a1 .dy.fd .dl b{color:#9AA2B6}
.a1 .ev{position:relative;display:flex;align-items:center;gap:16px;padding:13px 18px 13px 28px;border-radius:22px;background:#F6F8FC}
.a1 .ev+.ev,.a1 .nw+.ev{margin-top:12px}
.a1 .ev::before{content:"";position:absolute;left:11px;top:14px;bottom:14px;width:6px;border-radius:4px;background:#C9D3E5}
.a1 .ev .ic{flex:none;width:52px;height:52px;border-radius:16px;background:#fff;display:grid;place-items:center;box-shadow:0 0 0 2px #EAEEF5}
.a1 .ev .ic img{width:32px;height:32px}
.a1 .ev .ic img[src*="tiktok"]{width:40px;height:40px}
.a1 .ev .ic img[src*="youtube"]{width:42px;height:42px}
.a1 .ev .tx{flex:1;min-width:0}
.a1 .ev b{display:block;font-weight:800;font-size:25px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.a1 .ev em{display:block;margin-top:6px;font-style:normal;font-weight:600;font-size:21px;color:#7D849B}
.a1 .ev.dn b{color:#7D849B}.a1 .ev.dn::before{background:#9FD9B6}
.a1 .ev.on{background:#EAF2FE;box-shadow:inset 0 0 0 2px #C6DCFD}.a1 .ev.on::before{background:#0177FC}.a1 .ev.on b{color:#0B4FB8}
.a1 .nw{display:flex;align-items:center;gap:0;margin:10px 0 0}
.a1 .nw i{width:20px;height:20px;border-radius:50%;background:#0177FC;box-shadow:0 0 0 7px rgba(1,119,252,.18)}
.a1 .nw u{flex:1;height:4px;background:#0177FC;border-radius:3px}
.a1 .nw span{padding:7px 12px;border-radius:10px;background:#0177FC;color:#fff;font-weight:800;font-size:19px}
.a1 .dy.fd{margin-top:16px;padding-top:16px;border-top:2px solid #EEF1F6;opacity:.8}
'''
A_HTML = f'''<div class="p a1"><div class="hd"><span class="t">Diese Woche</span><div class="seg"><span>Mi</span><span class="on">Do</span><span>Fr</span><span>Sa</span></div></div><div class="hr"></div>
<div class="dy"><div class="dl"><small>DO</small><b>14</b></div><div>
<div class="ev dn"><span class="ic"><img src="instagram-a.svg" alt=""></span><span class="tx"><b>Reel · Workout</b><em>16:00</em></span><span class="pl g">{CK}Gepostet</span></div>
<div class="nw"><i></i><u></u><span>17:42</span></div>
<div class="ev on"><span class="ic"><img src="instagram-a.svg" alt=""></span><span class="tx"><b>Karussell · Café-Test</b><em>19:30</em></span><span class="pl bf">Geplant</span></div>
</div></div>
<div class="dy fd"><div class="dl"><small>FR</small><b>15</b></div><div><div class="ev"><span class="ic"><img src="youtube-a.svg" alt=""></span><span class="tx"><b>Short · 3 Tipps</b><em>12:00</em></span><span class="pl gr">Entwurf</span></div></div></div>
</div>'''

# ---------- B · Klare Auswertungen ----------
def curve(P):
    d = f'M{P[0][0]},{P[0][1]}'
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        c = (x0 + x1) / 2
        d += f' C{c},{y0} {c},{y1} {x1},{y1}'
    return d
PTS = [(0, 170), (103, 146), (206, 154), (310, 112), (413, 64), (516, 82), (620, 38)]
D_ = curve(PTS)
CHART = f'''<svg class="cv" viewBox="0 0 620 210" preserveAspectRatio="none"><defs><linearGradient id="gA" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0177FC" stop-opacity=".24"/><stop offset="1" stop-color="#0177FC" stop-opacity="0"/></linearGradient></defs>
<path d="M0 60H620M0 135H620" stroke="#EEF1F6" stroke-width="2"/><path d="{D_} L620,210 L0,210Z" fill="url(#gA)"/><path d="{D_}" fill="none" stroke="#0177FC" stroke-width="6" stroke-linecap="round"/>
<path d="M413 64V210" stroke="#0177FC" stroke-width="2.5" stroke-dasharray="5 7" opacity=".45"/></svg><i class="dot"></i>'''
B_CSS = '''
.b1{left:56px;top:48px;width:688px;height:560px;padding:32px 36px}
.b1 .dd{display:flex;align-items:center;gap:10px;height:58px;padding:0 14px 0 12px;border-radius:16px;background:#fff;box-shadow:inset 0 0 0 2px #E1E7F1,0 6px 14px -8px rgba(10,40,110,.25);font-weight:800;font-size:23px}
.b1 .dd .pi{width:32px;height:32px}.b1 .dd>svg{width:22px;height:22px;color:#7D849B}
.b1 .dd.ic{padding:0 12px}
.b1 .kp{display:flex;align-items:center;gap:18px;margin-top:24px}
.b1 .kp b{font-weight:800;font-size:72px;letter-spacing:-.03em;line-height:1}
.b1 .ch{position:relative;margin:26px -6px 0;height:210px}
.b1 .cv{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.b1 .dot{position:absolute;left:calc(413 / 620 * 100%);top:calc(64 / 210 * 100%);width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;background:#fff;border:7px solid #0177FC;box-shadow:0 0 0 10px rgba(1,119,252,.16)}
.b1 .tip{position:absolute;left:calc(413 / 620 * 100%);top:calc(64 / 210 * 100% + 34px);transform:translateX(-62%);display:flex;align-items:center;gap:12px;padding:10px 16px 10px 10px;border-radius:18px;background:#00053D;color:#fff;white-space:nowrap;box-shadow:0 16px 30px -14px rgba(0,5,61,.6)}
.b1 .tip img{width:46px;height:46px;border-radius:12px;object-fit:cover}
.b1 .tip b{display:block;font-weight:800;font-size:21px}.b1 .tip small{display:block;margin-top:3px;font-weight:600;font-size:18px;color:#AEB7CF}
.b1 .ax{display:flex;justify-content:space-between;margin:20px -10px 0;font-weight:700;font-size:20px;color:#9AA2B6}.b1 .ax .on{color:#0177FC}
.b1 .mn{position:absolute;right:36px;top:104px;z-index:2;width:300px;padding:10px;border-radius:20px;background:#fff;box-shadow:0 0 0 2px #E1E7F1,0 26px 44px -18px rgba(10,40,110,.38)}
.b1 .mn span{display:flex;align-items:center;gap:14px;padding:12px 14px;border-radius:13px;font-weight:700;font-size:23px}
.b1 .mn span.on{background:#EAF2FE;color:#0B4FB8}.b1 .mn span.on svg{margin-left:auto;width:22px;height:22px;color:#0177FC}
.b1 .dd.op{box-shadow:inset 0 0 0 2.5px #0177FC,0 0 0 6px rgba(1,119,252,.14)}.b1 .dd.op>svg{transform:rotate(180deg);color:#0177FC}
.b1 .ttl2{display:flex;align-items:center;gap:12px;margin-top:8px;font-weight:600;font-size:22px;color:#7D849B}
.b1 .ttl2 .dd{height:48px;font-size:21px;padding:0 12px 0 10px;border-radius:13px}.b1 .ttl2 .dd .pi{width:26px;height:26px}
'''
def b1(sel='pill', title=True):
    dd = {
        'pill': f'<span class="dd">{pi("instagram")}Instagram{CHEV}</span>',
        'icon': f'<span class="dd ic">{pi("instagram")}{CHEV}</span>',
        'open': f'<span class="dd op">{pi("instagram")}Instagram{CHEV}</span>',
        'inline': '',
    }[sel]
    head = (f'<div class="hd"><div><span class="t">Interaktionen</span><span class="st">Letzte 7 Tage</span></div>{dd}</div>' if sel != 'inline'
            else f'<div><span class="t">Interaktionen</span><div class="ttl2">auf <span class="dd">{pi("instagram")}Instagram{CHEV}</span> · letzte 7 Tage</div></div>')
    menu = (f'<div class="mn"><span class="on">{pi("instagram")}Instagram{CK}</span><span>{pi("tiktok")}TikTok</span><span>{pi("youtube")}YouTube</span><span>{pi("facebook")}Facebook</span></div>' if sel == 'open' else '')
    return f'''<div class="p b1">{head}{menu}
<div class="kp"><b>4.820</b><span class="pl g">{UP}24 %</span></div>
<div class="ch">{CHART}<div class="tip">{ph("sophie")}<div><b>Karussell · Café-Test</b><small>dein stärkster Beitrag</small></div></div></div>
<div class="ax"><span>Mo</span><span>Di</span><span>Mi</span><span>Do</span><span class="on">Fr</span><span>Sa</span><span>So</span></div></div>'''

# ---------- C · Sichere Anbindung ----------
C_CSS = '''
.c1{left:44px;top:28px;width:712px;height:560px;padding:0 18px 18px;border-radius:30px}
.c1 .bar{display:grid;grid-template-columns:90px 1fr 90px;align-items:center;height:70px}
.c1 .bar .dt{display:flex;gap:10px}.c1 .bar .dt i{width:16px;height:16px;border-radius:50%;background:#E1E6EF}
.c1 .url{justify-self:center;display:flex;align-items:center;gap:10px;height:40px;padding:0 16px;border-radius:12px;background:#F3F5F9;font-weight:700;font-size:21px}
.c1 .url .lk{width:20px;height:20px;color:#16A34A}.c1 .url .rl{width:20px;height:20px;color:#9AA2B6;margin-left:6px}
.c1 .in{height:480px;border-radius:20px;background:linear-gradient(180deg,#EDF3FD,#E4ECFA);display:flex;justify-content:center;padding-top:24px}
.c1 .md{width:480px;height:max-content;padding:28px 34px 24px;border-radius:26px;background:#fff;box-shadow:0 0 0 2px #E1E8F4,0 26px 50px -26px rgba(10,40,110,.35);text-align:center}
.c1 .md .lg{height:44px;width:auto;margin:0 auto}
.c1 .md p{margin:12px 0 20px;font-weight:600;font-size:22px;color:#7D849B}
.c1 .ob{display:flex;align-items:center;justify-content:center;gap:12px;height:62px;border-radius:18px;color:#fff;font-weight:800;font-size:24px}
.c1 .ob+.ob{margin-top:12px}
.c1 .ob svg{width:28px;height:28px}
.c1 .ob.ig{background:linear-gradient(90deg,#F9A23A,#EE4B66 45%,#9A40D8)}.c1 .ob.tt{background:#0E0F14}
.c1 .ob img{width:26px;height:26px;filter:brightness(0) invert(1)}
.c1 .sc{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:16px;font-weight:700;font-size:20px;color:#16A34A}.c1 .sc svg{width:20px;height:20px}
'''
IGW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor" stroke="none"/></svg>'
TTW = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 3c.4 2.2 1.8 3.6 4 3.9v3.2c-1.5.1-2.8-.3-4-1.1v6.3c0 3.6-2.8 5.7-5.8 5.7-3.3 0-5.6-2.6-5.6-5.6 0-3.4 3-6 6.6-5.5v3.3c-1.6-.4-3.3.6-3.3 2.3 0 1.3 1 2.3 2.3 2.3 1.4 0 2.4-1 2.4-2.6V3Z"/></svg>'
C_HTML = f'''<div class="p c1"><div class="bar"><span class="dt"><i></i><i></i><i></i></span><span class="url"><span class="lk">{LOCK}</span>deinpush.de<span class="rl">{RELOAD}</span></span><span></span></div>
<div class="in"><div class="md"><img class="lg" src="deinpush-logo.svg" alt=""><p>Mit deinem Konto verbinden</p>
<div class="ob ig">{IGW}Mit Instagram fortfahren</div><div class="ob tt">{TTW}Mit TikTok fortfahren</div>
<div class="sc">{LOCK}Anmeldung direkt bei der Plattform</div></div></div></div>'''

# ---------- D · Konkurrenz im Blick ----------
D_CSS = '''
.d1{left:64px;top:50px;width:672px;height:560px;padding:32px 34px}
.d1 .rw{display:flex;align-items:center;gap:20px;padding:18px 20px;border-radius:22px}
.d1 .hr{margin:24px 0 14px}
.d1 .rw+.rw{margin-top:8px}
.d1 .rw img.av{width:76px;height:76px;border-radius:18px;object-fit:cover;flex:none}
.d1 .rw .tx{flex:1;min-width:0}.d1 .rw b{display:block;font-weight:800;font-size:27px}
.d1 .rw small{display:flex;align-items:center;gap:9px;margin-top:7px;font-weight:600;font-size:21px;color:#7D849B}.d1 .rw small .pi{width:26px;height:26px}
.d1 .mt{display:flex;align-items:center;gap:8px;font-weight:800;font-size:25px}.d1 .mt svg{width:24px;height:24px;color:#F2456B}
.d1 .rw.top{background:#F3F8FF;box-shadow:inset 0 0 0 2.5px #BFD7FC}
.d1 .rw.lo .mt{color:#8A92A8}.d1 .rw.lo .mt svg{color:#C9CFDB}
.d1 .ins{position:relative;margin:16px -6px 0 auto;width:max-content;display:flex;align-items:center;gap:12px;padding:18px 22px;border-radius:22px;background:#0177FC;color:#fff;font-weight:800;font-size:23px;box-shadow:0 22px 40px -16px rgba(1,119,252,.7)}.d1 .ins svg{width:26px;height:26px}

.d2{left:64px;top:50px;width:672px;height:560px;padding:30px 34px}
.d2 .pr{display:flex;align-items:center;gap:16px}.d2 .pr img{width:64px;height:64px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px #fff,0 0 0 6px #E1E8F4}
.d2 .pr .tx{flex:1}.d2 .pr b{display:block;font-weight:800;font-size:28px}.d2 .pr small{display:block;margin-top:5px;font-weight:600;font-size:20px;color:#7D849B}
.d2 .gd{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:26px}
.d2 .th{position:relative;height:300px;border-radius:20px;overflow:hidden}
.d2 .th img{width:100%;height:100%;object-fit:cover}
.d2 .th::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,rgba(0,5,40,.55))}
.d2 .th span{position:absolute;left:14px;bottom:14px;z-index:1;display:flex;align-items:center;gap:6px;color:#fff;font-weight:800;font-size:21px}.d2 .th span svg{width:20px;height:20px}
.d2 .th.lo{opacity:.55}
.d2 .th.top{box-shadow:0 0 0 5px #0177FC}
.d2 .th.top em{position:absolute;left:14px;top:14px;z-index:1;padding:8px 12px;border-radius:11px;background:#0177FC;color:#fff;font-style:normal;font-weight:800;font-size:19px}
.d2 .rm{position:absolute;right:30px;bottom:38px;display:flex;align-items:center;gap:10px;padding:16px 22px;border-radius:18px;background:#00053D;color:#fff;font-weight:800;font-size:22px;box-shadow:0 18px 34px -14px rgba(0,5,61,.6)}.d2 .rm svg{width:24px;height:24px}

.d3{left:64px;top:40px;width:672px;height:560px;padding:32px 34px}
.d3 .hr{margin:20px 0 4px}
.d3 .tr{display:flex;align-items:center;gap:16px;padding:15px 4px}
.d3 .tr+.tr{border-top:2px dashed #EEF1F6}
.d3 .tr i{flex:none;width:52px;height:52px;border-radius:15px;display:grid;place-items:center;background:#F1F4F9;font-style:normal;font-weight:800;font-size:24px;color:#7D849B}
.d3 .tr.top i{background:#0177FC;color:#fff}
.d3 .tr .tx{flex:1;min-width:0}.d3 .tr b{display:block;font-weight:800;font-size:26px;white-space:nowrap}.d3 .tr small{display:block;margin-top:6px;font-weight:600;font-size:20px;color:#7D849B}
.d3 .tr svg.sk{width:90px;height:40px;flex:none}
.d3 .tr .pl{min-width:108px;justify-content:center}
'''
D1_HTML = f'''<div class="p d1"><div class="hd"><div><span class="t">Deine Nische</span><span class="st">Fitness · letzte 30 Tage</span></div><span class="pl b">{SP}KI-Analyse</span></div><div class="hr"></div>
<div class="rw top">{ph("lena","av")}<span class="tx"><b>@fitlab.berlin</b><small>{pi("instagram")}Reel · Morgenroutine</small></span><span class="mt">{HEART}12,4 Tsd.</span></div>
<div class="rw">{ph("jonas","av")}<span class="tx"><b>@studio.mira</b><small>{pi("tiktok")}Video · 3 Übungen</small></span><span class="mt">{HEART}8.200</span></div>
<div class="ins">{SP}Kurze Reels laufen am besten</div></div>'''
D2_HTML = f'''<div class="p d2"><div class="pr">{ph("lena")}<span class="tx"><b>@fitlab.berlin</b><small>24 Beiträge ausgewertet</small></span><span class="pl b">{SP}KI</span></div>
<div class="gd"><div class="th lo">{ph("sophie")}<span>{HEART}3.100</span></div><div class="th top">{ph("lena")}<em>Top-Beitrag</em><span>{HEART}12,4 Tsd.</span></div><div class="th lo">{ph("anna")}<span>{HEART}2.700</span></div></div>
<div class="rm">{SP}Eigene Version erstellen</div></div>'''
def spark(pts, c='#0177FC'):
    return f'<svg class="sk" viewBox="0 0 110 44"><path d="{curve(pts)}" fill="none" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/></svg>'
D3_HTML = f'''<div class="p d3"><div class="hd"><div><span class="t">Gerade gefragt</span><span class="st">in deiner Nische · Fitness</span></div><span class="pl b">{SP}Trends</span></div><div class="hr"></div>
<div class="tr top"><i>1</i><span class="tx"><b>Morgenroutine</b><small>Reels unter 30 Sek.</small></span>{spark([(4,38),(30,32),(56,30),(80,16),(106,6)])}<span class="pl g">{UP}38 %</span></div>
<div class="tr"><i>2</i><span class="tx"><b>Übungen zu Hause</b><small>Karussell mit Tipps</small></span>{spark([(4,34),(30,30),(56,24),(80,22),(106,14)])}<span class="pl g">{UP}24 %</span></div>
<div class="tr"><i>3</i><span class="tx"><b>Mein Essen am Tag</b><small>Story-Serie</small></span>{spark([(4,30),(30,28),(56,26),(80,24),(106,20)],"#9AB9EC")}<span class="pl gr">{UP}12 %</span></div></div>'''

# ---------- E · Content per KI ----------
E_CSS = '''
.e1{left:48px;top:40px;width:704px;height:560px;padding:30px 32px}
.e1 .bd{display:flex;gap:26px;margin-top:20px}
.e1 .im{position:relative;flex:none;width:220px;height:300px;border-radius:22px;overflow:hidden}
.e1 .im img{width:100%;height:100%;object-fit:cover}
.e1 .im .pb{position:absolute;left:14px;top:14px;width:46px;height:46px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center}.e1 .im .pb svg{width:20px;height:20px;margin-left:3px}
.e1 .im .ds{position:absolute;left:0;right:0;bottom:16px;display:flex;justify-content:center;gap:7px}.e1 .im .ds i{width:10px;height:10px;border-radius:5px;background:rgba(255,255,255,.55)}.e1 .im .ds i:first-child{width:26px;background:#fff}
.e1 .rt{flex:1;display:flex;flex-direction:column;min-width:0}
.e1 .lb{font-weight:800;font-size:19px;letter-spacing:.08em;color:#9AA2B6}
.e1 .cap{margin-top:10px;padding:18px 20px;border-radius:20px;background:#F5F7FB;font-weight:600;font-size:23px;line-height:1.42;color:#2A3150}
.e1 .cap i{display:inline-block;width:3px;height:26px;margin-left:3px;vertical-align:-4px;background:#0177FC;border-radius:2px}
.e1 .fm{display:flex;gap:10px;margin-top:14px}
.e1 .fm span{padding:12px 18px;border-radius:14px;background:#F1F4F9;color:#6E7890;font-weight:800;font-size:21px}.e1 .fm .on{background:#00053D;color:#fff}
.e1 .btn{margin-top:16px;height:68px}

.e2{left:70px;top:46px;width:300px;height:600px;padding:14px;border-radius:44px;background:#00053D;box-shadow:0 34px 60px -24px rgba(0,5,61,.55)}
.e2 .sc{position:relative;height:100%;border-radius:32px;overflow:hidden}
.e2 .sc img{width:100%;height:100%;object-fit:cover}
.e2 .sc::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,5,40,.05) 40%,rgba(0,5,40,.7))}
.e2 .ov{position:absolute;left:22px;right:22px;bottom:96px;z-index:1;color:#fff;font-weight:800;font-size:30px;line-height:1.15}
.e2 .ds{position:absolute;left:22px;top:22px;right:22px;z-index:1;display:flex;gap:6px}.e2 .ds i{flex:1;height:6px;border-radius:4px;background:rgba(255,255,255,.45)}.e2 .ds i.on{background:#fff}
.e2b{left:400px;top:92px;width:350px;padding:26px 28px}
.e2b .t{font-size:28px}
.e2b .ck{margin-top:18px}
.e2b .ck span{display:flex;align-items:center;gap:14px;padding:12px 0;font-weight:700;font-size:23px}
.e2b .ck span+span{border-top:2px solid #F0F2F7}
.e2b .ck i{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:#0177FC;color:#fff}.e2b .ck i svg{width:18px;height:18px}
.e2b .ck .w i{background:#EAF2FE}.e2b .ck .w i::after{content:"";width:16px;height:16px;border-radius:50%;border:3.5px solid #0177FC;border-right-color:transparent}
.e2b .ck .w{color:#0B4FB8}
.e2b .btn{margin-top:20px;height:66px;font-size:24px}
.e2c{left:400px;top:432px;padding:16px 20px;display:flex;align-items:center;gap:12px;font-weight:800;font-size:22px}.e2c svg{width:26px;height:26px;color:#0177FC}

.e3{left:48px;top:40px;width:704px;height:560px;padding:30px 32px}
.e3 .ip{display:flex;align-items:center;gap:16px;height:76px;padding:0 10px 0 24px;border-radius:22px;background:#F5F7FB;box-shadow:inset 0 0 0 2px #E4E9F2}
.e3 .ip span{flex:1;font-weight:600;font-size:23px;color:#2A3150}.e3 .ip span em{font-style:normal;color:#9AA2B6}
.e3 .ip i{width:60px;height:60px;border-radius:17px;background:#0177FC;color:#fff;display:grid;place-items:center}.e3 .ip i svg{width:28px;height:28px}
.e3 .lb{display:flex;align-items:center;justify-content:space-between;margin:20px 0 12px;font-weight:800;font-size:22px}
.e3 .gd{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.e3 .cd{border-radius:22px;background:#fff;box-shadow:0 0 0 2px #E8ECF4;padding:10px}
.e3 .cd .im{position:relative;height:190px;border-radius:15px;overflow:hidden}.e3 .cd .im img{width:100%;height:100%;object-fit:cover}
.e3 .cd .im u{position:absolute;right:10px;top:10px;width:38px;height:38px;border-radius:50%;background:#16A34A;color:#fff;display:grid;place-items:center;text-decoration:none}.e3 .cd .im u svg{width:20px;height:20px}
.e3 .cd b{display:block;margin:12px 6px 4px;font-weight:800;font-size:23px}
.e3 .cd.on{box-shadow:0 0 0 4px #0177FC}
'''
E1_HTML = f'''<div class="p e1"><div class="hd"><div><span class="t">Neuer Beitrag</span><span class="st">aus deiner Idee „Café-Test“</span></div><span class="pl b">{SP}KI-Entwurf</span></div>
<div class="bd"><div class="im">{ph("luca")}<span class="pb">{PLAY}</span><span class="ds"><i></i><i></i><i></i><i></i></span></div>
<div class="rt"><span class="lb">TEXT</span><div class="cap">Wo gibt’s den besten Flat White? ☕<i></i></div>
<div class="fm"><span>Reel</span><span class="on">Diashow</span><span>Story</span></div><div class="btn">{SP}Entwurf erstellen</div></div></div></div>'''
E2_HTML = f'''<div class="p e2"><div class="sc">{ph("luca")}<span class="ds"><i class="on"></i><i class="on"></i><i></i><i></i><i></i></span><span class="ov">3 Cafés,<br>1 Nachmittag ☕</span></div></div>
<div class="p e2b"><span class="t">KI-Diashow</span><span class="st">5 Bilder · Café-Test</span><div class="ck"><span><i>{CK}</i>Text geschrieben</span><span><i>{CK}</i>Bilder erstellt</span><span class="w"><i></i>Musik wird gewählt</span></div></div>'''
E3_HTML = f'''<div class="p e3"><div class="ip"><span><em>Idee:</em> Café-Test in meiner Stadt</span><i>{SP}</i></div>
<div class="lb"><span>3 Entwürfe fertig</span><span class="pl g">{CK}in deinem Stil</span></div>
<div class="gd"><div class="cd">{'<div class="im">'+ph("luca")+'<u>'+CK+'</u></div>'}<b>Reel</b></div><div class="cd on">{'<div class="im">'+ph("mia")+'<u>'+CK+'</u></div>'}<b>Diashow</b></div><div class="cd">{'<div class="im">'+ph("anna")+'<u>'+CK+'</u></div>'}<b>Story</b></div></div></div>'''

# ---------- F · Spart Zeit und Geld ----------
F_CSS = '''
.f1{left:72px;top:46px;width:656px;height:560px;padding:30px 34px}
.f1 .ol{margin-top:14px}
.f1 .it{display:flex;align-items:center;gap:18px;padding:14px 4px}
.f1 .it+.it{border-top:2px dashed #EEF1F6}
.f1 .it .ic{flex:none;width:56px;height:56px;border-radius:16px;background:#F1F4F9;display:grid;place-items:center;color:#A3ABBC}.f1 .it .ic svg{width:28px;height:28px}
.f1 .it b{flex:1;font-weight:700;font-size:26px;color:#8A92A8;text-decoration:line-through;text-decoration-color:#C3C9D6;text-decoration-thickness:3px}
.f1 .it .x{width:36px;height:36px;border-radius:50%;background:#FDECEF;color:#F2456B;display:grid;place-items:center}.f1 .it .x svg{width:18px;height:18px}
.f1 .nw{display:flex;align-items:center;gap:18px;margin-top:18px;padding:22px 24px;border-radius:22px;background:#F3F8FF;box-shadow:inset 0 0 0 3px #0177FC}
.f1 .nw img{height:44px;width:auto}.f1 .nw span{flex:1;font-weight:700;font-size:21px;color:#5D6680}
.f1 .nw i{width:48px;height:48px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center}.f1 .nw i svg{width:24px;height:24px}

.f2{left:72px;top:46px;width:656px;height:560px;padding:30px 34px}
.f2 .hr{margin:24px 0 8px}
.f2 .it{display:flex;align-items:center;gap:18px;padding:17px 0}
.f2 .it+.it{border-top:2px solid #F0F2F7}
.f2 .it i{flex:none;width:46px;height:46px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center}.f2 .it i svg{width:22px;height:22px}
.f2 .it b{flex:1;font-weight:800;font-size:26px}.f2 .it em{font-style:normal;font-weight:600;font-size:20px;color:#9AA2B6}
.f2 .ft{display:flex;align-items:center;gap:14px;margin-top:14px;padding:18px 20px;border-radius:20px;background:#E6F6EC;color:#127A3D;font-weight:800;font-size:23px}
.f2 .ft svg{width:26px;height:26px}

.f3{left:0;top:0;width:800px;height:560px;background:none;box-shadow:none}
.f3 .ap{position:absolute;width:150px;height:150px;border-radius:32px;background:#fff;box-shadow:0 0 0 2px #E1E8F4,0 20px 40px -24px rgba(10,40,110,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;color:#9AA2B6;font-weight:700;font-size:19px}
.f3 .ap svg{width:46px;height:46px}
.f3 .ap s{position:absolute;right:-10px;top:-10px;width:40px;height:40px;border-radius:50%;background:#FDECEF;color:#F2456B;display:grid;place-items:center;box-shadow:0 0 0 4px #E9F2FF}.f3 .ap s svg{width:18px;height:18px}
.f3 .ln{position:absolute;inset:0;width:100%;height:100%}
.f3 .hub{position:absolute;left:470px;top:150px;width:270px;height:260px;border-radius:40px;background:#fff;box-shadow:0 0 0 4px #0177FC,0 30px 60px -24px rgba(1,119,252,.55);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px}
.f3 .hub img{height:48px;width:auto}
.f3 .hub span{font-weight:700;font-size:21px;color:#5D6680}
'''
def fit(icon, t): return f'<div class="it"><span class="ic">{icon}</span><b>{t}</b><span class="x">{XX}</span></div>'
F1_HTML = f'''<div class="p f1"><div><span class="t">Dein Werkzeugkasten</span><span class="st">vorher und mit DeinPush</span></div>
<div class="ol">{fit(I_CAL,"Planungs-Tool")}{fit(I_BAR,"Analyse-Tool")}{fit(I_USR,"Freelancer für Content")}</div>
<div class="nw"><img src="deinpush-logo.svg" alt=""><span>Alles an einem Ort</span><i>{CK}</i></div></div>'''
F2_HTML = f'''<div class="p f2"><div class="hd"><div><span class="t">Erledigt für dich</span><span class="st">während du offline warst</span></div><span class="pl b">{SP}KI</span></div><div class="hr"></div>
<div class="it"><i>{CK}</i><b>Trends der Nische geprüft</b><em>Mo</em></div>
<div class="it"><i>{CK}</i><b>3 Entwürfe geschrieben</b><em>Di</em></div>
<div class="it"><i>{CK}</i><b>Woche eingeplant</b><em>Mi</em></div>
<div class="ft">{SP}Du musst nur noch freigeben</div></div>'''
def ap(x, y, icon, t): return f'<div class="ap" style="left:{x}px;top:{y}px">{icon}{t}<s>{XX}</s></div>'
F3_HTML = f'''<div class="p f3"><svg class="ln" viewBox="0 0 800 560" fill="none" stroke="#9EC3FB" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round">
<path d="M210 135C330 135 360 250 470 262"/><path d="M210 425C330 425 360 310 470 298"/><path d="M380 135C420 160 430 230 470 250"/><path d="M380 425C420 400 430 330 470 310"/></svg>
{ap(60,60,I_CAL,"Planung")}{ap(230,60,I_BAR,"Analyse")}{ap(60,350,I_PEN,"Design")}{ap(230,350,I_TXT,"Texte")}
<div class="hub"><img src="deinpush-logo.svg" alt=""><span>Alles in einem Konto</span><span class="pl g">{CK}Ein Preis</span></div></div>'''

def scope(css, pre='.wa .s '):
    out = []
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', css):
        sel = ','.join(pre + x.strip() for x in m.group(1).split(','))
        out.append(sel + '{' + m.group(2) + '}')
    return '\n'.join(out)

CSS = em(BASE + scope(A_CSS + B_CSS + C_CSS + D_CSS + E_CSS + F_CSS))

def wrap(html):
    html = re.sub(r'style="([^"]*)"', lambda m: 'style="' + em(m.group(1)) + '"', html)
    return f'<div class="s">{html}</div>'

# Karten in der Seitenreihenfolge: Planung, Auswertungen, Anbindung, Konkurrenz, Content, Zeit
PAGE = [A_HTML, b1('pill'), C_HTML, D1_HTML, E1_HTML, F1_HTML]

VARIANTS = [
    ('Planung ohne Chaos', [('A', 'Wochenansicht, neu gezeichnet und größer', A_HTML)]),
    ('Klare Auswertungen · Auswahl der Plattform', [
        ('B1', 'Auswahlfeld mit Symbol und Name', b1('pill')),
        ('B2', 'Nur Symbol mit Pfeil, ganz kompakt', b1('icon')),
        ('B3', 'Auswahl geöffnet: man sieht, dass man wechseln kann', b1('open')),
        ('B4', 'Auswahl im Untertitel: „auf Instagram ▾“', b1('inline')),
    ]),
    ('Sichere Anbindung', [('C', 'Anmeldefenster, neu gezeichnet und größer', C_HTML)]),
    ('Konkurrenz im Blick', [
        ('D1', 'Liste der Top-Beiträge mit KI-Hinweis (verbessert)', D1_HTML),
        ('D2', 'Profil eines Accounts, Top-Beitrag markiert', D2_HTML),
        ('D3', 'Trends der Nische mit Verlauf', D3_HTML),
    ]),
    ('Content per KI', [
        ('E1', 'Entwurf mit Bild, Text und Format (verbessert)', E1_HTML),
        ('E2', 'Handy mit fertiger KI-Diashow', E2_HTML),
        ('E3', 'Idee rein, drei Entwürfe raus', E3_HTML),
    ]),
    ('Spart Zeit und Geld', [
        ('F1', 'Werkzeuge durchgestrichen, DeinPush bleibt (verbessert)', F1_HTML),
        ('F2', 'Was die KI für dich erledigt hat', F2_HTML),
        ('F3', 'Vier Apps fließen in ein Konto', F3_HTML),
    ]),
]

# =================== Runde 8 ===================
CMT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"><path d="M4 5.5h16v10H9l-5 4Z"/></svg>'
TRD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/></svg>'
CAL2 = I_CAL
R8_CSS = '''
/* D4 · Liste mit Beitragsbildern */
.d4{left:64px;top:22px;width:672px;height:560px;padding:30px 32px}
.d4 .tb{display:flex;gap:6px;margin-top:18px;padding:6px;border-radius:16px;background:#F1F4F9}
.d4 .tb span{flex:1;display:grid;place-items:center;height:44px;border-radius:12px;font-weight:700;font-size:21px;color:#7D849B}
.d4 .tb .on{background:#fff;color:#00053D;box-shadow:0 3px 8px rgba(10,40,110,.12)}
.d4 .rw{display:flex;align-items:center;gap:18px;margin-top:10px;padding:10px 18px 10px 10px;border-radius:20px;box-shadow:inset 0 0 0 2px #EDF0F6}
.d4 .rw.top{background:#F3F8FF;box-shadow:inset 0 0 0 2.5px #0177FC}
.d4 .th{position:relative;flex:none;width:68px;height:82px;border-radius:13px;overflow:hidden}.d4 .th img{width:100%;height:100%;object-fit:cover}
.d4 .th i{position:absolute;left:6px;top:6px;width:26px;height:26px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center;color:#00053D}.d4 .th i svg{width:12px;height:12px;margin-left:2px}
.d4 .tx{flex:1;min-width:0}.d4 .tx b{display:block;font-weight:800;font-size:26px}
.d4 .tx small{display:flex;align-items:center;gap:8px;margin-top:8px;font-weight:600;font-size:20px;color:#7D849B}.d4 .tx small .pi{width:24px;height:24px}
.d4 .st2{display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.d4 .st2 b{display:flex;align-items:center;gap:7px;font-weight:800;font-size:25px}.d4 .st2 b svg{width:22px;height:22px;color:#F2456B}
.d4 .rw:not(.top) .st2 b svg{color:#C9CFDB}
.d4 .ki{display:flex;align-items:center;gap:14px;margin-top:14px;padding:13px 16px;border-radius:18px;background:#00053D;color:#fff;font-weight:700;font-size:21px}
.d4 .ki i{flex:none;width:40px;height:40px;border-radius:12px;background:#0177FC;display:grid;place-items:center}.d4 .ki i svg{width:22px;height:22px}

/* D5 · Ranking mit Balken + KI-Sprechblase */
.d5{left:64px;top:40px;width:672px;height:560px;padding:30px 32px}
.d5 .hr{margin:22px 0 8px}
.d5 .rw{display:grid;grid-template-columns:40px 64px 1fr auto;align-items:center;gap:16px;padding:14px 0}
.d5 .rw+.rw{border-top:2px solid #F1F3F8}
.d5 .rw>i{font-style:normal;font-weight:800;font-size:26px;color:#B3BACB;text-align:center}.d5 .rw.top>i{color:#0177FC}
.d5 .rw img{width:64px;height:64px;border-radius:16px;object-fit:cover}
.d5 .rw b{display:block;font-weight:800;font-size:25px}
.d5 .bar{display:block;height:12px;margin-top:10px;border-radius:8px;background:#EEF2F8;overflow:hidden}.d5 .bar u{display:block;height:100%;border-radius:8px;background:#B9D3FB}
.d5 .rw.top .bar u{background:linear-gradient(90deg,#0177FC,#5EA2FF)}
.d5 .rw em{font-style:normal;font-weight:800;font-size:24px}.d5 .rw:not(.top) em{color:#7D849B}
.d5 .bub{position:relative;margin:6px 0 0 120px;padding:16px 20px;border-radius:6px 20px 20px 20px;background:#EAF2FE;color:#0B3F95;font-weight:700;font-size:21px;line-height:1.35;display:flex;gap:12px}.d5 .bub svg{flex:none;width:24px;height:24px;color:#0177FC;margin-top:2px}

/* D6 · Zwei Top-Beiträge als Karten */
.d6{left:48px;top:40px;width:704px;height:560px;padding:28px 30px}
.d6 .gd{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px}
.d6 .cd{border-radius:22px;padding:10px;box-shadow:inset 0 0 0 2px #EDF0F6}
.d6 .cd.top{box-shadow:inset 0 0 0 3px #0177FC;background:#F7FAFF}
.d6 .im{position:relative;height:200px;border-radius:15px;overflow:hidden}.d6 .im img{width:100%;height:100%;object-fit:cover}
.d6 .im em{position:absolute;left:10px;top:10px;padding:7px 11px;border-radius:10px;background:#0177FC;color:#fff;font-style:normal;font-weight:800;font-size:18px}
.d6 .im span{position:absolute;right:10px;top:10px;width:40px;height:40px;border-radius:12px;background:#fff;display:grid;place-items:center}.d6 .im span img{width:24px;height:24px}
.d6 .cd b{display:block;margin:12px 6px 0;font-weight:800;font-size:23px}
.d6 .ms{display:flex;gap:16px;margin:8px 6px 4px;font-weight:700;font-size:19px;color:#7D849B}.d6 .ms span{display:inline-flex;align-items:center;gap:5px}.d6 .ms svg{width:18px;height:18px}
.d6 .cd.top .ms .h svg{color:#F2456B}.d6 .cd.top .ms .h{color:#00053D}
.d6 .ki{width:max-content;margin:16px auto 0;display:flex;align-items:center;gap:10px;padding:14px 20px;border-radius:99px;background:#00053D;color:#fff;font-weight:700;font-size:20px;white-space:nowrap;box-shadow:0 16px 30px -14px rgba(0,5,61,.6)}.d6 .ki svg{width:22px;height:22px;color:#5EA2FF}

/* E4 · Editor mit Hook, Text, Hashtags */
.e4{left:44px;top:28px;width:712px;height:560px;padding:28px 30px}
.e4 .bd{display:flex;gap:24px;margin-top:20px}
.e4 .im{position:relative;flex:none;width:200px;height:290px;border-radius:20px;overflow:hidden}.e4 .im img{width:100%;height:100%;object-fit:cover}
.e4 .im u{position:absolute;left:10px;bottom:10px;padding:7px 11px;border-radius:10px;background:rgba(255,255,255,.94);color:#00053D;text-decoration:none;font-weight:800;font-size:17px;letter-spacing:.04em}
.e4 .rt{flex:1;min-width:0}
.e4 .fd{padding:13px 16px;border-radius:16px;box-shadow:inset 0 0 0 2px #E8ECF3}
.e4 .fd+.fd{margin-top:12px}
.e4 .fd small{display:flex;align-items:center;gap:7px;font-weight:800;font-size:16px;letter-spacing:.06em;color:#9AA2B6}.e4 .fd small svg{width:16px;height:16px;color:#0177FC}
.e4 .fd p{margin-top:6px;font-weight:700;font-size:22px;line-height:1.35;color:#00053D}
.e4 .fd.on{box-shadow:inset 0 0 0 2.5px #0177FC,0 0 0 6px rgba(1,119,252,.12)}
.e4 .fd.on p i{display:inline-block;width:3px;height:24px;margin-left:3px;vertical-align:-4px;background:#0177FC;border-radius:2px}
.e4 .hs{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.e4 .hs span{padding:8px 12px;border-radius:10px;background:#EAF2FE;color:#0B4FB8;font-weight:700;font-size:18px}
.e4 .bts{display:flex;gap:12px;margin-top:14px}.e4 .bts .btn{flex:1;height:54px;font-size:25px;border-radius:16px}.e4 .bts .btn svg{width:28px;height:28px}.e4 .bts .btn.gh{background:#F1F4F9;color:#00053D;box-shadow:none}

/* E5 · Beitragsvorschau mit Ton-Auswahl */
.e5{left:56px;top:34px;width:430px;height:600px;padding:0;overflow:hidden}
.e5 .ph{display:flex;align-items:center;gap:12px;padding:18px 20px}
.e5 .ph img{width:44px;height:44px;border-radius:50%;object-fit:cover}.e5 .ph b{flex:1;font-weight:800;font-size:21px}.e5 .ph .pi{width:28px;height:28px}
.e5 .im{height:300px}.e5 .im img{width:100%;height:100%;object-fit:cover}
.e5 .cp{padding:16px 20px;font-weight:500;font-size:20px;line-height:1.45;color:#2A3150}.e5 .cp mark{background:#DCEAFE;color:#0B3F95;border-radius:5px;padding:1px 4px;font-weight:700}
.e5b{left:440px;top:120px;width:310px;padding:22px}
.e5b .lb{display:flex;align-items:center;gap:8px;font-weight:800;font-size:21px}.e5b .lb svg{width:22px;height:22px;color:#0177FC}
.e5b .tn{display:flex;flex-direction:column;gap:8px;margin-top:16px}
.e5b .tn span{display:flex;align-items:center;justify-content:space-between;padding:14px 16px;border-radius:14px;background:#F5F7FB;font-weight:700;font-size:21px;color:#5D6680}
.e5b .tn span.on{background:#EAF2FE;color:#0B4FB8;box-shadow:inset 0 0 0 2.5px #0177FC}.e5b .tn span.on svg{width:20px;height:20px;color:#0177FC}
.e5b .btn{margin-top:16px;height:60px;font-size:22px}

/* E6 · Format oben, Diashow-Bilder, Fortschritt */
.e6{left:48px;top:40px;width:704px;height:560px;padding:28px 30px}
.e6 .sg{display:flex;gap:6px;margin-top:20px;padding:6px;border-radius:16px;background:#F1F4F9}
.e6 .sg span{flex:1;display:flex;align-items:center;justify-content:center;gap:8px;height:50px;border-radius:12px;font-weight:700;font-size:21px;color:#7D849B}
.e6 .sg .on{background:#fff;color:#0177FC;box-shadow:0 3px 8px rgba(10,40,110,.12)}
.e6 .sl{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px}
.e6 .sl span{position:relative;height:170px;border-radius:16px;overflow:hidden;background:#F1F4F9}
.e6 .sl img{width:100%;height:100%;object-fit:cover}
.e6 .sl i{position:absolute;left:8px;top:8px;width:30px;height:30px;border-radius:50%;background:#fff;color:#00053D;display:grid;place-items:center;font-style:normal;font-weight:800;font-size:16px}
.e6 .sl span.gen{background:linear-gradient(120deg,#E3EEFE,#F6F9FF 50%,#E3EEFE);display:grid;place-items:center;color:#0177FC;box-shadow:inset 0 0 0 2.5px #BFD7FC}.e6 .sl span.gen svg{width:36px;height:36px}
.e6 .sl span.em{background:#fff;box-shadow:inset 0 0 0 2px #E1E6EF}
.e6 .pr{display:flex;align-items:center;gap:16px;margin-top:20px}
.e6 .pr .bar{flex:1;height:12px;border-radius:8px;background:#EEF2F8;overflow:hidden}.e6 .pr .bar u{display:block;width:60%;height:100%;background:#0177FC;border-radius:8px}
.e6 .pr b{font-weight:800;font-size:21px;color:#0177FC;white-space:nowrap}
.e6 .cap{margin-top:16px;padding:14px 18px;border-radius:16px;background:#F5F7FB;font-weight:600;font-size:21px;color:#2A3150}

/* G1 · Wochen-Aufwand vorher/nachher */
.g1{left:64px;top:56px;width:672px;padding:30px 32px 32px}
.g1 .rw+.rw{margin-top:26px}
.g1 .rw>b{display:flex;align-items:center;gap:10px;font-weight:800;font-size:23px}.g1 .rw>b img{height:30px;width:auto}
.g1 .rw>b.mu{color:#7D849B}
.g1 .br{display:flex;gap:5px;height:58px;margin-top:12px}
.g1 .br span{display:flex;align-items:center;padding:0 14px;border-radius:12px;font-weight:700;font-size:19px;white-space:nowrap;overflow:hidden}
.g1 .old span{background:#EEF1F6;color:#6E7890}
.g1 .new span{background:#0177FC;color:#fff;justify-content:center}.g1 .new span svg{width:24px;height:24px;flex:none}.g1 .new span.fr{flex:1;background:#E6F6EC;color:#16A34A;box-shadow:inset 0 0 0 2px #BFE8CF;justify-content:center;gap:8px}.g1 .new span.fr svg{width:22px;height:22px}
.g1 .lg2{display:flex;gap:20px;margin-top:24px;padding-top:20px;border-top:2px solid #F0F2F7;font-weight:600;font-size:19px;color:#7D849B}.g1 .lg2 span{display:flex;align-items:center;gap:8px}.g1 .lg2 i{width:16px;height:16px;border-radius:5px}

/* G2 · Kostenvergleich ohne Zahlen */
.g2{left:72px;top:48px;width:656px;padding:30px 32px 30px}
.g2 .hr{margin:22px 0 8px}
.g2 .rw{display:flex;align-items:center;gap:18px;padding:16px 4px}
.g2 .rw+.rw{border-top:2px solid #F1F3F8}
.g2 .rw .ic{flex:none;width:56px;height:56px;border-radius:16px;background:#F1F4F9;color:#9AA2B6;display:grid;place-items:center}.g2 .rw .ic svg{width:28px;height:28px}
.g2 .rw .tx{flex:1}.g2 .rw .tx b{display:block;font-weight:800;font-size:24px;color:#5D6680}.g2 .rw .tx small{display:block;margin-top:5px;font-weight:600;font-size:19px;color:#9AA2B6}
.g2 .eu{display:flex;gap:4px;font-weight:800;font-size:26px}.g2 .eu i{font-style:normal;color:#D5DAE4}.g2 .eu i.on{color:#F2456B}
.g2 .rw.me{margin-top:10px;padding:18px 20px;border-radius:20px;background:#F3F8FF;box-shadow:inset 0 0 0 3px #0177FC;border:0}
.g2 .rw.me .wm{height:36px;width:auto}.g2 .rw.me .ic img{width:30px;height:auto}.g2 .rw.me .tx b{color:#00053D}.g2 .rw.me .eu i.on{color:#16A34A}

/* G3 · Dein Tag: KI erledigt, Zeit frei */
.g3{left:64px;top:44px;width:672px;height:560px;padding:30px 32px}
.g3 .tl{position:relative;margin-top:22px}
.g3 .sl{display:grid;grid-template-columns:84px 1fr;gap:14px;align-items:stretch}
.g3 .sl+.sl{margin-top:12px}
.g3 .sl>small{padding-top:18px;font-weight:700;font-size:20px;color:#9AA2B6}
.g3 .ev{display:flex;align-items:center;gap:14px;padding:16px 18px;border-radius:18px;background:#F5F7FB}
.g3 .ev .ok{flex:none;width:38px;height:38px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center}.g3 .ev .ok svg{width:18px;height:18px}
.g3 .ev b{flex:1;font-weight:700;font-size:23px;color:#5D6680;text-decoration:line-through;text-decoration-color:#C3C9D6;text-decoration-thickness:2.5px}
.g3 .ev em{display:inline-flex;align-items:center;gap:6px;font-style:normal;font-weight:800;font-size:18px;color:#0177FC}.g3 .ev em svg{width:18px;height:18px}
.g3 .free{height:150px;flex-direction:column;justify-content:center;gap:10px;background:repeating-linear-gradient(135deg,#E9F8EF 0 14px,#F2FBF5 14px 28px);box-shadow:inset 0 0 0 2.5px #BFE8CF}
.g3 .free b{text-decoration:none;color:#127A3D;font-weight:800;font-size:28px;flex:none}.g3 .free span{font-weight:600;font-size:20px;color:#3E8B5D}

/* G4 · Deine kleine Agentur */
.g4{left:56px;top:44px;width:688px;padding:30px 32px 30px}
.g4 .gd{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:22px}
.g4 .rl{display:flex;align-items:center;gap:14px;padding:16px;border-radius:20px;background:#F5F7FB}
.g4 .rl .av{position:relative;flex:none;width:58px;height:58px;border-radius:50%;background:#fff;display:grid;place-items:center;color:#0177FC;box-shadow:0 0 0 2px #E3EAF5}.g4 .rl .av svg{width:28px;height:28px}
.g4 .rl .av u{position:absolute;right:-6px;bottom:-6px;width:28px;height:28px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center;box-shadow:0 0 0 3px #F5F7FB}.g4 .rl .av u svg{width:14px;height:14px}
.g4 .rl b{display:block;font-weight:800;font-size:23px}.g4 .rl small{display:block;margin-top:5px;font-weight:600;font-size:18px;color:#7D849B}
.g4 .ft{display:flex;align-items:center;gap:16px;margin-top:18px;padding:18px 22px;border-radius:20px;background:#00053D;color:#fff}
.g4 .ft img{height:36px;width:auto;filter:brightness(0) invert(1)}.g4 .ft span{flex:1;font-weight:700;font-size:21px;color:#C9D2EA}
.g4 .ft i{width:40px;height:40px;border-radius:50%;background:#16A34A;display:grid;place-items:center}.g4 .ft i svg{width:20px;height:20px;color:#fff}
'''
CSS = em(BASE + scope(A_CSS + B_CSS + C_CSS + D_CSS + E_CSS + F_CSS + R8_CSS))

# --- D4
def d4row(img, h, fmt, plat, val, tr, top=False):
    return f'<div class="rw{" top" if top else ""}"><span class="th">{ph(img)}<i>{PLAY}</i></span><span class="tx"><b>{h}</b><small>{pi(plat)}{fmt}</small></span><span class="st2"><b>{HEART}{val}</b><span class="pl {"g" if top else "gr"}">{TRD}{tr}</span></span></div>'
D4_HTML = f'''<div class="p d4"><div class="hd"><div><span class="t">Top in deiner Nische</span><span class="st">Fitness · letzte 30 Tage</span></div><span class="pl b">{SP}KI</span></div>
<div class="tb"><span class="on">Reels</span><span>Karussell</span><span>Stories</span></div>
{d4row("lena","@fitlab.berlin","Morgenroutine · 28 Sek.","instagram","12,4 Tsd.","3,2×",True)}{d4row("mia","@studio.mira","3 Übungen · 41 Sek.","instagram","8.200","1,9×")}
<div class="ki"><i>{SP}</i>Kurze Reels mit Frage am Anfang laufen am besten</div></div>'''
# --- D5
def d5row(n, img, h, w, v, top=False):
    return f'<div class="rw{" top" if top else ""}"><i>{n}</i>{ph(img)}<span><b>{h}</b><span class="bar"><u style="width:{w}%"></u></span></span><em>{v}</em></div>'
D5_HTML = f'''<div class="p d5"><div class="hd"><div><span class="t">Wer gerade gewinnt</span><span class="st">Interaktionen pro Beitrag · Fitness</span></div><span class="pl b">{SP}KI-Analyse</span></div><div class="hr"></div>
{d5row(1,"lena","@fitlab.berlin",92,"6,8 %",True)}
<div class="bub">{SP}<span>Ihr Trick: die ersten 2 Sekunden stellen eine Frage.</span></div>
{d5row(2,"mia","@studio.mira",56,"4,1 %")}{d5row(3,"jonas","@laufzeit",38,"2,9 %")}</div>'''
# --- D6
D6_HTML = f'''<div class="p d6"><div class="hd"><div><span class="t">Läuft gerade gut</span><span class="st">2 von 48 Beiträgen deiner Nische</span></div><span class="pl b">{SP}KI</span></div>
<div class="gd"><div class="cd top"><div class="im">{ph("lena")}<em>Top 1</em><span><img src="instagram-a.svg" alt=""></span></div><b>@fitlab.berlin</b><div class="ms"><span class="h">{HEART}12,4 Tsd.</span><span>{CMT}890</span></div></div>
<div class="cd"><div class="im">{ph("jonas")}<span><img src="tiktok-a.svg" alt=""></span></div><b>@studio.mira</b><div class="ms"><span class="h">{HEART}8.200</span><span>{CMT}420</span></div></div></div>
<div class="ki">{SP}Muster erkannt: Hook in 2 Sek.</div></div>'''
# --- E4
E4_HTML = f'''<div class="p e4"><div class="hd"><div><span class="t">Entwurf · Café-Test</span><span class="st">von der KI vorbereitet</span></div><span class="pl b">{SP}KI</span></div>
<div class="bd"><div class="im">{ph("luca")}<u>DIASHOW</u></div><div class="rt">
<div class="fd"><small>{SP}HOOK</small><p>Bester Flat White der Stadt?</p></div>
<div class="fd on"><small>{SP}TEXT</small><p>3 Cafés, 1 Nachmittag. Mein Ranking im Video<i></i></p></div>
<div class="hs"><span>#café</span><span>#flatwhite</span><span>#berlin</span></div></div></div>
<div class="bts"><div class="btn gh">Speichern</div><div class="btn">{CAL2}Einplanen</div></div></div>'''
# --- E5
E5_HTML = f'''<div class="p e5"><div class="ph">{ph("luca")}<b>dein.profil</b>{pi("instagram")}</div><div class="im">{ph("mia")}</div>
<div class="cp"><mark>3 Cafés, 1 Nachmittag:</mark> Wo gibt’s den besten Flat White? ☕</div></div>
<div class="p e5b"><div class="lb">{SP}Text umschreiben</div><div class="tn"><span>Sachlich</span><span class="on">Locker{CK}</span><span>Mit Humor</span></div><div class="btn">{SP}Übernehmen</div></div>'''
# --- E6
E6_HTML = f'''<div class="p e6"><div class="hd"><div><span class="t">Neuer Beitrag</span><span class="st">aus deiner Idee „Café-Test“</span></div><span class="pl b">{SP}KI</span></div>
<div class="sg"><span>Reel</span><span class="on">Diashow</span><span>Story</span></div>
<div class="sl"><span>{ph("luca")}<i>1</i></span><span>{ph("mia")}<i>2</i></span><span class="gen">{SP}</span><span class="em"></span></div>
<div class="pr"><span class="bar"><u></u></span><b>Bild 3 von 5</b></div>
<div class="cap">Text fertig · Musik folgt</div></div>'''
# --- G1
G1_HTML = f'''<div class="p g1"><div class="hd"><div><span class="t">Deine Woche</span><span class="st">Aufwand für Social Media</span></div></div>
<div class="rw" style="margin-top:26px"><b class="mu">Vorher</b><div class="br old"><span style="flex:3">Recherche</span><span style="flex:3">Texte</span><span style="flex:2.4">Bilder</span><span style="flex:2">Planen</span></div></div>
<div class="rw"><b><img src="deinpush-logo.svg" alt=""></b><div class="br new"><span style="flex:.7">{SP}</span><span style="flex:.7">{SP}</span><span style="flex:.7">{SP}</span><span class="fr" style="flex:2">{CK}Zeit für dich</span></div></div>
<div class="lg2"><span><i style="background:#EEF1F6"></i>machst du selbst</span><span><i style="background:#0177FC"></i>übernimmt die KI</span></div></div>'''
# --- G2
def g2(icon, t, s, n):
    return f'<div class="rw"><span class="ic">{icon}</span><span class="tx"><b>{t}</b><small>{s}</small></span><span class="eu">{"".join(f"<i class={chr(34)}on{chr(34)}>€</i>" if k < n else "<i>€</i>" for k in range(4))}</span></div>'
G2_HTML = f'''<div class="p g2"><div class="hd"><div><span class="t">Was kostet Social Media?</span><span class="st">pro Monat, im Vergleich</span></div></div><div class="hr"></div>
{g2(I_USR,"Teilzeitkraft","Social Media Manager",4)}{g2(I_PEN,"Mehrere Tools","Planung, Design, Analyse",3)}
<div class="rw me"><span class="tx"><img class="wm" src="deinpush-logo.svg" alt=""><small>Analyse, KI-Content und Planung in einem Konto</small></span><span class="eu"><i class="on">€</i><i>€</i><i>€</i><i>€</i></span></div></div>'''
# --- G3
def g3(t, b): return f'<div class="sl"><small>{t}</small><div class="ev"><span class="ok">{CK}</span><b>{b}</b><em>{SP}KI</em></div></div>'
G3_HTML = f'''<div class="p g3"><div class="hd"><div><span class="t">Dein Montag</span><span class="st">Social-Media-Aufgaben</span></div><span class="pl g">{CK}3 erledigt</span></div>
<div class="tl">{g3("09:00","Trends recherchieren")}{g3("10:00","Texte schreiben")}
<div class="sl"><small>11:00</small><div class="ev free"><b>Frei</b><span>Zeit für Kunden, Training oder Feierabend</span></div></div></div></div>'''
# --- G4
def g4(icon, t, s): return f'<div class="rl"><span class="av">{icon}<u>{SP}</u></span><span><b>{t}</b><small>{s}</small></span></div>'
G4_HTML = f'''<div class="p g4"><div class="hd"><div><span class="t">Deine kleine Agentur</span><span class="st">jede Rolle übernimmt die KI</span></div></div>
<div class="gd">{g4(I_BAR,"Analyse","Konkurrenz & Trends")}{g4(I_TXT,"Texte","Hooks & Captions")}{g4(I_PEN,"Design","Bilder & Diashows")}{g4(I_CAL,"Planung","Posten nach Plan")}</div>
<div class="ft"><img src="deinpush-logo.svg" alt=""><span>ein Konto statt eines Teams</span><i>{CK}</i></div></div>'''

VARIANTS8 = [
    ('Klare Auswertungen', [('B1', 'gewählt: Auswahlfeld mit Symbol und Name (steht auf der Seite)', b1('pill'))]),
    ('Konkurrenz im Blick', [
        ('D1', 'bisher (steht auf der Seite)', D1_HTML),
        ('D4', 'Beitragsbilder statt Avatare, Format-Tabs, Faktor „3,2×“, KI-Hinweis als dunkle Leiste', D4_HTML),
        ('D5', 'Ranking mit Balken, KI erklärt den Trick direkt am Gewinner', D5_HTML),
        ('D6', 'Zwei Top-Beiträge als Karten, KI-Muster als Pille', D6_HTML),
    ]),
    ('Content per KI', [
        ('E1', 'bisher (steht auf der Seite)', E1_HTML),
        ('E4', 'Editor: Hook, Text, Hashtags, Speichern / Einplanen', E4_HTML),
        ('E5', 'Beitragsvorschau, daneben Ton wählen (sachlich, locker, Humor)', E5_HTML),
        ('E6', 'Format oben, Diashow-Bilder entstehen, Fortschritt', E6_HTML),
    ]),
    ('Spart Zeit und Geld · neue Ideen', [
        ('G1', 'Wochen-Aufwand: vorher alles selbst, jetzt KI-Teile und freie Zeit', G1_HTML),
        ('G2', 'Kostenvergleich mit €-Stufen statt Preisen', G2_HTML),
        ('G3', 'Dein Montag: KI hat erledigt, ab 11 Uhr frei', G3_HTML),
        ('G4', 'Deine kleine Agentur: vier Rollen, ein Konto', G4_HTML),
    ]),
]

# =================== Runde 9 ===================
KIX = open(os.path.join(os.path.dirname(__file__), '..', 'ki-spark.svg')).read()
KIX = re.sub(r'<svg[^>]*>', '<svg viewBox="0 0 24 26" fill="currentColor">', KIX, 1).replace('fill="#0176FB"', '').strip()
CHR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m9 5 7 7-7 7"/></svg>'
RLD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 1 1-2.6-5.9L20 8.5"/><path d="M20 3.5v5h-5"/></svg>'
CLK2 = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>'
KIP = f'<span class="pl b kx">{KIX}KI</span>'
R9_CSS = '''
.kx svg{width:22px!important;height:24px!important}
/* D7 = D4 überarbeitet */
.d4 .th i.pb{left:auto;right:6px;top:auto;bottom:6px;width:28px;height:28px;margin:0;background:#fff;color:#0177FC;box-shadow:0 4px 10px -3px rgba(0,5,61,.45)}
.d4 .th i.pb svg{width:12px;height:12px;margin-left:2px}
.d4 .th em{position:absolute;left:6px;bottom:6px;padding:3px 6px;border-radius:6px;background:rgba(0,5,61,.6);color:#fff;font-style:normal;font-weight:800;font-size:14px}
.d4 .kb{display:flex;align-items:center;gap:14px;margin-top:14px;padding:10px 12px 10px 10px;border-radius:18px;background:#00053D;color:#fff;box-shadow:none}
.d4 .kb .ic{flex:none;width:46px;height:46px;border-radius:13px;background:linear-gradient(135deg,#2B8CFF,#0160D6);display:grid;place-items:center;color:#fff}.d4 .kb .ic svg{width:26px;height:28px}
.d4 .kb .tx2{flex:1;min-width:0}.d4 .kb small{display:block;font-weight:700;font-size:16px;color:#8FB8FF;letter-spacing:.04em}.d4 .kb b{display:block;margin-top:3px;font-weight:700;font-size:20px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.d4 .kb .go{flex:none;width:42px;height:42px;border-radius:12px;background:rgba(255,255,255,.12);display:grid;place-items:center}.d4 .kb .go svg{width:20px;height:20px}
/* E4-Fotos */
.e4 .fd small svg{width:17px!important;height:18px!important}
.e4 .im.p2 .ct{position:absolute;right:10px;top:10px;padding:6px 10px;border-radius:9px;background:rgba(0,5,61,.6);color:#fff;font-weight:800;font-size:16px}
.e4 .im.p2 .ds{position:absolute;left:0;right:0;bottom:52px;display:flex;justify-content:center;gap:6px}.e4 .im.p2 .ds i{width:8px;height:8px;border-radius:5px;background:rgba(255,255,255,.55)}.e4 .im.p2 .ds i:first-child{width:22px;background:#fff}
.e4 .stk{position:relative;flex:none;width:200px;height:290px}
.e4 .stk span{position:absolute;inset:0;border-radius:20px;overflow:hidden;box-shadow:0 14px 26px -14px rgba(10,40,110,.5)}.e4 .stk span img{width:100%;height:100%;object-fit:cover}
.e4 .stk span:nth-child(1){transform:rotate(-8deg) translate(-14px,8px) scale(.9);opacity:.7}.e4 .stk span:nth-child(2){transform:rotate(5deg) translate(12px,4px) scale(.94);opacity:.85}
.e4 .stk u{position:absolute;left:10px;bottom:10px;z-index:3;padding:7px 11px;border-radius:10px;background:rgba(255,255,255,.94);color:#00053D;text-decoration:none;font-weight:800;font-size:17px;letter-spacing:.04em}
.e4 .im.p4::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,5,40,0) 45%,rgba(0,5,40,.78))}
.e4 .im.p4 .hk{position:absolute;left:14px;right:14px;bottom:16px;z-index:1;color:#fff;font-weight:800;font-size:24px;line-height:1.15}
.e4 .im.p4 .kb2{position:absolute;left:10px;top:10px;z-index:1;display:flex;align-items:center;gap:6px;padding:7px 10px;border-radius:10px;background:rgba(255,255,255,.94);color:#0177FC;font-weight:800;font-size:16px}.e4 .im.p4 .kb2 svg{width:18px;height:20px}
.e4 .gl{position:relative;flex:none;width:200px;height:290px;padding:4px;border-radius:22px;background:linear-gradient(135deg,#0177FC,#8B5CF6,#EC4899)}
.e4 .gl .im{width:100%;height:100%;border-radius:18px}
.e4 .gl .kb2{position:absolute;left:14px;top:14px;z-index:1;display:flex;align-items:center;gap:6px;padding:7px 10px;border-radius:10px;background:rgba(255,255,255,.94);color:#7C3AED;font-weight:800;font-size:16px}.e4 .gl .kb2 svg{width:18px;height:20px}
.e4 .gl .rg{position:absolute;right:14px;bottom:14px;z-index:1;width:44px;height:44px;border-radius:50%;background:#fff;color:#00053D;display:grid;place-items:center;box-shadow:0 8px 16px -8px rgba(0,0,0,.4)}.e4 .gl .rg svg{width:24px;height:24px}
/* H · Montag + Agentur */
.h1{left:64px;top:36px;width:672px;height:560px;padding:28px 32px}
.h1 .sl{display:grid;grid-template-columns:78px 1fr;gap:12px;align-items:center}
.h1 .sl+.sl{margin-top:10px}
.h1 .sl>small{font-weight:700;font-size:20px;color:#9AA2B6}
.h1 .tl{margin-top:20px}
.h1 .ev{display:flex;align-items:center;gap:14px;padding:12px 16px 12px 12px;border-radius:18px;background:#F5F7FB}
.h1 .rv{position:relative;flex:none;width:50px;height:50px;border-radius:50%;background:#fff;display:grid;place-items:center;color:#0177FC;box-shadow:0 0 0 2px #E3EAF5}.h1 .rv svg{width:24px;height:24px}
.h1 .rv u{position:absolute;right:-5px;bottom:-5px;width:24px;height:24px;border-radius:50%;background:#16A34A;color:#fff;display:grid;place-items:center;box-shadow:0 0 0 3px #F5F7FB}.h1 .rv u svg{width:12px;height:12px}
.h1 .ev .tx{flex:1}.h1 .ev b{display:block;font-weight:800;font-size:22px}.h1 .ev small{display:block;margin-top:4px;font-weight:600;font-size:18px;color:#7D849B}
.h1 .ev em{display:inline-flex;align-items:center;gap:6px;font-style:normal;font-weight:800;font-size:17px;color:#0177FC}.h1 .ev em svg{width:18px;height:20px}
.h1 .fr{justify-content:center;gap:12px;height:96px;background:repeating-linear-gradient(135deg,#E9F8EF 0 14px,#F2FBF5 14px 28px);box-shadow:inset 0 0 0 2.5px #BFE8CF;color:#127A3D}
.h1 .fr b{font-size:28px}.h1 .fr span{font-weight:600;font-size:19px;color:#3E8B5D}
.h1 .ft{display:flex;align-items:center;gap:16px;margin-top:12px;padding:15px 18px;border-radius:18px;background:#00053D}
.h1 .ft img{height:38px;width:auto;filter:brightness(0) invert(1)}.h1 .ft span{flex:1;font-weight:700;font-size:23px;color:#DCE3F5}
.h1 .ft i{width:42px;height:42px;border-radius:50%;background:#16A34A;display:grid;place-items:center;color:#fff}.h1 .ft i svg{width:21px;height:21px}
.h2{left:40px;top:40px;width:720px;padding:28px 30px 30px}
.h2 .cols{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:20px}
.h2 .lb{font-weight:800;font-size:17px;letter-spacing:.08em;color:#9AA2B6;margin-bottom:12px}
.h2 .rl{display:flex;align-items:center;gap:12px;padding:11px 12px;border-radius:16px;background:#F5F7FB}
.h2 .rl+.rl{margin-top:8px}
.h2 .rl .av{flex:none;width:44px;height:44px;border-radius:50%;background:#fff;display:grid;place-items:center;color:#0177FC;box-shadow:0 0 0 2px #E3EAF5}.h2 .rl .av svg{width:22px;height:22px}
.h2 .rl b{flex:1;font-weight:800;font-size:21px}
.h2 .rl i{width:28px;height:28px;border-radius:50%;background:#16A34A;color:#fff;display:grid;place-items:center}.h2 .rl i svg{width:14px;height:14px}
.h2 .fb{height:calc(100% - 30px);border-radius:20px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:12px;text-align:center;padding:20px;background:repeating-linear-gradient(135deg,#E9F8EF 0 14px,#F2FBF5 14px 28px);box-shadow:inset 0 0 0 2.5px #BFE8CF}
.h2 .fb .ck{width:64px;height:64px;border-radius:50%;background:#fff;color:#16A34A;display:grid;place-items:center;box-shadow:0 0 0 3px #BFE8CF}.h2 .fb .ck svg{width:32px;height:32px}
.h2 .fb b{font-weight:800;font-size:30px;color:#127A3D;line-height:1.1}.h2 .fb span{font-weight:600;font-size:19px;color:#3E8B5D}
'''
CSS = em(BASE + scope(A_CSS + B_CSS + C_CSS + D_CSS + E_CSS + F_CSS + R8_CSS + R9_CSS))

# D7 = D4 mit neuem Play, neuem Hinweis, KI-Symbol aus dem Hero
def d7row(img, h, fmt, plat, val, tr, dur, top=False):
    return f'<div class="rw{" top" if top else ""}"><span class="th">{ph(img)}<i class="pb">{PLAY}</i></span><span class="tx"><b>{h}</b><small>{pi(plat)}{fmt} · {dur}</small></span><span class="st2"><b>{HEART}{val}</b><span class="pl {"g" if top else "gr"}">{TRD}{tr}</span></span></div>'
D7_HTML = f'''<div class="p d4"><div class="hd"><div><span class="t">Top in deiner Nische</span><span class="st">Fitness · letzte 30 Tage</span></div>{KIP}</div>
<div class="tb"><span class="on">Reels</span><span>Karussell</span><span>Stories</span></div>
{d7row("lena","@fitlab.berlin","Morgenroutine","instagram","12,4 Tsd.","3,2×","0:28",True)}{d7row("mia","@studio.mira","3 Übungen","instagram","8.200","1,9×","0:41")}
<div class="kb"><span class="ic">{KIX}</span><span class="tx2"><small>KI-HINWEIS</small><b>Kurze Reels mit Frage am Anfang</b></span><span class="go">{CHR}</span></div></div>'''

# E7 = E4 mit KI-Symbol, Foto-Varianten
def e7(photo):
    return f'''<div class="p e4"><div class="hd"><div><span class="t">Entwurf · Café-Test</span><span class="st">von der KI vorbereitet</span></div>{KIP}</div>
<div class="bd">{photo}<div class="rt">
<div class="fd"><small>{KIX}HOOK</small><p>Bester Flat White der Stadt?</p></div>
<div class="fd on"><small>{KIX}TEXT</small><p>3 Cafés, 1 Nachmittag. Mein Ranking im Video<i></i></p></div>
<div class="hs"><span>#café</span><span>#flatwhite</span><span>#berlin</span></div></div></div>
<div class="bts"><div class="btn gh">Speichern</div><div class="btn">{CAL2}Einplanen</div></div></div>'''
P1 = f'<div class="im">{ph("luca")}<u>DIASHOW</u></div>'
P2 = f'<div class="im p2">{ph("luca")}<span class="ct">1/5</span><span class="ds"><i></i><i></i><i></i><i></i><i></i></span><u>DIASHOW</u></div>'
P3 = f'<div class="stk"><span>{ph("anna")}</span><span>{ph("mia")}</span><span>{ph("luca")}</span><u>DIASHOW · 5</u></div>'
P4 = f'<div class="im p4">{ph("luca")}<span class="kb2">{KIX}KI</span><span class="hk">Bester Flat White der Stadt?</span></div>'
P5 = f'<div class="gl"><div class="im">{ph("luca")}</div><span class="kb2">{KIX}KI-Bild</span><span class="rg">{RLD}</span></div>'

# H · G3 + G4
def hrow(t, icon, b, s): return f'<div class="sl"><small>{t}</small><div class="ev"><span class="rv">{icon}<u>{CK}</u></span><span class="tx"><b>{b}</b><small>{s}</small></span><em>{KIX}KI</em></div></div>'
H1_HTML = f'''<div class="p h1"><div class="hd"><div><span class="t">Dein Montag</span><span class="st">deine kleine KI-Agentur arbeitet</span></div><span class="pl g">{CK}3 erledigt</span></div>
<div class="tl">{hrow("09:00",I_BAR,"Analyse","Trends der Nische geprüft")}{hrow("10:00",I_TXT,"Texte","3 Captions geschrieben")}{hrow("10:30",I_CAL,"Planung","Woche eingeplant")}
<div class="sl"><small>11:00</small><div class="ev fr"><b>Frei</b><span>Zeit für dich</span></div></div></div></div>'''
H2_HTML = f'''<div class="p h1"><div class="hd"><div><span class="t">Deine kleine Agentur</span><span class="st">Montag, erledigt bis 11 Uhr</span></div></div>
<div class="tl">{hrow("09:00",I_BAR,"Analyse","Trends der Nische geprüft")}{hrow("10:00",I_TXT,"Texte & Design","Captions und Bilder fertig")}
<div class="sl"><small>11:00</small><div class="ev fr"><b>Frei</b><span>Zeit für Kunden oder Feierabend</span></div></div></div>
<div class="ft"><img src="deinpush-logo.svg" alt=""><span>ein Konto statt eines Teams</span><i>{CK}</i></div></div>'''
def hr2(icon, b): return f'<div class="rl"><span class="av">{icon}</span><b>{b}</b><i>{CK}</i></div>'
H3_HTML = f'''<div class="p h2"><div class="hd"><div><span class="t">Dein Montag</span><span class="st">mit deiner kleinen KI-Agentur</span></div>{KIP}</div>
<div class="cols"><div><div class="lb">ERLEDIGT VON DER KI</div>{hr2(I_BAR,"Analyse")}{hr2(I_TXT,"Texte")}{hr2(I_PEN,"Design")}{hr2(I_CAL,"Planung")}</div>
<div><div class="lb">DU</div><div class="fb"><span class="ck">{CK}</span><b>Ab 11 Uhr<br>frei</b><span>Zeit für Kunden, Training oder Feierabend</span></div></div></div></div>'''

VARIANTS9 = [
    ('Konkurrenz im Blick', [('D4', 'vorher', D4_HTML), ('D7', 'D4 überarbeitet: Play mittig mit Länge, Hinweis als Knopf mit Pfeil, KI-Symbol wie im Hero', D7_HTML)]),
    ('Content per KI · Foto-Varianten (KI-Symbol wie im Hero)', [
        ('E7.1', 'Foto mit Format-Etikett', e7(P1)), ('E7.2', 'Diashow: Zähler 1/5 und Punkte', e7(P2)),
        ('E7.3', 'Fotos als Stapel (mehrere Bilder)', e7(P3)), ('E7.4', 'Hook direkt auf dem Foto, KI-Plakette', e7(P4)),
        ('E7.5', 'Farbiger KI-Rahmen, „KI-Bild“ und Neu-erstellen-Knopf', e7(P5)),
    ]),
    ('Spart Zeit und Geld · G3 + G4 vereint', [
        ('H1', 'Montag: jede erledigte Aufgabe ist eine Rolle der KI-Agentur, dann frei', H1_HTML),
        ('H2', 'Wie H1 kompakter, unten „ein Konto statt eines Teams“', H2_HTML),
        ('H3', 'Zwei Spalten: links die vier Rollen erledigt, rechts „ab 11 Uhr frei“', H3_HTML),
    ]),
]
PAGE = [A_HTML, b1('pill'), C_HTML, D7_HTML, e7(P1), H1_HTML]

# =================== Runde 10 ===================
REELS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="5"/><path d="M3 8.5h18M8.5 3l3 5.5M14 3l3 5.5"/><path d="M10 12v5l4.5-2.5Z" fill="currentColor"/></svg>'
R10_CSS = '''
.d4 .th i.pv2{left:0;right:0;bottom:0;top:auto;width:auto;height:30px;margin:0;border-radius:0;background:linear-gradient(180deg,transparent,rgba(0,5,40,.7));color:#fff;display:flex;align-items:center;justify-content:flex-start;gap:4px;padding:0 6px;font-style:normal;font-weight:800;font-size:15px;box-shadow:none}
.d4 .th i.pv2 svg{width:12px;height:12px;margin:0}
.d4 .th i.pv3{left:auto;right:5px;top:5px;bottom:auto;width:26px;height:26px;margin:0;border-radius:8px;background:rgba(255,255,255,.95);color:#00053D;box-shadow:0 3px 8px -2px rgba(0,5,61,.35)}
.d4 .th i.pv3 svg{width:17px;height:17px;margin:0}
.d4 .th u.fmt{position:absolute;left:50%;bottom:-1px;transform:translateX(-50%);padding:3px 7px;border-radius:7px 7px 0 0;background:#fff;color:#0177FC;text-decoration:none;font-weight:800;font-size:13px;letter-spacing:.05em}
.h1 .eu2{display:flex;gap:5px;font-weight:800;font-size:30px;padding:8px 14px;border-radius:14px;background:#F5F7FB}.h1 .eu2 i{font-style:normal;color:#D5DAE4}.h1 .eu2 i.on{color:#16A34A}
'''
CSS = em(BASE + scope(A_CSS + B_CSS + C_CSS + D_CSS + E_CSS + F_CSS + R8_CSS + R9_CSS + R10_CSS))
PV = {
    'a': lambda dur: f'<i class="pv2">{PLAY}{dur}</i>',
    'b': lambda dur: f'<i class="pv3">{REELS}</i>',
    'c': lambda dur: '<u class="fmt">REEL</u>',
    'd': lambda dur: '',
}
def d10(kind):
    def row(img, h, fmt, plat, val, tr, dur, top=False):
        sub = f'{fmt}' if kind == 'a' else f'{fmt} · {dur}'
        return f'<div class="rw{" top" if top else ""}"><span class="th">{ph(img)}{PV[kind](dur)}</span><span class="tx"><b>{h}</b><small>{pi(plat)}{sub}</small></span><span class="st2"><b>{HEART}{val}</b><span class="pl {"g" if top else "gr"}">{TRD}{tr}</span></span></div>'
    return f'''<div class="p d4"><div class="hd"><div><span class="t">Top in deiner Nische</span><span class="st">Fitness · letzte 30 Tage</span></div>{KIP}</div>
<div class="tb"><span class="on">Reels</span><span>Karussell</span><span>Stories</span></div>
{row("lena","@fitlab.berlin","Morgenroutine","instagram","12,4 Tsd.","3,2×","0:28",True)}{row("mia","@studio.mira","3 Übungen","instagram","8.200","1,9×","0:41")}
<div class="kb"><span class="ic">{KIX}</span><span class="tx2"><small>KI-HINWEIS</small><b>Kurze Reels mit Frage am Anfang</b></span><span class="go">{CHR}</span></div></div>'''
# E10 = E7.5 mit echtem Story-Foto
E10_HTML = f'''<div class="p e4"><div class="hd"><div><span class="t">Entwurf · Outfit des Tages</span><span class="st">von der KI vorbereitet</span></div>{KIP}</div>
<div class="bd"><div class="gl"><div class="im">{ph("outfit")}</div><span class="kb2">{KIX}KI-Bild</span><span class="rg">{RLD}</span></div><div class="rt">
<div class="fd"><small>{KIX}HOOK</small><p>Pink von Kopf bis Fuß? 💗</p></div>
<div class="fd on"><small>{KIX}TEXT</small><p>Leinenhose, Baby-Tee, Sneaker. Mein Sommerlook für jeden Tag<i></i></p></div>
<div class="hs"><span>#ootd</span><span>#sommerlook</span><span>#pink</span></div></div></div>
<div class="bts"><div class="btn gh">Speichern</div><div class="btn">{CAL2}Einplanen</div></div></div>'''
def h2x(right):
    return f'''<div class="p h1"><div class="hd"><div><span class="t">Deine kleine Agentur</span><span class="st">Montag, erledigt bis 11 Uhr</span></div>{right}</div>
<div class="tl">{hrow("09:00",I_BAR,"Analyse","Trends der Nische geprüft")}{hrow("10:00",I_TXT,"Texte & Design","Captions und Bilder fertig")}
<div class="sl"><small>11:00</small><div class="ev fr"><b>Frei</b><span>Zeit für Kunden oder Feierabend</span></div></div></div>
<div class="ft"><img src="deinpush-logo.svg" alt=""><span>ein Konto statt eines Teams</span><i>{CK}</i></div></div>'''
H2E_HTML = h2x('<span class="eu2"><i class="on">€</i><i>€</i><i>€</i><i>€</i></span>')
H2B_HTML = h2x(f'<span class="pl g">{CK}2 erledigt</span>')
VARIANTS10 = [
    ('Konkurrenz im Blick · Play-Symbol', [('D7', 'vorher', D7_HTML), ('D7a', 'Leiste unten im Bild: ▶ 0:28 (wie Reels-Vorschau)', d10('a')), ('D7b', 'Reels-Symbol oben rechts im Bild', d10('b')), ('D7c', 'Kein Play, kleines Etikett „REEL“ am unteren Rand', d10('c'))]),
    ('Content per KI', [('E7.5', 'mit deinem Foto, Text passend zum Outfit', E10_HTML)]),
    ('Spart Zeit und Geld', [('H2€', 'H2, oben rechts €-Stufen (1 grün, 3 grau)', H2E_HTML), ('H2✓', 'H2, oben rechts Abzeichen wie in H1', H2B_HTML)]),
]
PAGE = [A_HTML, b1('pill'), C_HTML, d10('d'), E10_HTML, H2B_HTML]
