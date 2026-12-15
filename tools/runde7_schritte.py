# Varianten für die Schritt-Bilder 02, 03, 05, 06 (echtes HTML, wie auf der Seite).
from runde7_darum import CK, SP, HEART, UP, CHEV, PLAY, ARROW, curve

CM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M4 5.5h16v10H9l-5 4Z"/></svg>'
BM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M6 4h12v16l-6-4-6 4Z"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>'
CLK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>'
EYE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="3"/></svg>'
Q = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M9.2 9a3 3 0 1 1 4.3 2.7c-.9.5-1.5 1.2-1.5 2.3M12 17.5v.01"/></svg>'
FIRE = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5c.6 3.3 4.8 5.6 4.8 10.6a4.8 4.8 0 0 1-9.6 0c0-2 .9-3.4 2-4.4.1 1.5.8 2.4 1.8 2.8C10.5 8.6 11 5.5 12 2.5Z"/></svg>'
CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'

def pi(n, c='pi'): return f'<img class="{c}" src="{n}-a.svg" alt="">'
def ph(n, c=''): return f'<img class="{c}" src="people/{n}.webp" alt="">'

CSS = '''
#fl-ablauf .ui:has(> .v7){background:none;box-shadow:none;border:0;padding:0;width:100%;max-width:350px}
#fl-ablauf .ui .v7{width:100%;max-width:350px;padding:18px;border-radius:20px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 22px 44px -26px rgba(0,16,75,.45);font:600 13px/1.3 var(--font);color:#00053D;text-align:left}
#fl-ablauf .ui .v7 *{box-sizing:border-box}
#fl-ablauf .ui .v7 img{display:block}
#fl-ablauf .ui .v7 .h{display:flex;align-items:center;justify-content:space-between;gap:10px}
#fl-ablauf .ui .v7 .h b{font:800 15px/1.2 var(--font);letter-spacing:-.01em}
#fl-ablauf .ui .v7 .h small{display:block;margin-top:3px;font:500 11.5px/1.2 var(--font);color:#7D849B}
#fl-ablauf .ui .v7 .tg{display:inline-flex;align-items:center;gap:4px;flex:none;padding:5px 9px;border-radius:99px;font:800 11px/1 var(--font)}
#fl-ablauf .ui .v7 .tg svg{width:11px;height:11px}
#fl-ablauf .ui .v7 .b{background:#EAF2FE;color:#0177FC}#fl-ablauf .ui .v7 .g{background:#E6F6EC;color:#16A34A}#fl-ablauf .ui .v7 .gr{background:#F1F3F7;color:#6E7890}#fl-ablauf .ui .v7 .bf{background:#0177FC;color:#fff}
#fl-ablauf .ui .v7 .pi{width:14px;height:14px;border-radius:4px}
#fl-ablauf .ui .v7 .hr{height:1px;background:#EEF1F6;margin:12px 0}
#fl-ablauf .ui .v7 .bt{display:flex;align-items:center;justify-content:center;gap:7px;height:40px;margin-top:14px;border-radius:11px;background:#0177FC;color:#fff;font:800 13px/1 var(--font)}
#fl-ablauf .ui .v7 .bt svg{width:14px;height:14px}
#fl-ablauf .ui .v7 .bt.gh{background:#F1F4F9;color:#00053D}
#fl-ablauf .ui .v7 .mu{color:#7D849B;font-weight:500}
#fl-ablauf .ui .v7 .note{margin-top:10px;font:500 10.5px/1.3 var(--font);color:#9AA2B6;text-align:center}

/* 2B Remix */
#fl-ablauf .ui .r2b .pr{display:grid;grid-template-columns:1fr 34px 1fr;align-items:center;gap:6px;margin-top:14px}
#fl-ablauf .ui .r2b .pc{border-radius:14px;padding:6px;background:#fff;box-shadow:0 0 0 1px #E6EAF2}
#fl-ablauf .ui .r2b .pc.me{box-shadow:0 0 0 2px #0177FC,0 12px 24px -14px rgba(1,119,252,.6)}
#fl-ablauf .ui .r2b .pc .im{position:relative;height:150px;border-radius:10px;overflow:hidden}
#fl-ablauf .ui .r2b .pc .im img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r2b .pc .im span{position:absolute;left:7px;top:7px;padding:4px 7px;border-radius:7px;background:rgba(255,255,255,.94);font:800 10px/1 var(--font)}
#fl-ablauf .ui .r2b .pc.me .im span{background:#0177FC;color:#fff}
#fl-ablauf .ui .r2b .pc b{display:block;margin:8px 3px 3px;font:800 12px/1.2 var(--font);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#fl-ablauf .ui .r2b .pc small{display:flex;align-items:center;gap:4px;margin:0 3px 2px;font:700 10.5px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r2b .pc small svg{width:11px;height:11px;color:#F2456B}
#fl-ablauf .ui .r2b .ar{width:34px;height:34px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center;box-shadow:0 0 0 5px #EAF2FE}#fl-ablauf .ui .r2b .ar svg{width:16px;height:16px}
#fl-ablauf .ui .r2b .ki{display:flex;gap:8px;margin-top:12px;padding:10px 11px;border-radius:12px;background:#F5F8FD;font:500 11.5px/1.4 var(--font);color:#3A4260}#fl-ablauf .ui .r2b .ki svg{flex:none;width:14px;height:14px;color:#0177FC;margin-top:1px}

/* 2C Vergleich */
#fl-ablauf .ui .r2c .rw{display:flex;align-items:center;gap:10px;padding:9px 8px;border-radius:12px}
#fl-ablauf .ui .r2c .rw img{width:32px;height:32px;border-radius:50%;object-fit:cover;flex:none}
#fl-ablauf .ui .r2c .rw .tx{flex:1;min-width:0}
#fl-ablauf .ui .r2c .rw b{display:block;font:700 12px/1.2 var(--font)}
#fl-ablauf .ui .r2c .br{display:block;height:7px;margin-top:6px;border-radius:5px;background:#EEF2F8;overflow:hidden}#fl-ablauf .ui .r2c .br i{display:block;height:100%;border-radius:5px;background:#9EC3FB}
#fl-ablauf .ui .r2c .rw em{font:800 13px/1 var(--font);font-style:normal;width:40px;text-align:right}
#fl-ablauf .ui .r2c .rw.top .br i{background:#0177FC}
#fl-ablauf .ui .r2c .rw.me{background:#F3F8FF;box-shadow:inset 0 0 0 1.5px #BFD7FC}#fl-ablauf .ui .r2c .rw.me .br i{background:#00053D}
#fl-ablauf .ui .r2c .ki{display:flex;gap:8px;margin-top:10px;padding:10px 11px;border-radius:12px;background:#0177FC;color:#fff;font:600 11.5px/1.4 var(--font)}#fl-ablauf .ui .r2c .ki svg{flex:none;width:14px;height:14px;margin-top:1px}

/* 2D Profil-Raster */
#fl-ablauf .ui .r2d .pf{display:flex;align-items:center;gap:10px}
#fl-ablauf .ui .r2d .pf img{width:40px;height:40px;border-radius:50%;object-fit:cover}
#fl-ablauf .ui .r2d .pf .tx{flex:1}
#fl-ablauf .ui .r2d .gd{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;margin-top:12px}
#fl-ablauf .ui .r2d .gd span{position:relative;aspect-ratio:3/4;border-radius:8px;overflow:hidden}
#fl-ablauf .ui .r2d .gd img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r2d .gd span.lo img{opacity:.4;filter:grayscale(.5)}
#fl-ablauf .ui .r2d .gd span.top{box-shadow:0 0 0 2.5px #0177FC}
#fl-ablauf .ui .r2d .gd em{position:absolute;left:5px;bottom:5px;display:flex;align-items:center;gap:3px;padding:3px 5px;border-radius:6px;background:#0177FC;color:#fff;font:800 9.5px/1 var(--font);font-style:normal}#fl-ablauf .ui .r2d .gd em svg{width:9px;height:9px}

/* 3B Warteschlange */
#fl-ablauf .ui .r3b .sg{display:flex;gap:4px;margin-top:12px}#fl-ablauf .ui .r3b .sg i{flex:1;height:6px;border-radius:4px;background:#EEF2F8;overflow:hidden}#fl-ablauf .ui .r3b .sg i b{display:block;height:100%;background:#0177FC}
#fl-ablauf .ui .r3b .rw{display:flex;align-items:center;gap:11px;padding:9px 8px;border-radius:13px}
#fl-ablauf .ui .r3b .rw+.rw{margin-top:4px}
#fl-ablauf .ui .r3b .th{position:relative;flex:none;width:42px;height:54px}
#fl-ablauf .ui .r3b .th img{width:100%;height:100%;border-radius:9px;object-fit:cover}
#fl-ablauf .ui .r3b .th u{position:absolute;left:50%;bottom:-5px;transform:translateX(-50%);padding:2px 5px;border-radius:5px;background:#fff;color:#0177FC;font:800 7.5px/1.2 var(--font);text-decoration:none;letter-spacing:.04em;box-shadow:0 2px 6px rgba(16,40,90,.18);white-space:nowrap}
#fl-ablauf .ui .r3b .tx{flex:1;min-width:0}
#fl-ablauf .ui .r3b .tx b{display:block;font:700 12.5px/1.2 var(--font)}
#fl-ablauf .ui .r3b .tx small{display:flex;align-items:center;gap:4px;margin-top:5px;font:500 10.5px/1 var(--font);color:#7D849B}
#fl-ablauf .ui .r3b .rw.on{background:#F3F8FF;box-shadow:inset 0 0 0 1.5px #BFD7FC}
#fl-ablauf .ui .r3b .mb{height:5px;margin-top:7px;border-radius:4px;background:#DCE8FB;overflow:hidden}#fl-ablauf .ui .r3b .mb i{display:block;width:60%;height:100%;background:#0177FC;border-radius:4px}
#fl-ablauf .ui .r3b .rw.w{opacity:.6}
#fl-ablauf .ui .r3b .tg svg{width:10px;height:10px}

/* 3C Diashow-Editor */
#fl-ablauf .ui .r3c .pv{position:relative;height:190px;margin-top:12px;border-radius:14px;overflow:hidden}
#fl-ablauf .ui .r3c .pv img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r3c .pv::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,rgba(0,5,40,.7))}
#fl-ablauf .ui .r3c .pv b{position:absolute;left:14px;bottom:14px;z-index:1;color:#fff;font:800 17px/1.15 var(--font)}
#fl-ablauf .ui .r3c .pv span{position:absolute;right:10px;top:10px;z-index:1;padding:5px 8px;border-radius:8px;background:rgba(0,5,40,.6);color:#fff;font:700 10px/1 var(--font)}
#fl-ablauf .ui .r3c .st{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:8px}
#fl-ablauf .ui .r3c .st span{position:relative;aspect-ratio:4/5;border-radius:8px;overflow:hidden;background:#F1F4F9}
#fl-ablauf .ui .r3c .st img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r3c .st span.on{box-shadow:0 0 0 2px #0177FC}
#fl-ablauf .ui .r3c .st span.gen{background:linear-gradient(110deg,#E8F0FD 30%,#F6F9FF 50%,#E8F0FD 70%);display:grid;place-items:center;color:#0177FC}#fl-ablauf .ui .r3c .st span.gen svg{width:14px;height:14px}
#fl-ablauf .ui .r3c .st span.em{box-shadow:inset 0 0 0 1.5px #E1E6EF;background:#fff}
#fl-ablauf .ui .r3c .ph{display:flex;gap:6px;margin-top:12px}
#fl-ablauf .ui .r3c .ph span{flex:1;display:flex;align-items:center;justify-content:center;gap:5px;height:30px;border-radius:9px;font:700 11px/1 var(--font)}
#fl-ablauf .ui .r3c .ph svg{width:11px;height:11px}
#fl-ablauf .ui .r3c .ph .d{background:#E6F6EC;color:#16A34A}#fl-ablauf .ui .r3c .ph .a{background:#0177FC;color:#fff}#fl-ablauf .ui .r3c .ph .w{background:#F1F4F9;color:#9AA2B6}
#fl-ablauf .ui .sp{display:inline-block;width:10px;height:10px;border-radius:50%;border:2px solid currentColor;border-right-color:transparent}

/* 3D Vorlagen */
#fl-ablauf .ui .r3d .gd{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px}
#fl-ablauf .ui .r3d .cd{position:relative;padding:5px;border-radius:13px;box-shadow:0 0 0 1px #E6EAF2}
#fl-ablauf .ui .r3d .cd .im{position:relative;height:120px;border-radius:9px;overflow:hidden;background:#EEF3FB}
#fl-ablauf .ui .r3d .cd .im img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r3d .cd .im i{position:absolute;left:6px;right:6px;bottom:6px;padding:5px;border-radius:6px;background:rgba(255,255,255,.94);font:800 8.5px/1.15 var(--font);font-style:normal;color:#00053D}
#fl-ablauf .ui .r3d .cd b{display:block;margin:7px 2px 1px;font:700 11px/1.2 var(--font)}
#fl-ablauf .ui .r3d .cd small{display:flex;align-items:center;gap:3px;margin:0 2px 2px;font:600 9.5px/1 var(--font);color:#16A34A}#fl-ablauf .ui .r3d .cd small svg{width:10px;height:10px}
#fl-ablauf .ui .r3d .cd.on{box-shadow:0 0 0 2px #0177FC}
#fl-ablauf .ui .r3d .cd.on u{position:absolute;right:-6px;top:-6px;width:22px;height:22px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center;box-shadow:0 0 0 3px #fff}#fl-ablauf .ui .r3d .cd.on u svg{width:11px;height:11px}

/* 5B Balken */
#fl-ablauf .ui .v7 .dd{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 8px;border-radius:9px;box-shadow:inset 0 0 0 1px #E1E7F1;font:700 11.5px/1 var(--font)}#fl-ablauf .ui .v7 .dd>svg{width:12px;height:12px;color:#7D849B}
#fl-ablauf .ui .r5b .kp{display:flex;align-items:center;gap:8px;margin-top:12px}#fl-ablauf .ui .r5b .kp b{font:800 28px/1 var(--font);letter-spacing:-.02em}
#fl-ablauf .ui .r5b .bs{position:relative;display:flex;align-items:flex-end;gap:7px;height:120px;margin-top:40px}
#fl-ablauf .ui .r5b .bs i{flex:1;border-radius:7px 7px 4px 4px;background:#DCE8FB}
#fl-ablauf .ui .r5b .bs i.on{background:#0177FC}
#fl-ablauf .ui .r5b .tp{position:absolute;left:calc(4.5 / 7 * 100%);top:-26px;transform:translateX(-50%);display:flex;align-items:center;gap:6px;padding:5px 8px 5px 5px;border-radius:9px;background:#00053D;color:#fff;font:700 10.5px/1 var(--font);white-space:nowrap}
#fl-ablauf .ui .r5b .tp img{width:20px;height:20px;border-radius:5px;object-fit:cover}
#fl-ablauf .ui .r5b .ax{display:flex;gap:7px;margin-top:7px}#fl-ablauf .ui .r5b .ax span{flex:1;text-align:center;font:700 10px/1 var(--font);color:#9AA2B6}#fl-ablauf .ui .r5b .ax .on{color:#0177FC}

/* 5C Ranking */
#fl-ablauf .ui .r5c .rw{display:flex;align-items:center;gap:11px;padding:10px 0}
#fl-ablauf .ui .r5c .rw+.rw{border-top:1px solid #F0F2F7}
#fl-ablauf .ui .r5c .rw>i{flex:none;width:20px;font:800 13px/1 var(--font);font-style:normal;color:#9AA2B6}
#fl-ablauf .ui .r5c .rw.top>i{color:#0177FC}
#fl-ablauf .ui .r5c .rw img{flex:none;width:38px;height:48px;border-radius:8px;object-fit:cover}
#fl-ablauf .ui .r5c .tx{flex:1;min-width:0}#fl-ablauf .ui .r5c .tx b{display:block;font:700 12.5px/1.2 var(--font)}
#fl-ablauf .ui .r5c .br{display:flex;align-items:center;gap:7px;margin-top:7px}#fl-ablauf .ui .r5c .br u{height:7px;border-radius:5px;background:#9EC3FB}#fl-ablauf .ui .r5c .rw.top .br u{background:#0177FC}
#fl-ablauf .ui .r5c .br em{font:700 10.5px/1 var(--font);font-style:normal;color:#7D849B}

/* 5D Kennzahlen */
#fl-ablauf .ui .r5d .gd{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
#fl-ablauf .ui .r5d .kc{padding:11px 12px;border-radius:13px;background:#F6F8FC}
#fl-ablauf .ui .r5d .kc small{display:flex;align-items:center;gap:5px;font:600 10.5px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r5d .kc small svg{width:12px;height:12px}
#fl-ablauf .ui .r5d .kc b{display:block;margin-top:8px;font:800 20px/1 var(--font);letter-spacing:-.01em}
#fl-ablauf .ui .r5d .kc .ln{display:flex;align-items:flex-end;justify-content:space-between;margin-top:6px}
#fl-ablauf .ui .r5d .kc svg.sk{width:56px;height:22px}
#fl-ablauf .ui .r5d .kc em{font:800 10.5px/1 var(--font);font-style:normal;color:#16A34A}
#fl-ablauf .ui .r5d .kc.on{background:#EAF2FE;box-shadow:inset 0 0 0 1.5px #BFD7FC}
#fl-ablauf .ui .r5d .bz{display:flex;align-items:center;gap:8px;margin-top:10px;padding:10px 12px;border-radius:12px;background:#00053D;color:#fff;font:700 12px/1 var(--font)}#fl-ablauf .ui .r5d .bz svg{width:14px;height:14px;color:#7DB4FF}

/* 6B Zusammenfassung */
#fl-ablauf .ui .r6b .in{display:flex;align-items:flex-start;gap:10px;padding:10px 0}
#fl-ablauf .ui .r6b .in+.in{border-top:1px solid #F0F2F7}
#fl-ablauf .ui .r6b .in i{flex:none;width:30px;height:30px;border-radius:9px;display:grid;place-items:center}#fl-ablauf .ui .r6b .in i svg{width:15px;height:15px}
#fl-ablauf .ui .r6b .in b{display:block;font:700 12.5px/1.25 var(--font)}#fl-ablauf .ui .r6b .in small{display:block;margin-top:3px;font:500 11px/1.3 var(--font);color:#7D849B}
#fl-ablauf .ui .r6b .i1{background:#FFF1E6;color:#F27A1A}#fl-ablauf .ui .r6b .i2{background:#EAF2FE;color:#0177FC}#fl-ablauf .ui .r6b .i3{background:#E6F6EC;color:#16A34A}

/* 6C Chat */
#fl-ablauf .ui .r6c .ms{display:flex;gap:9px;margin-top:12px}
#fl-ablauf .ui .r6c .ms .ai{flex:none;width:30px;height:30px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center}#fl-ablauf .ui .r6c .ms .ai svg{width:15px;height:15px}
#fl-ablauf .ui .r6c .ms p{margin:0;padding:10px 12px;border-radius:4px 14px 14px 14px;background:#F3F6FB;font:500 12px/1.45 var(--font);color:#232A45}
#fl-ablauf .ui .r6c .ms p b{font-weight:800}
#fl-ablauf .ui .r6c .ch{display:flex;flex-direction:column;gap:6px;margin:10px 0 0 39px}
#fl-ablauf .ui .r6c .ch span{display:flex;align-items:center;gap:8px;padding:9px 10px;border-radius:11px;box-shadow:inset 0 0 0 1px #E1E7F1;font:700 11.5px/1.2 var(--font)}
#fl-ablauf .ui .r6c .ch span i{flex:none;width:16px;height:16px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #C9D2E4}
#fl-ablauf .ui .r6c .ch span.on{background:#F3F8FF;box-shadow:inset 0 0 0 1.5px #0177FC;color:#0B4FB8}#fl-ablauf .ui .r6c .ch span.on i{box-shadow:none;background:#0177FC;color:#fff;display:grid;place-items:center}#fl-ablauf .ui .r6c .ch span.on i svg{width:9px;height:9px}
#fl-ablauf .ui .r6c .bt{margin-left:39px}

/* 6D Vorschläge */
#fl-ablauf .ui .r6d .rw{display:flex;align-items:center;gap:10px;padding:10px;border-radius:13px;box-shadow:inset 0 0 0 1px #E8ECF3}
#fl-ablauf .ui .r6d .rw+.rw{margin-top:7px}
#fl-ablauf .ui .r6d .rw img{flex:none;width:38px;height:38px;border-radius:9px;object-fit:cover}
#fl-ablauf .ui .r6d .rw .tx{flex:1;min-width:0}#fl-ablauf .ui .r6d .rw b{display:block;font:700 12.5px/1.2 var(--font)}
#fl-ablauf .ui .r6d .rw small{display:flex;align-items:center;gap:4px;margin-top:4px;font:600 10.5px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r6d .rw small svg{width:11px;height:11px}
#fl-ablauf .ui .r6d .ad{flex:none;width:30px;height:30px;border-radius:9px;display:grid;place-items:center;background:#F1F4F9;color:#00053D}#fl-ablauf .ui .r6d .ad svg{width:14px;height:14px}
#fl-ablauf .ui .r6d .rw.on{background:#F3F8FF;box-shadow:inset 0 0 0 1.5px #0177FC}#fl-ablauf .ui .r6d .rw.on .ad{background:#0177FC;color:#fff}
#fl-ablauf .ui .r6d .ki{display:flex;gap:8px;margin-top:12px;font:500 11px/1.4 var(--font);color:#5D6680}#fl-ablauf .ui .r6d .ki svg{flex:none;width:13px;height:13px;color:#0177FC;margin-top:1px}
'''

