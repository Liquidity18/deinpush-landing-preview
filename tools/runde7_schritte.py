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

# =================== Runde 8 · Schritte ===================
TRD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/></svg>'
FLT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 6h16M7 12h10M10 18h4"/></svg>'
CSS += '''
/* gemeinsame Bausteine Runde 8 */
#fl-ablauf .ui .v7 .chip{display:inline-flex;align-items:center;gap:5px;height:28px;padding:0 9px;border-radius:9px;box-shadow:inset 0 0 0 1px #E1E7F1;font:700 11px/1 var(--font);color:#00053D}#fl-ablauf .ui .v7 .chip svg{width:12px;height:12px;color:#7D849B}
#fl-ablauf .ui .v7 .th8{position:relative;flex:none;width:40px;height:50px;border-radius:9px;overflow:hidden}#fl-ablauf .ui .v7 .th8 img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .v7 .th8 i{position:absolute;left:4px;top:4px;width:15px;height:15px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center;color:#00053D}#fl-ablauf .ui .v7 .th8 i svg{width:7px;height:7px;margin-left:1px}
#fl-ablauf .ui .v7 .mp{display:inline-flex;align-items:center;gap:3px;padding:3px 6px;border-radius:6px;background:#F3F5F9;font:700 10px/1 var(--font);color:#5D6680}#fl-ablauf .ui .v7 .mp svg{width:10px;height:10px}
#fl-ablauf .ui .v7 .mp.hot{background:#FFF0F3;color:#00053D}#fl-ablauf .ui .v7 .mp.hot svg{color:#F2456B}

/* 2E–2G Ideen-Remix verbessert */
#fl-ablauf .ui .r2x .rw{display:flex;align-items:center;gap:10px;padding:9px 8px;border-radius:12px}
#fl-ablauf .ui .r2x .rw+.rw{margin-top:3px}
#fl-ablauf .ui .r2x .rw.top{background:#F3F8FF;box-shadow:inset 0 0 0 1.5px #0177FC}
#fl-ablauf .ui .r2x .tx{flex:1;min-width:0}#fl-ablauf .ui .r2x .tx b{display:block;font:800 12.5px/1.2 var(--font)}
#fl-ablauf .ui .r2x .tx em{display:block;margin-top:3px;font:500 11px/1.2 var(--font);font-style:normal;color:#7D849B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#fl-ablauf .ui .r2x .ms{display:flex;align-items:center;gap:4px;margin-top:6px}#fl-ablauf .ui .r2x .ms .pi{margin-right:2px}
#fl-ablauf .ui .r2x .rb{flex:none;align-self:flex-start;padding:4px 7px;border-radius:6px;background:#0177FC;color:#fff;font:800 9.5px/1 var(--font)}
#fl-ablauf .ui .r2x .sum{display:flex;gap:8px;align-items:flex-start;margin-top:10px;padding:10px 11px;border-radius:12px;background:#F5F8FD;font:600 11.5px/1.4 var(--font);color:#2A3150}#fl-ablauf .ui .r2x .sum svg{flex:none;width:14px;height:14px;color:#0177FC;margin-top:1px}
#fl-ablauf .ui .r2x .cb{flex:none;width:20px;height:20px;border-radius:6px;box-shadow:inset 0 0 0 1.5px #C9D2E4;display:grid;place-items:center}
#fl-ablauf .ui .r2x .cb.on{background:#0177FC;box-shadow:none;color:#fff}#fl-ablauf .ui .r2x .cb svg{width:12px;height:12px}
#fl-ablauf .ui .r2x .rw.sel{background:#F3F8FF}
#fl-ablauf .ui .r2x .why{display:flex;flex-wrap:wrap;gap:5px;margin:2px 8px 4px 58px}
#fl-ablauf .ui .r2x .why span{display:inline-flex;align-items:center;gap:4px;padding:5px 8px;border-radius:7px;background:#fff;box-shadow:inset 0 0 0 1px #CFE1FB;font:700 10px/1 var(--font);color:#0B4FB8}#fl-ablauf .ui .r2x .why svg{width:10px;height:10px;color:#0177FC}
#fl-ablauf .ui .r2x .grp{margin:3px 0;padding-bottom:6px;border-radius:12px;background:#F3F8FF;box-shadow:inset 0 0 0 1.5px #0177FC}#fl-ablauf .ui .r2x .grp .rw.top{background:none;box-shadow:none}

/* 3E–3G Warteschlange verbessert */
#fl-ablauf .ui .r3x .hd3{display:flex;align-items:center;gap:12px}
#fl-ablauf .ui .r3x .rg{position:relative;flex:none;width:44px;height:44px}#fl-ablauf .ui .r3x .rg svg{width:100%;height:100%}
#fl-ablauf .ui .r3x .rg b{position:absolute;inset:0;display:grid;place-items:center;font:800 11px/1 var(--font)}
#fl-ablauf .ui .r3x .hd3 .tx{flex:1}#fl-ablauf .ui .r3x .hd3 .tx b{display:block;font:800 14.5px/1.2 var(--font)}#fl-ablauf .ui .r3x .hd3 .tx small{display:block;margin-top:3px;font:500 11px/1 var(--font);color:#7D849B}
#fl-ablauf .ui .r3x .rw{display:flex;align-items:center;gap:11px;padding:9px 8px;border-radius:12px}
#fl-ablauf .ui .r3x .rw .tx{flex:1;min-width:0}#fl-ablauf .ui .r3x .rw .tx b{display:block;font:700 12.5px/1.2 var(--font)}
#fl-ablauf .ui .r3x .rw .tx small{display:flex;align-items:center;gap:4px;margin-top:5px;font:500 10.5px/1 var(--font);color:#7D849B}
#fl-ablauf .ui .r3x .ok{flex:none;width:22px;height:22px;border-radius:50%;background:#16A34A;color:#fff;display:grid;place-items:center}#fl-ablauf .ui .r3x .ok svg{width:11px;height:11px}
#fl-ablauf .ui .r3x .wt{flex:none;width:22px;height:22px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #C9D2E4}
#fl-ablauf .ui .r3x .ex{margin:4px -2px;padding:2px 2px 12px;border-radius:14px;background:#F5F9FF;box-shadow:inset 0 0 0 1.5px #BFD7FC}
#fl-ablauf .ui .r3x .ex .rw b{color:#0B4FB8}
#fl-ablauf .ui .r3x .pc{font:800 12px/1 var(--font);color:#0177FC}
#fl-ablauf .ui .r3x .stp{display:flex;align-items:center;margin:4px 12px 0 61px}
#fl-ablauf .ui .r3x .stp span{display:flex;flex-direction:column;align-items:center;gap:5px;font:700 10px/1 var(--font);color:#9AA2B6}
#fl-ablauf .ui .r3x .stp span i{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;background:#fff;box-shadow:inset 0 0 0 1.5px #D5DCE8}
#fl-ablauf .ui .r3x .stp span.d{color:#16A34A}#fl-ablauf .ui .r3x .stp span.d i{background:#16A34A;box-shadow:none;color:#fff}#fl-ablauf .ui .r3x .stp span.d i svg{width:10px;height:10px}
#fl-ablauf .ui .r3x .stp span.a{color:#0177FC}#fl-ablauf .ui .r3x .stp span.a i{background:#0177FC;box-shadow:0 0 0 4px rgba(1,119,252,.15);color:#fff}
#fl-ablauf .ui .r3x .stp u{flex:1;height:2px;margin:0 4px 15px;background:#D5DCE8}#fl-ablauf .ui .r3x .stp u.d{background:#16A34A}
#fl-ablauf .ui .r3x .sp{width:9px;height:9px;border-width:2px}
#fl-ablauf .ui .r3x .lb{height:5px;margin:8px 12px 0 61px;border-radius:4px;background:#DCE8FB;overflow:hidden}#fl-ablauf .ui .r3x .lb u{display:block;width:60%;height:100%;background:#0177FC}
#fl-ablauf .ui .r3x .mini{display:flex;gap:5px;margin:8px 12px 0 61px}#fl-ablauf .ui .r3x .mini span{width:30px;height:38px;border-radius:6px;overflow:hidden;background:#fff;box-shadow:inset 0 0 0 1px #D5DCE8}#fl-ablauf .ui .r3x .mini img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r3x .mini span.g{background:linear-gradient(120deg,#DCE9FD,#F6F9FF 50%,#DCE9FD);display:grid;place-items:center;color:#0177FC;box-shadow:inset 0 0 0 1.5px #0177FC}#fl-ablauf .ui .r3x .mini span.g svg{width:12px;height:12px}
#fl-ablauf .ui .r3x .nv{margin:-18px -18px 12px;padding:16px 18px;border-radius:20px 20px 0 0;background:#00053D;color:#fff}
#fl-ablauf .ui .r3x .nv .tx small{color:#A9B3CC}#fl-ablauf .ui .r3x .nv .rg b{color:#fff}
#fl-ablauf .ui .r3x .seg3{display:flex;gap:4px;margin-top:12px}#fl-ablauf .ui .r3x .seg3 i{flex:1;height:5px;border-radius:4px;background:rgba(255,255,255,.18);overflow:hidden}#fl-ablauf .ui .r3x .seg3 i u{display:block;height:100%;background:#5EA2FF}

/* 5E–5H Auswertung verbessert */
#fl-ablauf .ui .r5x .kp{display:flex;align-items:center;gap:8px;margin-top:10px}#fl-ablauf .ui .r5x .kp b{font:800 28px/1 var(--font);letter-spacing:-.02em}#fl-ablauf .ui .r5x .kp small{font:500 11px/1 var(--font);color:#7D849B}
#fl-ablauf .ui .r5x .bs{position:relative;display:flex;align-items:flex-end;gap:7px;height:118px;margin-top:30px}
#fl-ablauf .ui .r5x .bs>span{position:relative;flex:1;height:100%;display:flex;align-items:flex-end;justify-content:center}
#fl-ablauf .ui .r5x .bs>span i{position:absolute;left:0;right:0;bottom:0;border-radius:6px 6px 3px 3px;box-shadow:inset 0 0 0 1.5px #D5DCE8;background:repeating-linear-gradient(135deg,#F3F5F9 0 3px,#fff 3px 6px)}
#fl-ablauf .ui .r5x .bs>span u{position:relative;width:62%;border-radius:6px 6px 3px 3px;background:#9EC3FB}
#fl-ablauf .ui .r5x .bs>span.on u{background:#0177FC}
#fl-ablauf .ui .r5x .bs.solo>span u{width:100%}
#fl-ablauf .ui .r5x .avg{position:absolute;left:0;right:0;border-top:1.5px dashed #F2456B}#fl-ablauf .ui .r5x .avg em{position:absolute;right:0;top:-18px;padding:3px 6px;border-radius:5px;background:#FFF0F3;color:#E0234E;font:800 9.5px/1 var(--font);font-style:normal}
#fl-ablauf .ui .r5x .tp{position:absolute;bottom:calc(100% + 6px);left:50%;transform:translateX(-50%);padding:4px 7px;border-radius:7px;background:#00053D;color:#fff;font:800 10px/1 var(--font);white-space:nowrap}
#fl-ablauf .ui .r5x .ax{display:flex;gap:7px;margin-top:7px}#fl-ablauf .ui .r5x .ax span{flex:1;text-align:center;font:700 10px/1 var(--font);color:#9AA2B6}#fl-ablauf .ui .r5x .ax .on{color:#0177FC}
#fl-ablauf .ui .r5x .lg{display:flex;gap:14px;margin-top:10px;font:600 10.5px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r5x .lg span{display:inline-flex;align-items:center;gap:6px}#fl-ablauf .ui .r5x .lg i{width:11px;height:11px;border-radius:3px}
#fl-ablauf .ui .r5x .best{display:flex;align-items:center;gap:10px;margin-top:12px;padding:9px;border-radius:12px;background:#F5F8FD}
#fl-ablauf .ui .r5x .best img{width:34px;height:42px;border-radius:7px;object-fit:cover}#fl-ablauf .ui .r5x .best .tx{flex:1}#fl-ablauf .ui .r5x .best b{display:block;font:800 12px/1.2 var(--font)}#fl-ablauf .ui .r5x .best small{display:block;margin-top:3px;font:500 10.5px/1 var(--font);color:#7D849B}
#fl-ablauf .ui .r5x .gd{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
#fl-ablauf .ui .r5x .kc{position:relative;overflow:hidden;padding:11px 12px 38px;border-radius:13px;background:#F6F8FC}
#fl-ablauf .ui .r5x .kc small{display:flex;align-items:center;gap:5px;font:600 10.5px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r5x .kc small svg{width:12px;height:12px}
#fl-ablauf .ui .r5x .kc b{display:block;margin-top:8px;font:800 20px/1 var(--font)}
#fl-ablauf .ui .r5x .kc .tg{position:absolute;right:9px;top:9px;padding:3px 6px;font-size:9.5px}
#fl-ablauf .ui .r5x .kc svg.ar{position:absolute;left:0;right:0;bottom:0;width:100%;height:32px}
#fl-ablauf .ui .r5x .kc.on{background:#EAF2FE;box-shadow:inset 0 0 0 1.5px #BFD7FC}
#fl-ablauf .ui .r5x .heat{margin-top:12px;padding:10px 12px;border-radius:12px;background:#00053D;color:#fff}
#fl-ablauf .ui .r5x .heat>small{display:flex;align-items:center;gap:6px;font:700 11px/1 var(--font);color:#C9D2EA}#fl-ablauf .ui .r5x .heat>small svg{width:13px;height:13px;color:#7DB4FF}
#fl-ablauf .ui .r5x .hs{display:flex;gap:4px;margin-top:9px}#fl-ablauf .ui .r5x .hs span{flex:1;display:flex;flex-direction:column;align-items:center;gap:5px;font:700 9.5px/1 var(--font);color:#A9B3CC}
#fl-ablauf .ui .r5x .hs span i{width:100%;height:16px;border-radius:5px}#fl-ablauf .ui .r5x .hs span.on{color:#fff}
#fl-ablauf .ui .r5x .big{margin-top:12px;padding:12px;border-radius:14px;background:#F3F8FF;box-shadow:inset 0 0 0 1.5px #BFD7FC}
#fl-ablauf .ui .r5x .big .t1{display:flex;justify-content:space-between;align-items:center}#fl-ablauf .ui .r5x .big .t1 small{font:600 11px/1 var(--font);color:#5D6680}
#fl-ablauf .ui .r5x .big b{display:block;margin-top:6px;font:800 26px/1 var(--font)}
#fl-ablauf .ui .r5x .big svg.ar{display:block;width:100%;height:56px;margin-top:8px}
#fl-ablauf .ui .r5x .g3{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:8px}
#fl-ablauf .ui .r5x .g3 span{padding:9px;border-radius:11px;background:#F6F8FC}#fl-ablauf .ui .r5x .g3 small{display:block;font:600 10px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r5x .g3 b{display:block;margin-top:6px;font:800 15px/1 var(--font)}#fl-ablauf .ui .r5x .g3 em{display:block;margin-top:5px;font:800 10px/1 var(--font);font-style:normal;color:#16A34A}
#fl-ablauf .ui .r5x .bz{display:flex;align-items:center;gap:8px;margin-top:8px;padding:9px 11px;border-radius:11px;background:#E6F6EC;color:#127A3D;font:700 11.5px/1 var(--font)}#fl-ablauf .ui .r5x .bz svg{width:13px;height:13px}

/* 6E–6G Vorschlag + Woche */
#fl-ablauf .ui .r6x .ms{display:flex;gap:9px;margin-top:12px}
#fl-ablauf .ui .r6x .ms .ai{flex:none;width:30px;height:30px;border-radius:50%;background:#0177FC;color:#fff;display:grid;place-items:center}#fl-ablauf .ui .r6x .ms .ai svg{width:15px;height:15px}
#fl-ablauf .ui .r6x .ms p{margin:0;padding:10px 12px;border-radius:4px 14px 14px 14px;background:#F3F6FB;font:500 12px/1.45 var(--font);color:#232A45}#fl-ablauf .ui .r6x .ms p b{font-weight:800}
#fl-ablauf .ui .r6x .ls{margin:10px 0 0 39px}
#fl-ablauf .ui .r6x .rw{display:flex;align-items:center;gap:9px;padding:8px 9px;border-radius:11px;box-shadow:inset 0 0 0 1px #E1E7F1}
#fl-ablauf .ui .r6x .rw+.rw{margin-top:6px}
#fl-ablauf .ui .r6x .rw img{flex:none;width:30px;height:30px;border-radius:8px;object-fit:cover}
#fl-ablauf .ui .r6x .rw .tx{flex:1;min-width:0}#fl-ablauf .ui .r6x .rw b{display:block;font:700 11.5px/1.2 var(--font)}
#fl-ablauf .ui .r6x .rw small{display:flex;align-items:center;gap:4px;margin-top:3px;font:600 10px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r6x .rw small svg{width:10px;height:10px}
#fl-ablauf .ui .r6x .ad{flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;background:#F1F4F9;color:#00053D}#fl-ablauf .ui .r6x .ad svg{width:12px;height:12px}
#fl-ablauf .ui .r6x .rw.on{background:#F3F8FF;box-shadow:inset 0 0 0 1.5px #0177FC}#fl-ablauf .ui .r6x .rw.on .ad{background:#0177FC;color:#fff}
#fl-ablauf .ui .r6x .rd{flex:none;width:16px;height:16px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #C9D2E4}
#fl-ablauf .ui .r6x .rw.on .rd{box-shadow:none;background:#0177FC;color:#fff;display:grid;place-items:center}#fl-ablauf .ui .r6x .rw.on .rd svg{width:9px;height:9px}
#fl-ablauf .ui .r6x .wk{display:flex;gap:5px;margin-top:12px}
#fl-ablauf .ui .r6x .wk span{flex:1;display:flex;flex-direction:column;align-items:center;gap:5px;padding:7px 0 6px;border-radius:10px;background:#F5F7FB;font:700 10px/1 var(--font);color:#9AA2B6}
#fl-ablauf .ui .r6x .wk span i{width:22px;height:26px;border-radius:6px;box-shadow:inset 0 0 0 1px #E1E6EF;background:#fff;overflow:hidden}
#fl-ablauf .ui .r6x .wk span i img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r6x .wk span.on{background:#EAF2FE;color:#0177FC;box-shadow:inset 0 0 0 1.5px #0177FC}#fl-ablauf .ui .r6x .wk span.on i{box-shadow:0 0 0 2px #0177FC}
#fl-ablauf .ui .r6x .wk span.has i{box-shadow:none}
#fl-ablauf .ui .r6x .bt{margin-left:39px}
#fl-ablauf .ui .r6x .toast{display:flex;align-items:center;gap:9px;margin-top:10px;padding:10px 12px;border-radius:12px;background:#E6F6EC;color:#127A3D;font:700 11.5px/1.3 var(--font)}#fl-ablauf .ui .r6x .toast i{flex:none;width:22px;height:22px;border-radius:50%;background:#16A34A;color:#fff;display:grid;place-items:center}#fl-ablauf .ui .r6x .toast i svg{width:11px;height:11px}
#fl-ablauf .ui .r6x .toast u{margin-left:auto;text-decoration:none;color:#127A3D;opacity:.75;font-weight:800}
'''
KI2 = f'<span class="tg b">{SP}KI</span>'
def th8(img, play=True): return f'<span class="th8">{ph(img)}{"<i>"+PLAY+"</i>" if play else ""}</span>'
def mets(l, c, hot=False): return f'<span class="mp{" hot" if hot else ""}">{HEART}{l}</span><span class="mp">{CM}{c}</span>'
FIT = f'<span class="chip">{FLT}Fitness{CHEV}</span>'

