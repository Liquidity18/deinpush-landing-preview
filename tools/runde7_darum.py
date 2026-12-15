# Darum-Karten als echtes HTML (scharf auf jedem Bildschirm).
# Maße sind auf eine 800 × 560 große Fläche geschrieben (px) und werden beim
# Erzeugen in em umgerechnet: 1em = 1/50 der Kartenbreite (Container-Einheit).

import re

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
.wa .btn{display:flex;align-items:center;justify-content:center;gap:12px;height:76px;border-radius:20px;background:#0177FC;color:#fff;font-weight:800;font-size:27px;box-shadow:0 16px 30px -14px rgba(1,119,252,.75)}
.wa .btn svg{width:26px;height:26px}
'''

# ---------- A · Planung ohne Chaos ----------
A_CSS = '''
.a1{left:56px;top:52px;width:688px;height:560px;padding:34px 36px}
.a1 .seg{display:flex;gap:4px;padding:6px;border-radius:18px;background:#F1F4F9}
.a1 .seg span{width:58px;height:46px;display:grid;place-items:center;border-radius:13px;font-weight:700;font-size:21px;color:#8A92A8}
.a1 .seg .on{background:#fff;color:#0177FC;box-shadow:0 3px 8px rgba(10,40,110,.12)}
.a1 .hr{margin:26px 0 22px}
.a1 .dy{display:grid;grid-template-columns:76px minmax(0,1fr);gap:16px}
.a1 .dl small{display:block;font-weight:800;font-size:20px;letter-spacing:.06em;color:#0177FC}
.a1 .dl b{display:block;margin-top:4px;font-weight:800;font-size:44px;line-height:1}
.a1 .dy.fd .dl small,.a1 .dy.fd .dl b{color:#9AA2B6}
.a1 .ev{position:relative;display:flex;align-items:center;gap:18px;padding:18px 22px 18px 30px;border-radius:22px;background:#F6F8FC}
.a1 .ev+.ev,.a1 .nw+.ev{margin-top:12px}
.a1 .ev::before{content:"";position:absolute;left:12px;top:18px;bottom:18px;width:6px;border-radius:4px;background:#C9D3E5}
.a1 .ev .ic{flex:none;width:58px;height:58px;border-radius:16px;background:#fff;display:grid;place-items:center;box-shadow:0 0 0 2px #EAEEF5}
.a1 .ev .ic img{width:32px;height:32px}
.a1 .ev .tx{flex:1;min-width:0}
.a1 .ev b{display:block;font-weight:800;font-size:26px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.a1 .ev em{display:block;margin-top:6px;font-style:normal;font-weight:600;font-size:21px;color:#7D849B}
.a1 .ev.dn b{color:#7D849B}.a1 .ev.dn::before{background:#9FD9B6}
.a1 .ev.on{background:#EAF2FE;box-shadow:inset 0 0 0 2px #C6DCFD}.a1 .ev.on::before{background:#0177FC}.a1 .ev.on b{color:#0B4FB8}
.a1 .nw{display:flex;align-items:center;gap:0;margin:14px 0 2px}
.a1 .nw i{width:20px;height:20px;border-radius:50%;background:#0177FC;box-shadow:0 0 0 7px rgba(1,119,252,.18)}
.a1 .nw u{flex:1;height:4px;background:#0177FC;border-radius:3px}
.a1 .nw span{padding:7px 12px;border-radius:10px;background:#0177FC;color:#fff;font-weight:800;font-size:19px}
.a1 .dy.fd{margin-top:20px;padding-top:20px;border-top:2px solid #EEF1F6;opacity:.75}
'''
A_HTML = f'''<div class="p a1"><div class="hd"><span class="t">Diese Woche</span><div class="seg"><span>Mi</span><span class="on">Do</span><span>Fr</span><span>Sa</span></div></div><div class="hr"></div>
<div class="dy"><div class="dl"><small>DO</small><b>14</b></div><div>
<div class="ev dn"><span class="ic"><img src="instagram-a.svg" alt=""></span><span class="tx"><b>Reel · Workout</b><em>16:00</em></span><span class="pl g">{CK}Gepostet</span></div>
<div class="nw"><i></i><u></u><span>17:42</span></div>
<div class="ev on"><span class="ic"><img src="tiktok-a.svg" alt=""></span><span class="tx"><b>Karussell · Café-Test</b><em>19:30</em></span><span class="pl bf">Geplant</span></div>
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
<div class="ch">{CHART}<div class="tip">{ph("anna")}<div><b>Reel · Café-Test</b><small>dein stärkster Beitrag</small></div></div></div>
<div class="ax"><span>Mo</span><span>Di</span><span>Mi</span><span>Do</span><span class="on">Fr</span><span>Sa</span><span>So</span></div></div>'''

# ---------- C · Sichere Anbindung ----------
C_CSS = '''
.c1{left:44px;top:28px;width:712px;height:560px;padding:0 18px 18px;border-radius:30px}
.c1 .bar{display:grid;grid-template-columns:90px 1fr 90px;align-items:center;height:70px}
.c1 .bar .dt{display:flex;gap:10px}.c1 .bar .dt i{width:16px;height:16px;border-radius:50%;background:#E1E6EF}
.c1 .url{justify-self:center;display:flex;align-items:center;gap:12px;height:48px;padding:0 18px;border-radius:14px;background:#F3F5F9;font-weight:700;font-size:21px}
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
C_HTML = f'''<div class="p c1"><div class="bar"><span class="dt"><i></i><i></i><i></i></span><span class="url"><span class="lk">{LOCK}</span>dein-push.de<span class="rl">{RELOAD}</span></span><span></span></div>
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