def H(t, s, tag): return f'<div class="h"><span><b>{t}</b><small>{s}</small></span>{tag}</div>'
KI = f'<span class="tg b">{SP}KI</span>'

S2B = f'''<div class="v7 r2b">{H("Ideen-Remix","Was bei anderen funktioniert, in deinem Stil",KI)}
<div class="pr"><div class="pc"><div class="im">{ph("lena")}<span>Original</span></div><b>@fitlab.berlin</b><small>{HEART}12,4 Tsd.</small></div>
<span class="ar">{ARROW}</span>
<div class="pc me"><div class="im">{ph("sophie")}<span>Deine Version</span></div><b>Morgenroutine, 30 Sek.</b><small style="color:#0177FC">{SP}Entwurf fertig</small></div></div>
<div class="ki">{SP}<span>Gleicher Aufbau, neuer Text und eigene Bilder. Nichts wird kopiert.</span></div>
<div class="bt">{CK} Als Entwurf speichern</div></div>'''

def r2c(img, h, w, v, cls=''): return f'<div class="rw {cls}">{ph(img)}<span class="tx"><b>{h}</b><span class="br"><i style="width:{w}%"></i></span></span><em>{v}</em></div>'
S2C = f'''<div class="v7 r2c">{H("Engagement-Rate","Deine Nische · letzte 30 Tage",KI)}<div class="hr"></div>
{r2c("lena","@fitlab.berlin",92,"6,8 %","top")}{r2c("jonas","@studio.mira",58,"4,1 %")}{r2c("sophie","Du",34,"2,3 %","me")}
<div class="ki">{SP}<span>Die Top-Reels starten mit einer Frage. Probier das in deinem nächsten Reel.</span></div></div>'''