# 2E
def r2e(img, h, t, plat, l, c, top=False):
    return f'<div class="rw{" top" if top else ""}">{th8(img)}<span class="tx"><b>{h}</b><em>{t}</em><span class="ms">{pi(plat)}{mets(l,c,top)}</span></span>{'<span class="rb">3,2× Schnitt</span>' if top else ""}</div>'
S2E = f'''<div class="v7 r2x">{H("Ideen-Remix","Öffentliche Beiträge aus deiner Nische",FIT)}<div class="hr"></div>
{r2e("lena","@fitlab.berlin","Morgenroutine in 5 Schritten","instagram","12.400","89",True)}{r2e("jonas","@brandhaus","Der Workflow, der alles ändert","tiktok","24.100","312")}{r2e("mia","@studio.mira","Warum dieses Reel viral ging","instagram","8.200","42")}
<div class="sum">{SP}<span>Gemeinsam: Frage im ersten Satz, unter 30 Sekunden.</span></div>
<div class="bt">{SP} Eigene Version erstellen</div></div>'''
# 2F
def r2f(img, h, t, plat, l, c, on):
    return f'<div class="rw{" sel" if on else ""}"><span class="cb{" on" if on else ""}">{CK if on else ""}</span>{th8(img,False)}<span class="tx"><b>{h}</b><em>{t}</em><span class="ms">{pi(plat)}{mets(l,c,on)}</span></span></div>'
