S3=open('/home/claude/gen/login3.py').read()
exec(S3.split('\nV=[')[0])
CSS6=S3.split("CSS6='''")[1].split("'''")[0]
LK='<svg class="lk" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
RL='<svg class="rl" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M19.5 4.5v4h-4"/></svg>'
BK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>'
FW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'
DOTS='<span class="dts"><i></i><i></i><i></i></span>'
FAVI='<span class="fv"><img src="deinpush-logo.svg" alt=""></span>'
TB={
'a':f'<div class="tb4 ta">{DOTS}<span class="u4">{LK}<b>dein-push.de</b>{RL}</span><span></span></div>',
'b':f'<div class="tb4 tbr">{DOTS}<span class="nv">{BK}{FW}</span><span class="u4">{LK}<b>dein-push.de</b><em>/verbinden</em></span><span class="rr">{RL}</span></div>',
'c':f'<div class="tb4 tc">{DOTS}<span class="u4">{FAVI}<b>dein-push.de</b><span class="sep"></span>{RL}</span><span></span></div>',
'd':f'<div class="tb4 td">{DOTS}<span class="u4">{LK}<b>dein-push<i>.de</i></b></span><span class="rr">{RL}</span></div>',
'e':f'<div class="tb4 te"><div class="tr">{DOTS}<span class="tab4">{FAVI}Konto verbinden<i>×</i></span></div><div class="ar"><span class="nv">{BK}{FW}{RL}</span><span class="u4">{LK}<b>dein-push.de</b><em>/verbinden</em></span></div></div>',
'f':f'<div class="tb4 tf">{DOTS}<span class="u4">{LK}<b>dein-push.de</b></span><span class="rr">{RL}</span></div>',
}
def fr4(k,cls=''):
    return f'<div class="fr3 fr4 v{k}">{TB[k]}<div class="in3">{md3()}</div></div>'
V=[('Safari-Stil: breite Leiste, Symbol in der Leiste','a'),('Chrome-Stil: Pfeile, Pfad grau','b'),('Favicon + Trennstrich + Neu laden','c'),('Domain zweifarbig, Symbol rechts','d'),('Mit Tab oben und Adresszeile','e'),('Ganz ruhig: ohne Feld, nur Text','f')]
CSS7='''.tb4{display:grid;grid-template-columns:56px 1fr 56px;align-items:center;height:30px;padding:0 8px}.tb4 .lk{width:8px;height:8px;color:#16A34A;flex:none}.tb4 .rl{width:10px;height:10px;color:#8E97AA;flex:none}.tb4 b{font:600 9px/1 var(--font);letter-spacing:.01em;color:#1F2638}.tb4 b+em{margin-left:-4px}.tb4 em{font:500 9px/1 var(--font);font-style:normal;color:#9AA3B5}.rr{justify-self:end;display:grid;place-items:center;width:20px;height:20px;border-radius:6px}.rr .rl{width:10px}
.u4{justify-self:center;display:inline-flex;align-items:center;gap:5px;height:20px;padding:0 9px;border-radius:7px;background:#F2F4F8}
.ta .u4{justify-self:stretch;justify-content:center;position:relative;margin:0 4px}.ta .u4 .rl{position:absolute;right:8px}
.tbr{grid-template-columns:auto auto 1fr auto;gap:10px}.nv{display:inline-flex;gap:4px;color:#A3ABBC}.nv svg{width:10px;height:10px}.nv svg+svg{color:#CDD3DE}.tbr .u4{justify-self:stretch;justify-content:flex-start;padding-left:8px}.tbr .u4 b{margin-left:1px}
.fv{display:inline-block;flex:none;width:10px;height:13px;overflow:hidden}.fv img{display:block;height:13px;width:auto;max-width:none}.tc .u4{gap:6px;padding:0 6px 0 7px;box-shadow:inset 0 0 0 1px #E6EAF1;background:#fff}.tc .fv+b{margin-left:-2px}.sep{width:1px;height:10px;background:#E3E7EE;margin:0 1px}
.td b i{font-style:normal;color:#9AA3B5;font-weight:500}.td .u4{padding:0 10px 0 8px}
.te{display:block;height:auto;padding:0}.te .tr{display:flex;align-items:flex-end;gap:12px;height:26px;padding:0 10px;background:#F4F6F9;border-radius:18px 18px 0 0;margin:0 -6px}.te .tr .dts{align-self:center}.tab4{display:inline-flex;align-items:center;gap:5px;height:19px;padding:0 8px;border-radius:7px 7px 0 0;background:#fff;font:600 8.5px/1 var(--font);color:#1F2638}.tab4 i{margin-left:4px;font-style:normal;color:#A3ABBC;font-size:9px}.te .ar{display:flex;align-items:center;gap:8px;height:26px;padding:0 4px}.te .nv{gap:6px}.te .nv .rl{color:#A3ABBC;width:10px}.te .u4{flex:1;justify-content:flex-start;height:18px}
.fr4.ve{height:262px}.fr4.ve .in3{height:206px}.fr4.ve .md3{padding-top:13px;padding-bottom:11px}.fr4.ve .bs3{margin-top:12px}.fr4.ve .sb3{margin-top:6px}
.tf .u4{background:none;padding:0}.tf{border-bottom:1px solid #F0F2F6;margin:0 -6px;padding:0 14px}.tf .u4 b{font-size:9.5px}.fr4.vf .in3{margin-top:6px}.fr4.vf{height:262px}.fr4.vf .in3{height:220px}'''
body='<section class="vx"><div class="wrap"><div class="lab"><b>Karte 3 · Sichere Anbindung</b> · 3X.2.5.5 weiter: Adressleiste in sechs Varianten</div><div class="g6">'+''.join(f'<article class="cd6"><div class="art6"><div class="stg"><div class="s0">{fr4(k)}</div></div></div><span class="wl2">3X.2.5.5.{i+1} · {t}</span></article>' for i,(t,k) in enumerate(V))+'</div></div></section>'
html=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>DeinPush – Adressleiste</title>
<link rel="stylesheet" href="shared/base.css?v=x4"><link rel="stylesheet" href="themes/deinpush.css?v=x4"><link rel="stylesheet" href="shared/variants.css?v=x4"><style>{CSS}{LAYS}.art6 .stg>div.s0{{position:relative;width:400px;height:280px;margin-top:0}}{CSSL}{CSS5}{CSS6}{CSS7}</style></head><body>
<div class="vhead"><h1>3X.2.5.5 · Adressleiste verbessert</h1><p>Sechs Varianten der Adressleiste, das Fenster darunter bleibt gleich. Bitte 3X.2.5.5.1–6 wählen.</p></div>{body}<div style="height:60px"></div>{FIT}</body></html>'''
open(R+'darum-3x255.html','w').write(html);print('ok')