S2D = f'''<div class="v7 r2d"><div class="pf">{ph("lena")}<span class="tx h"><span><b>@fitlab.berlin</b><small>24 Beiträge ausgewertet</small></span></span>{KI}</div>
<div class="gd"><span class="lo">{ph("sophie")}</span><span class="top">{ph("lena")}<em>{HEART}12,4 Tsd.</em></span><span class="lo">{ph("anna")}</span><span class="lo">{ph("mia")}</span><span class="lo">{ph("jonas")}</span><span class="top">{ph("luca")}<em>{HEART}9.800</em></span></div>
<div class="bt">{SP} Idee übernehmen</div></div>'''

def r3(img, fmt, t, sub, cls, right, plats=('instagram',)):
    mb = '<div class="mb"><i></i></div>' if cls == 'on' else ''
    return f'<div class="rw {cls}"><span class="th">{ph(img)}<u>{fmt}</u></span><span class="tx"><b>{t}</b><small>{"".join(pi(p) for p in plats)}{sub}</small>{mb}</span>{right}</div>'
S3B = f'''<div class="v7 r3b">{H("KI erstellt 3 Beiträge","noch etwa 1 Minute",f'<span class="tg b">2 von 3</span>')}
<div class="sg"><i><b style="width:100%"></b></i><i><b style="width:60%"></b></i><i></i></div><div class="hr"></div>
{r3("anna","REEL","Morgenroutine","Text, Bilder, Musik","",f'<span class="tg g">{CK}Fertig</span>',("instagram","tiktok"))}
{r3("mia","DIASHOW","Café-Test","Bild 3 von 5 wird erstellt","on",'<span class="tg bf">60 %</span>')}
{r3("luca","STORY","Fragerunde","startet gleich","w",'<span class="tg gr">Wartet</span>')}</div>'''