S2F = f'''<div class="v7 r2x">{H("Ideen-Remix","Wähle Beiträge als Vorlage",KI2)}<div class="hr"></div>
{r2f("lena","@fitlab.berlin","Morgenroutine in 5 Schritten","instagram","12.400","89",True)}{r2f("jonas","@brandhaus","Der Workflow, der alles ändert","tiktok","24.100","312",True)}{r2f("mia","@studio.mira","Warum dieses Reel viral ging","instagram","8.200","42",False)}
<div class="bt">{SP} 2 Beiträge remixen</div></div>'''
# 2G
S2G = f'''<div class="v7 r2x">{H("Ideen-Remix","Öffentliche Beiträge aus deiner Nische",KI2)}<div class="hr"></div>
<div class="grp">{r2e("lena","@fitlab.berlin","Morgenroutine in 5 Schritten","instagram","12.400","89",True)}<div class="why"><span>{SP}Frage als Hook</span><span>{SP}28 Sek.</span><span>{SP}Untertitel</span></div></div>
{r2e("jonas","@brandhaus","Der Workflow, der alles ändert","tiktok","24.100","312")}{r2e("mia","@studio.mira","Warum dieses Reel viral ging","instagram","8.200","42")}
<div class="bt">{SP} Eigene Version erstellen</div></div>'''