S3C = f'''<div class="v7 r3c">{H("KI-Diashow · Café-Test","Bild 3 von 5 wird erstellt",KI)}
<div class="pv">{ph("mia")}<b>3 Cafés,<br>1 Nachmittag ☕</b><span>Bild 1</span></div>
<div class="st"><span class="on">{ph("mia")}</span><span>{ph("luca")}</span><span class="gen">{SP}</span><span class="em"></span><span class="em"></span></div>
<div class="ph"><span class="d">{CK}Text</span><span class="a"><i class="sp"></i>Bilder</span><span class="w">Musik</span></div></div>'''

def r3d(img, cap, t, on=False):
    return f'<div class="cd{" on" if on else ""}">{"<u>"+CK+"</u>" if on else ""}<div class="im">{ph(img)}<i>{cap}</i></div><b>{t}</b><small>{FIRE}oft geteilt</small></div>'
S3D = f'''<div class="v7 r3d">{H("Vorlage wählen","aus der Viral-Bibliothek",KI)}
<div class="gd">{r3d("lena","3 Fehler, die du machst","Hook + Tipps",True)}{r3d("jonas","Vorher / Nachher","Vergleich")}{r3d("anna","Meine Top 5","Liste")}</div>
<div class="bt">{SP} Mit KI füllen</div></div>'''

DD = f'<span class="dd">{pi("instagram")}Instagram{CHEV}</span>'
S5B = f'''<div class="v7 r5b">{H("Interaktionen","letzte 7 Tage",DD)}
<div class="kp"><b>4.820</b><span class="tg g">{UP}24 %</span></div>
<div class="bs"><i style="height:34%"></i><i style="height:46%"></i><i style="height:40%"></i><i style="height:58%"></i><i class="on" style="height:92%"></i><i style="height:70%"></i><i style="height:62%"></i><span class="tp">{ph("anna")}Reel · Café-Test</span></div>
<div class="ax"><span>Mo</span><span>Di</span><span>Mi</span><span>Do</span><span class="on">Fr</span><span>Sa</span><span>So</span></div>
<div class="note">Beispielhafte Darstellung.</div></div>'''

def r5(n, img, t, w, lab, cls=''): return f'<div class="rw {cls}"><i>{n}</i>{ph(img)}<span class="tx"><b>{t}</b><span class="br"><u style="width:{w}%"></u><em>{lab}</em></span></span></div>'
S5C = f'''<div class="v7 r5c">{H("Deine Top-Beiträge","letzte 7 Tage",DD)}<div class="hr" style="margin-bottom:2px"></div>
{r5(1,"anna","Reel · Café-Test",70,"2,1× Schnitt","top")}{r5(2,"luca","Karussell · 3 Tipps",46,"1,4×")}{r5(3,"lena","Story · Q&A",30,"0,9×")}
<div class="note">Beispielhafte Darstellung.</div></div>'''