# 3E–3G
def ring(dash, col='#0177FC', bg='#EEF1F6'):
    return f'<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15" fill="none" stroke="{bg}" stroke-width="3.5"/><circle cx="18" cy="18" r="15" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="{dash} 95" transform="rotate(-90 18 18)"/></svg>'
def r3row(img, t, plats, sub, right): return f'<div class="rw">{th8(img,False)}<span class="tx"><b>{t}</b><small>{"".join(pi(p) for p in plats)}{sub}</small></span>{right}</div>'
OKR = f'<span class="ok">{CK}</span>'
STEP = f'<div class="stp"><span class="d"><i>{CK}</i>Text</span><u class="d"></u><span class="a"><i><span class="sp"></span></i>Bilder</span><u></u><span><i></i>Musik</span></div>'
S3E = f'''<div class="v7 r3x"><div class="hd3"><span class="rg">{ring(47.1)}<b>2/3</b></span><span class="tx"><b>KI erstellt 3 Beiträge</b><small>noch etwa 1 Minute</small></span></div><div class="hr"></div>
{r3row("sophie","Reel · Morgenroutine",("instagram","tiktok"),"Fertig",OKR)}
<div class="ex">{r3row("sophie","Karussell · Café-Test",("instagram",),"Bild 3 von 5",'<span class="pc">60 %</span>')}{STEP}</div>
{r3row("sophie","Story · Fragerunde",("instagram",),"Wartet",'<span class="wt"></span>')}</div>'''
S3F = f'''<div class="v7 r3x"><div class="hd3"><span class="rg">{ring(47.1)}<b>2/3</b></span><span class="tx"><b>KI erstellt 3 Beiträge</b><small>noch etwa 1 Minute</small></span><span class="tg g">{CK}1 fertig</span></div><div class="hr"></div>
{r3row("sophie","Reel · Morgenroutine",("instagram","tiktok"),"Text, Bilder, Musik",OKR)}
<div class="ex">{r3row("sophie","Karussell · Café-Test",("instagram",),"Bilder entstehen",'<span class="pc">3/5</span>')}<div class="mini"><span>{ph("mia")}</span><span>{ph("luca")}</span><span class="g">{SP}</span><span></span><span></span></div></div>
{r3row("sophie","Story · Fragerunde",("instagram",),"startet gleich",'<span class="wt"></span>')}</div>'''
S3G = f'''<div class="v7 r3x"><div class="nv"><div class="hd3"><span class="rg">{ring(47.1,"#5EA2FF","rgba(255,255,255,.15)")}<b>2/3</b></span><span class="tx"><b>KI erstellt 3 Beiträge</b><small>noch etwa 1 Minute</small></span></div><div class="seg3"><i><u style="width:100%"></u></i><i><u style="width:60%"></u></i><i></i></div></div>
{r3row("sophie","Reel · Morgenroutine",("instagram","tiktok"),"Fertig",OKR)}
<div class="ex">{r3row("sophie","Karussell · Café-Test",("instagram",),"Bild 3 von 5",'<span class="pc">60 %</span>')}<div class="lb"><u></u></div></div>
{r3row("sophie","Story · Fragerunde",("instagram",),"Wartet",'<span class="wt"></span>')}</div>'''

# 5E–5F (aus 5B)
DAYS = ['Mo','Di','Mi','Do','Fr','Sa','So']
def bars(cur, prev=None, on=4, tip=None, avg=None, solo=False):
    out = ''
    for k, c in enumerate(cur):
        g = f'<i style="height:{prev[k]}%"></i>' if prev else ''
        t = f'<span class="tp">{tip}</span>' if (tip and k == on) else ''
        out += f'<span class="{"on" if k == on else ""}">{g}<u style="height:{c}%">{t}</u></span>'
    a = f'<div class="avg" style="bottom:{avg}%"><em>Ø 520</em></div>' if avg else ''
    ax = ''.join(f'<span class="{"on" if k == on else ""}">{d}</span>' for k, d in enumerate(DAYS))
    return f'<div class="bs{" solo" if solo else ""}">{out}{a}</div><div class="ax">{ax}</div>'
S5E = f'''<div class="v7 r5x">{H("Interaktionen","diese Woche vs. Vorwoche",DD)}
<div class="kp"><b>4.820</b><span class="tg g">{UP}24 %</span></div>
{bars([34,46,40,58,92,70,62],[30,38,44,40,60,52,48],4,"1.240")}
<div class="lg"><span><i style="background:#0177FC"></i>Diese Woche</span><span><i style="box-shadow:inset 0 0 0 1.5px #D5DCE8;background:#F3F5F9"></i>Vorwoche</span></div>
<div class="note">Beispielhafte Darstellung.</div></div>'''
S5F = f'''<div class="v7 r5x">{H("Interaktionen","letzte 7 Tage",DD)}
<div class="kp"><b>4.820</b><span class="tg g">{UP}24 %</span></div>
{bars([34,46,40,58,92,70,62],None,4,"1.240",48,True)}
<div class="best">{ph("sophie")}<span class="tx"><b>Karussell · Café-Test</b><small>Fr, 18:00 · stärkster Beitrag</small></span><span class="tg b">{TRD}2,1×</span></div>
<div class="note">Beispielhafte Darstellung.</div></div>'''
# 5G–5H (aus 5D)
def area(p, c='#0177FC', w=150, h=32):
    d = curve(p)
    return f'<svg class="ar" viewBox="0 0 {w} {h}" preserveAspectRatio="none"><path d="{d} L{w},{h} L0,{h}Z" fill="{c}" opacity=".14"/><path d="{d}" fill="none" stroke="{c}" stroke-width="2.4"/></svg>'