def sk(p, c='#0177FC'): return f'<svg class="sk" viewBox="0 0 56 22"><path d="{curve(p)}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/></svg>'
def kc(icon, lab, val, d, p, on=False): return f'<div class="kc{" on" if on else ""}"><small>{icon}{lab}</small><b>{val}</b><div class="ln">{sk(p)}<em>↑ {d}</em></div></div>'
S5D = f'''<div class="v7 r5d">{H("Diese Woche","alle Beiträge",DD)}
<div class="gd">{kc(HEART,"Interaktionen","4.820","24 %",[(2,18),(16,14),(30,15),(42,8),(54,4)],True)}{kc(BM,"Gespeichert","312","18 %",[(2,17),(16,15),(30,12),(42,11),(54,6)])}{kc(CM,"Kommentare","189","9 %",[(2,15),(16,16),(30,12),(42,12),(54,9)])}{kc(EYE,"Profilaufrufe","1.140","12 %",[(2,16),(16,13),(30,14),(42,9),(54,7)])}</div>
<div class="bz">{CLK}Bester Zeitpunkt: Freitag, 18 Uhr</div></div>'''

def in6(c, icon, t, s): return f'<div class="in"><i class="{c}">{icon}</i><span><b>{t}</b><small>{s}</small></span></div>'
S6B = f'''<div class="v7 r6b">{H("Das ist der KI aufgefallen","Woche 49 · 6 Beiträge",KI)}<div class="hr" style="margin-bottom:2px"></div>
{in6("i1",FIRE,"Café-Themen laufen am besten","dein Café-Test war dein stärkster Beitrag")}{in6("i2",Q,"Reels mit Frage am Anfang","werden länger angeschaut")}{in6("i3",CLK,"Freitag, 18 Uhr","dein bester Zeitpunkt zum Posten")}
<div class="bt">{CAL} Als Serie einplanen</div></div>'''