def kc8(icon, lab, val, d, p, on=False): return f'<div class="kc{" on" if on else ""}"><small>{icon}{lab}</small><b>{val}</b><span class="tg g">↑ {d}</span>{area(p)}</div>'
HEAT = ['#26306A','#26306A','#3A4A8F','#3A4A8F','#0177FC','#2B5CC4','#26306A']
S5G = f'''<div class="v7 r5x">{H("Diese Woche","alle Beiträge",DD)}
<div class="gd">{kc8(HEART,"Interaktionen","4.820","24 %",[(0,26),(40,22),(75,24),(110,12),(150,6)],True)}{kc8(BM,"Gespeichert","312","18 %",[(0,24),(40,24),(75,18),(110,16),(150,10)])}{kc8(CM,"Kommentare","189","9 %",[(0,22),(40,24),(75,20),(110,19),(150,14)])}{kc8(EYE,"Profilaufrufe","1.140","12 %",[(0,24),(40,20),(75,21),(110,14),(150,12)])}</div>
<div class="heat"><small>{CLK}Bester Zeitpunkt: Freitag, 18 Uhr</small><div class="hs">{"".join(f'<span class="{"on" if k==4 else ""}"><i style="background:{HEAT[k]}"></i>{d}</span>' for k,d in enumerate(DAYS))}</div></div></div>'''
S5H = f'''<div class="v7 r5x">{H("Diese Woche","alle Beiträge",DD)}
<div class="big"><div class="t1"><small>Interaktionen</small><span class="tg g">{UP}24 %</span></div><b>4.820</b><svg class="ar" viewBox="0 0 300 56" preserveAspectRatio="none"><path d="{curve([(0,46),(50,40),(100,43),(150,30),(200,12),(250,20),(300,8)])} L300,56 L0,56Z" fill="#0177FC" opacity=".15"/><path d="{curve([(0,46),(50,40),(100,43),(150,30),(200,12),(250,20),(300,8)])}" fill="none" stroke="#0177FC" stroke-width="3"/></svg></div>
<div class="g3"><span><small>Gespeichert</small><b>312</b><em>↑ 18 %</em></span><span><small>Kommentare</small><b>189</b><em>↑ 9 %</em></span><span><small>Profilaufrufe</small><b>1.140</b><em>↑ 12 %</em></span></div>
<div class="bz">{CLK}Bester Zeitpunkt: Freitag, 18 Uhr</div></div>'''

# 6E–6G (6C + 6D)
def r6e(img, t, when, on=False): return f'<div class="rw{" on" if on else ""}">{ph(img)}<span class="tx"><b>{t}</b><small>{CAL}{when}</small></span><span class="ad">{CK if on else PLUS}</span></div>'
BUB = f'<div class="ms"><span class="ai">{SP}</span><p>Dein <b>Café-Test</b> lief überdurchschnittlich gut. Hier sind 3 Ideen für nächste Woche:</p></div>'
S6E = f'''<div class="v7 r6x">{H("KI-Vorschlag","aus deinen Auswertungen",f'<span class="tg gr">Entwurf</span>')}{BUB}
<div class="ls">{r6e("luca","Neue Cafés in deiner Stadt","Fr, 18:00 · Reel",True)}{r6e("mia","Flat-White-Ranking","Di, 12:30 · Karussell")}{r6e("anna","Fragen zum Café-Test","Do, 19:00 · Story")}</div>
<div class="bt">{CAL} Alle 3 einplanen</div></div>'''
def r6f(t, on=False): return f'<div class="rw{" on" if on else ""}"><span class="rd">{CK if on else ""}</span><span class="tx"><b>{t}</b></span></div>'
WK = ''.join(f'<span class="{c}">{d}<i>{im}</i></span>' for d, c, im in [('Mo','has',ph("sophie")),('Di','',''),('Mi','has',ph("sophie")),('Do','',''),('Fr','on',''),('Sa','',''),('So','','')])
S6F = f'''<div class="v7 r6x">{H("KI-Vorschlag","aus deinen Auswertungen",KI)}
<div class="ms"><span class="ai">{SP}</span><p>Dein <b>Café-Test</b> lief gut. Soll ich daraus eine Serie machen?</p></div>
<div class="ls">{r6f("Neue Cafés in deiner Stadt",True)}{r6f("Flat-White-Ranking")}{r6f("Café-Tour am Freitag")}</div>
<div class="wk">{WK}</div>
<div class="bt" style="margin-left:0">{CAL} Für Freitag, 18 Uhr einplanen</div></div>'''
S6G = f'''<div class="v7 r6x">{H("KI-Vorschlag","aus deinen Auswertungen",KI)}
<div class="ms"><span class="ai">{SP}</span><p>Dein <b>Café-Test</b> lief gut. Welche Idee soll ich für nächste Woche vorbereiten?</p></div>
<div class="ls">{r6e("luca","Neue Cafés in deiner Stadt","Fr, 18:00 · Reel",True)}{r6e("mia","Flat-White-Ranking","Di, 12:30 · Karussell")}</div>
<div class="toast"><i>{CK}</i>Eingeplant: Freitag, 18 Uhr<u>Rückgängig</u></div></div>'''

VARIANTS8 = [
    ('02', 'Konkurrenz verstehen · 2A verbessert', [('2A', 'aktuell auf der Seite', None), ('2E', 'Beitragsbilder, Kennzahlen als Pillen, Faktor beim Top-Beitrag, KI-Zusammenfassung', S2E), ('2F', 'Beiträge als Vorlage ankreuzen, Knopf zählt mit', S2F), ('2G', 'Top-Beitrag aufgeklappt: warum er läuft', S2G)]),
    ('03', 'Inhalte mit KI erstellen · 3A verbessert', [('3A', 'aktuell auf der Seite', None), ('3E', 'Schritte als verbundene Leiste (Text → Bilder → Musik)', S3E), ('3F', 'Aktive Zeile zeigt die Diashow-Bilder beim Entstehen', S3F), ('3G', 'Dunkler Kopf mit Ring und Segment-Fortschritt', S3G)]),
    ('05', 'Ergebnisse auswerten · 5B verbessert', [('5B', 'Runde 7', None), ('5E', 'Vergleich mit der Vorwoche (gestrichelte Balken)', S5E), ('5F', 'Durchschnittslinie und stärkster Beitrag darunter', S5F)]),
    ('05', 'Ergebnisse auswerten · 5D verbessert', [('5D', 'Runde 7', None), ('5G', 'Kacheln mit Flächen-Verlauf, bester Tag als Wochen-Leiste', S5G), ('5H', 'Eine Hauptzahl mit Verlauf, drei kleine Zahlen darunter', S5H)]),
    ('06', 'Erkenntnisse nutzen · 6C + 6D vereint', [('6E', 'KI-Nachricht, darunter Ideen mit Termin, einzeln oder alle einplanen', S6E), ('6F', 'Idee wählen und sehen, wo sie in der Woche landet', S6F), ('6G', 'Idee gewählt, Bestätigung „Eingeplant“ mit Rückgängig', S6G)]),
]
REF8 = {'5B': S5B, '5D': S5D}

# =================== Runde 9 · Schritte ===================
from runde7_darum import KIX
CSS += '''
#fl-ablauf .ui .v7 .tg.kx svg{width:11px;height:12px}
#fl-ablauf .ui .v7 .bt.kx svg{width:15px;height:16px}
/* 2F auf der Seite */
#fl-ablauf .ui .r2x .rw.sel{box-shadow:inset 0 0 0 1.5px #BFD7FC}
/* 3F-Varianten */
#fl-ablauf .ui .r3x .strip{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin:10px 10px 0}
#fl-ablauf .ui .r3x .strip span{position:relative;aspect-ratio:1;border-radius:8px;overflow:hidden;background:#fff;box-shadow:inset 0 0 0 1px #D5DCE8}
#fl-ablauf .ui .r3x .strip img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r3x .strip span.g{background:linear-gradient(120deg,#DCE9FD,#F6F9FF 50%,#DCE9FD);display:grid;place-items:center;color:#0177FC;box-shadow:inset 0 0 0 2px #0177FC}#fl-ablauf .ui .r3x .strip span.g svg{width:14px;height:15px}
#fl-ablauf .ui .r3x .strip span b{position:absolute;left:4px;top:4px;width:14px;height:14px;border-radius:50%;background:#16A34A;color:#fff;display:grid;place-items:center}#fl-ablauf .ui .r3x .strip span b svg{width:8px;height:8px}
#fl-ablauf .ui .r3x .strip span em{position:absolute;inset:0;display:grid;place-items:center;font:800 11px/1 var(--font);font-style:normal;color:#B3BACB}
#fl-ablauf .ui .r3x .sub2{display:flex;align-items:center;justify-content:space-between;margin:8px 12px 0;font:600 10.5px/1 var(--font);color:#5D6680}#fl-ablauf .ui .r3x .sub2 b{color:#0177FC;font-weight:800}
#fl-ablauf .ui .r3x .big2{display:flex;gap:8px;margin:10px 10px 0}
#fl-ablauf .ui .r3x .big2 .pv{position:relative;flex:none;width:96px;aspect-ratio:4/5;border-radius:10px;background:linear-gradient(120deg,#DCE9FD,#F6F9FF 50%,#DCE9FD);box-shadow:inset 0 0 0 2px #0177FC;display:grid;place-items:center;color:#0177FC}#fl-ablauf .ui .r3x .big2 .pv svg{width:22px;height:24px}
#fl-ablauf .ui .r3x .big2 .pv small{position:absolute;bottom:6px;left:0;right:0;text-align:center;font:800 9.5px/1 var(--font)}
#fl-ablauf .ui .r3x .big2 .sm{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:6px;height:120px}#fl-ablauf .ui .r3x .big2 .sm span{min-height:0}
#fl-ablauf .ui .r3x .big2 .sm span{border-radius:8px;overflow:hidden;background:#fff;box-shadow:inset 0 0 0 1px #D5DCE8}#fl-ablauf .ui .r3x .big2 .sm img{width:100%;height:100%;object-fit:cover}
#fl-ablauf .ui .r3x .chs{display:flex;gap:5px;margin:10px 10px 0}
#fl-ablauf .ui .r3x .chs span{flex:1;display:flex;align-items:center;justify-content:center;gap:5px;height:26px;border-radius:8px;font:700 10.5px/1 var(--font)}
#fl-ablauf .ui .r3x .chs svg{width:10px;height:10px}
#fl-ablauf .ui .r3x .chs .d{background:#E6F6EC;color:#16A34A}#fl-ablauf .ui .r3x .chs .a{background:#0177FC;color:#fff}#fl-ablauf .ui .r3x .chs .w{background:#fff;color:#9AA2B6;box-shadow:inset 0 0 0 1px #E1E6EF}
/* 5F-Varianten */
#fl-ablauf .ui .r5x .avg.l em{left:0;right:auto}
#fl-ablauf .ui .r5x .bs.rd>span u{border-radius:7px}
#fl-ablauf .ui .r5x .best .go{flex:none;height:28px;padding:0 10px;border-radius:8px;background:#0177FC;color:#fff;display:flex;align-items:center;font:800 11px/1 var(--font)}
#fl-ablauf .ui .r5x .best.hl{background:#fff;box-shadow:inset 0 0 0 1.5px #0177FC}
#fl-ablauf .ui .r5x .best .ms{display:flex;gap:6px;margin-top:5px}
#fl-ablauf .ui .r5x .pls{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:10px}
#fl-ablauf .ui .r5x .pls span{padding:9px 10px;border-radius:11px;background:#F6F8FC}#fl-ablauf .ui .r5x .pls small{display:block;font:600 10px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r5x .pls b{display:block;margin-top:5px;font:800 15px/1 var(--font)}#fl-ablauf .ui .r5x .pls b em{font-style:normal;color:#16A34A;font-size:11px;margin-left:4px}
#fl-ablauf .ui .r5x .bs>span u i.v{position:absolute;left:50%;top:-16px;transform:translateX(-50%);font:800 9.5px/1 var(--font);font-style:normal;color:#5D6680;background:none;box-shadow:none;right:auto;bottom:auto}
/* 5D/5H-Varianten */
#fl-ablauf .ui .r5x .big .lg2{display:flex;gap:12px;margin-top:6px;font:600 10px/1 var(--font);color:#7D849B}#fl-ablauf .ui .r5x .big .lg2 span{display:inline-flex;align-items:center;gap:5px}#fl-ablauf .ui .r5x .big .lg2 i{width:12px;height:3px;border-radius:2px}
#fl-ablauf .ui .r5x .g3.ic span{display:flex;flex-direction:column}#fl-ablauf .ui .r5x .g3.ic span i{width:22px;height:22px;border-radius:7px;background:#fff;color:#0177FC;display:grid;place-items:center;margin-bottom:7px;box-shadow:0 0 0 1px #E3EAF5}#fl-ablauf .ui .r5x .g3.ic span i svg{width:12px;height:12px}
#fl-ablauf .ui .r5x .kc .mb{position:absolute;left:12px;right:12px;bottom:9px;display:flex;align-items:flex-end;gap:3px;height:22px}#fl-ablauf .ui .r5x .kc .mb u{flex:1;border-radius:2px;background:#C7DBFB}#fl-ablauf .ui .r5x .kc .mb u:last-child{background:#0177FC}
/* 6F auf der Seite: Auswahl volle Breite */
#fl-ablauf .ui .r6x .ls.full{margin:12px 0 0}
#fl-ablauf .ui .r6x .ls.full .rw{padding:11px 12px;border-radius:12px}
#fl-ablauf .ui .r6x .ls.full .rw b{font-size:12.5px}
#fl-ablauf .ui .r6x .ls.div{margin:12px 0 0;padding:4px 0;border-top:1px solid #EEF1F6;border-bottom:1px solid #EEF1F6}
#fl-ablauf .ui .r6x .ls.div .rw{box-shadow:none;border-radius:10px;padding:9px 6px}
#fl-ablauf .ui .r6x .ls.div .rw+.rw{margin-top:0;border-top:1px solid #F3F5F9}
#fl-ablauf .ui .r6x .ls.div .rw.on{background:#F3F8FF;box-shadow:none}
#fl-ablauf .ui .r6x .ms.kx .ai svg{width:15px;height:16px}
'''
KIT = f'<span class="tg b kx">{KIX}KI</span>'
# 2F mit Hero-KI-Symbol
S2F9 = f'''<div class="v7 r2x">{H("Ideen-Remix","Wähle Beiträge als Vorlage",KIT)}<div class="hr"></div>
{r2f("lena","@fitlab.berlin","Morgenroutine in 5 Schritten","instagram","12.400","89",True)}{r2f("jonas","@brandhaus","Der Workflow, der alles ändert","tiktok","24.100","312",True)}{r2f("mia","@studio.mira","Warum dieses Reel viral ging","instagram","8.200","42",False)}
<div class="bt kx">{KIX} 2 Beiträge remixen</div></div>'''
# 3F-Varianten
HD3 = f'<div class="hd3"><span class="rg">{ring(47.1)}<b>2/3</b></span><span class="tx"><b>KI erstellt 3 Beiträge</b><small>noch etwa 1 Minute</small></span><span class="tg g">{CK}1 Beitrag fertig</span></div><div class="hr"></div>'
DONE = r3row("sophie","Reel · Morgenroutine",("instagram","tiktok"),"Text, Bilder, Musik",OKR)
WAIT = r3row("sophie","Story · Fragerunde",("instagram",),"startet gleich",'<span class="wt"></span>')
CUP = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width:38%;height:38%"><path d="M5 9h11v5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8 3.5c0 1 1 1 1 2M12 3.5c0 1 1 1 1 2"/></svg>'
CAF = lambda g: f'<span style="display:grid;place-items:center;background:{g}">{CUP}<b>{CK}</b></span>'
STRIP = lambda nums=False: '<div class="strip">' + CAF('linear-gradient(135deg,#D6A877,#8A5A36)') + CAF('linear-gradient(135deg,#B98A62,#5E3B24)') + f'<span class="g">{KIX}</span>' + ''.join(f'<span>{"<em>"+str(n)+"</em>" if nums else ""}</span>' for n in (4,5)) + '</div>'
S3F1 = f'''<div class="v7 r3x">{HD3}{DONE}
<div class="ex">{r3row("sophie","Karussell · Café-Test",("instagram",),"Bilder entstehen",'<span class="pc">60 %</span>')}{STRIP(True)}<div class="sub2"><span>Bilder: 2 von 5 fertig</span><b>Bild 3 entsteht</b></div></div>{WAIT}</div>'''
S3F2 = f'''<div class="v7 r3x">{HD3}{DONE}
<div class="ex">{r3row("sophie","Karussell · Café-Test",("instagram",),"Bild 3 von 5",'<span class="pc">60 %</span>')}<div class="big2"><span class="pv">{KIX}<small>Bild 3</small></span><span class="sm"><span>{ph("mia")}</span><span>{ph("luca")}</span><span></span><span></span></span></div>
<div class="chs"><span class="d">{CK}Text</span><span class="a"><i class="sp"></i>Bilder</span><span class="w">Musik</span></div></div>{WAIT}</div>'''
S3F3 = f'''<div class="v7 r3x"><div class="nv"><div class="hd3"><span class="rg">{ring(47.1,"#5EA2FF","rgba(255,255,255,.15)")}<b>2/3</b></span><span class="tx"><b>KI erstellt 3 Beiträge</b><small>noch etwa 1 Minute</small></span></div><div class="seg3"><i><u style="width:100%"></u></i><i><u style="width:60%"></u></i><i></i></div></div>
{DONE}<div class="ex">{r3row("sophie","Karussell · Café-Test",("instagram",),"Bild 3 von 5",'<span class="pc">60 %</span>')}{STRIP()}</div>{WAIT}</div>'''
# 5F-Varianten
def bars2(cur, on=4, tip=None, avg=None, cls='solo', vals=None):
    out = ''
    for k, c in enumerate(cur):
        t = f'<span class="tp">{tip}</span>' if (tip and k == on) else ''
        v = f'<i class="v">{vals[k]}</i>' if vals and vals[k] else ''
        out += f'<span class="{"on" if k == on else ""}"><u style="height:{c}%">{t}{v}</u></span>'
    a = f'<div class="avg l" style="bottom:{avg}%"><em>Ø 520</em></div>' if avg else ''
    ax = ''.join(f'<span class="{"on" if k == on else ""}">{d}</span>' for k, d in enumerate(DAYS))
    return f'<div class="bs {cls}">{out}{a}</div><div class="ax">{ax}</div>'