S6C = f'''<div class="v7 r6c">{H("KI-Vorschlag","aus deinen Auswertungen",f'<span class="tg gr">Entwurf</span>')}
<div class="ms"><span class="ai">{SP}</span><p>Dein <b>Café-Test</b> lief überdurchschnittlich gut. Soll ich daraus eine Serie machen?</p></div>
<div class="ch"><span class="on"><i>{CK}</i>Neue Cafés in deiner Stadt</span><span><i></i>Flat-White-Ranking</span><span><i></i>Café-Tour am Freitag</span></div>
<div class="bt">Übernehmen</div></div>'''

def r6(img, t, when, on=False): return f'<div class="rw{" on" if on else ""}">{ph(img)}<span class="tx"><b>{t}</b><small>{CAL}{when}</small></span><span class="ad">{CK if on else PLUS}</span></div>'
S6D = f'''<div class="v7 r6d">{H("Ideen für nächste Woche","passend zu deinen Ergebnissen",KI)}<div class="hr"></div>
{r6("luca","Neue Cafés in deiner Stadt","Fr, 18:00 · Reel",True)}{r6("mia","Flat-White-Ranking","Di, 12:30 · Karussell")}{r6("anna","Fragen zum Café-Test","Do, 19:00 · Story")}
<div class="ki">{SP}<span>Vorschläge basieren auf deinen letzten Auswertungen.</span></div></div>'''

VARIANTS = [
    ('02', 'Konkurrenz verstehen, eigene Ideen entwickeln', [('2A', 'aktuell auf der Seite', None), ('2B', 'Original und deine Version nebeneinander', S2B), ('2C', 'Vergleich der Engagement-Rate mit KI-Tipp', S2C), ('2D', 'Profil-Raster, Top-Beiträge markiert', S2D)]),
    ('03', 'Inhalte mit KI erstellen', [('3A', 'aktuell auf der Seite', None), ('3B', 'Warteschlange: Fortschritt in Segmenten, Format-Etiketten, Status-Pillen', S3B), ('3C', 'Diashow-Editor: großes Bild, Bilderleiste, Schritte', S3C), ('3D', 'Vorlage aus der Viral-Bibliothek wählen', S3D)]),
    ('05', 'Ergebnisse auswerten', [('5A', 'aktuell auf der Seite', None), ('5B', 'Balken pro Tag mit Plattform-Auswahl', S5B), ('5C', 'Top-Beiträge im Vergleich zum Schnitt', S5C), ('5D', 'Vier Kennzahlen und bester Zeitpunkt', S5D)]),
    ('06', 'Erkenntnisse nutzen', [('6A', 'aktuell auf der Seite', None), ('6B', 'Drei Erkenntnisse der KI', S6B), ('6C', 'KI fragt, du wählst eine Idee', S6C), ('6D', 'Ideen direkt in die nächste Woche', S6D)]),
]