B7 = [34,46,40,58,92,70,62]
S5F1 = f'''<div class="v7 r5x">{H("Interaktionen","letzte 7 Tage",DD)}
<div class="kp"><b>4.820</b><span class="tg g">{UP}24 %</span></div>
{bars2(B7,4,"1.240",48,"solo rd")}
<div class="best hl">{ph("sophie")}<span class="tx"><b>Karussell · Café-Test</b><small>Fr, 18:00 · 2,1× dein Schnitt</small></span><span class="go">Ansehen</span></div></div>'''
S5F2 = f'''<div class="v7 r5x">{H("Interaktionen","letzte 7 Tage",DD)}
<div class="kp"><b>4.820</b><span class="tg g">{UP}24 %</span></div>
{bars2(B7,4,None,48,"solo rd",["","","","","1.240","",""])}
<div class="best">{ph("sophie")}<span class="tx"><b>Karussell · Café-Test</b><span class="ms">{mets("1.240","89",True)}</span></span><span class="tg b">{TRD}2,1×</span></div></div>'''
S5F3 = f'''<div class="v7 r5x">{H("Interaktionen","letzte 7 Tage",DD)}
{bars2(B7,4,"1.240",48,"solo rd")}
<div class="pls"><span><small>Ø pro Tag</small><b>520</b></span><span><small>Bester Tag</small><b>Freitag<em>+138 %</em></b></span></div>
<div class="best">{ph("sophie")}<span class="tx"><b>Karussell · Café-Test</b><small>dein stärkster Beitrag</small></span><span class="go">Ansehen</span></div></div>'''
# 5D/5H-Varianten
AR = [(0,46),(50,40),(100,43),(150,30),(200,12),(250,20),(300,8)]
AR2 = [(0,48),(50,46),(100,40),(150,42),(200,34),(250,36),(300,30)]
S5H1 = f'''<div class="v7 r5x">{H("Diese Woche","alle Beiträge",DD)}
<div class="big"><div class="t1"><small>Interaktionen</small><span class="tg g">{UP}24 %</span></div><b>4.820</b><svg class="ar" viewBox="0 0 300 56" preserveAspectRatio="none"><path d="{curve(AR2)}" fill="none" stroke="#9AA2B6" stroke-width="2" stroke-dasharray="4 5"/><path d="{curve(AR)} L300,56 L0,56Z" fill="#0177FC" opacity=".15"/><path d="{curve(AR)}" fill="none" stroke="#0177FC" stroke-width="3"/></svg><div class="lg2"><span><i style="background:#0177FC"></i>diese Woche</span><span><i style="background:#9AA2B6"></i>Vorwoche</span></div></div>
<div class="g3 ic"><span><i>{BM}</i><small>Gespeichert</small><b>312</b><em>↑ 18 %</em></span><span><i>{CM}</i><small>Kommentare</small><b>189</b><em>↑ 9 %</em></span><span><i>{EYE}</i><small>Profilaufrufe</small><b>1.140</b><em>↑ 12 %</em></span></div>
<div class="bz">{CLK}Bester Zeitpunkt: Freitag, 18 Uhr</div></div>'''
def kcb(icon, lab, val, d, hs, on=False): return f'<div class="kc{" on" if on else ""}"><small>{icon}{lab}</small><b>{val}</b><span class="tg g">↑ {d}</span><span class="mb">{"".join(f"<u style=height:{h}%></u>" for h in hs)}</span></div>'
S5H2 = f'''<div class="v7 r5x">{H("Diese Woche","alle Beiträge",DD)}
<div class="gd">{kcb(HEART,"Interaktionen","4.820","24 %",[30,45,40,55,95,70,62],True)}{kcb(BM,"Gespeichert","312","18 %",[40,35,50,45,80,60,70])}{kcb(CM,"Kommentare","189","9 %",[50,45,55,48,70,52,60])}{kcb(EYE,"Profilaufrufe","1.140","12 %",[45,50,42,58,75,64,68])}</div>
<div class="heat"><small>{CLK}Bester Zeitpunkt: Freitag, 18 Uhr</small><div class="hs">{"".join(f'<span class="{"on" if k==4 else ""}"><i style="background:{HEAT[k]}"></i>{d}</span>' for k,d in enumerate(DAYS))}</div></div></div>'''
# 6F auf der Seite + Variante mit Trennlinien
def r6f9(t, on=False): return f'<div class="rw{" on" if on else ""}"><span class="rd">{CK if on else ""}</span><span class="tx"><b>{t}</b></span></div>'
def s6f(cls):
    return f'''<div class="v7 r6x">{H("KI-Vorschlag","aus deinen Auswertungen",KIT)}
<div class="ms kx"><span class="ai">{KIX}</span><p>Dein <b>Café-Test</b> lief gut. Soll ich daraus eine Serie machen?</p></div>
<div class="ls {cls}">{r6f9("Neue Cafés in deiner Stadt",True)}{r6f9("Flat-White-Ranking")}{r6f9("Café-Tour am Freitag")}</div>
<div class="wk">{WK}</div>
<div class="bt" style="margin-left:0">{CAL} Für Freitag, 18 Uhr einplanen</div></div>'''
S6F_FULL = s6f('full'); S6F_DIV = s6f('div')

VARIANTS9 = [
    ('02', 'auf der Seite: 2F mit KI-Symbol aus dem Hero', [('2F', 'steht auf der Seite', S2F9)]),
    ('03', 'Inhalte mit KI erstellen · 3F verbessert', [('3F', 'Runde 8', S3F), ('3F1', 'Bilderleiste über volle Breite, fertige Bilder mit Haken, „2 fertig · Bild 3 entsteht“', S3F1), ('3F2', 'Großes Feld für das Bild, das gerade entsteht, daneben die fertigen, darunter Schritte', S3F2), ('3F3', 'Dunkler Kopf mit Segmenten, Bilderleiste in der aktiven Zeile', S3F3)]),
    ('05', 'Ergebnisse auswerten · 5F verbessert', [('5F', 'Runde 8', S5F), ('5F1', 'Ø-Linie links beschriftet, stärkster Beitrag als Karte mit „Ansehen“', S5F1), ('5F2', 'Wert über dem besten Balken, Beitrag mit Herzen und Kommentaren', S5F2), ('5F3', 'Ohne große Zahl: Ø pro Tag und bester Tag als Kacheln, darunter der Beitrag', S5F3)]),
    ('05', 'Ergebnisse auswerten · Kennzahlen verbessert', [('5H', 'Runde 8', S5H), ('5H1', 'Hauptzahl mit Vorwoche gestrichelt, drei Kacheln mit Symbolen', S5H1), ('5G1', 'Vier Kacheln mit Mini-Balken pro Tag, bester Tag als Leiste', S5H2)]),
    ('06', 'auf der Seite: 6F mit KI-Symbol, Auswahl volle Breite', [('6F', 'steht auf der Seite: Auswahl als Knöpfe über die volle Breite', S6F_FULL), ('6F2', 'Alternative: Auswahl zwischen zwei Trennlinien', S6F_DIV)]),
]

# =================== Runde 11 · auf der Seite ===================
HD3P = f'<div class="hd3"><span class="rg">{ring(31.4)}<b>1/3</b></span><span class="tx"><b>KI erstellt 3 Beiträge</b><small>1 von 3 fertig · noch etwa 1 Minute</small></span></div><div class="hr" style="margin:10px 0 6px"></div>'
S3F1P = f'''<div class="v7 r3x">{HD3P}{DONE}
<div class="ex">{r3row("sophie","Karussell · Café-Test",("instagram",),"Bilder entstehen",'<span class="pc">60 %</span>')}{STRIP(True)}<div class="sub2"><span>Bilder: 2 von 5 fertig</span><b>Bild 3 entsteht</b></div></div>{WAIT}</div>'''

# =================== Runde 12 · Feinschliff ===================
CKB = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>'
CSS += '''
#fl-ablauf .ui .r2x .mp{background:#fff;box-shadow:inset 0 0 0 1px #E1E6EF;color:#3A4260}
#fl-ablauf .ui .r2x .mp.hot{background:#fff;box-shadow:inset 0 0 0 1px #F7C9D4;color:#00053D}
#fl-ablauf .ui .r2x .cb.ck2{width:22px;height:22px;border-radius:0;background:none!important;box-shadow:none!important;color:#C9D2E4}
#fl-ablauf .ui .r2x .cb.ck2.on{color:#0177FC}
#fl-ablauf .ui .r2x .cb.ck2 svg{width:18px;height:18px}
#fl-ablauf .ui .r3x .wt{box-shadow:none;border:2px dashed #C9D2E4}
'''
def r2f12(img, h, t, plat, l, c, on):
    return f'<div class="rw{" sel" if on else ""}"><span class="cb ck2{" on" if on else ""}">{CKB}</span>{th8(img,False)}<span class="tx"><b>{h}</b><em>{t}</em><span class="ms">{pi(plat)}{mets(l,c,on)}</span></span></div>'
S2F12 = f'''<div class="v7 r2x">{H("Ideen-Remix","Wähle Beiträge als Vorlage",KIT)}<div class="hr"></div>
{r2f12("lena","@fitlab.berlin","Morgenroutine in 5 Schritten","instagram","12.400","89",True)}{r2f12("jonas","@brandhaus","Der Workflow, der alles ändert","tiktok","24.100","312",True)}{r2f12("mia","@studio.mira","Warum dieses Reel viral ging","instagram","8.200","42",False)}
<div class="bt kx">{KIX} 2 Beiträge remixen</div></div>'''
