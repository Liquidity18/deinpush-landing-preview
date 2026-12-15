# Vergleichstabelle, Runde 2: V7–V12 (Ideen aus Linear, Notion u. a.)
import unterseiten as U
PL, CMP, YES, DASH, CK, SP, LP = U.PLANS, U.CMP, U.YES, U.DASH, U.CK, U.SP, U.LIVE_PRICING
NAMES = [p['n'] for p in PL]
INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.7v.1"/></svg>'
XI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="m7 7 10 10M17 7 7 17"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'
GI = {'Wachstum & Interaktion': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/></svg>',
      'KI & Ausrichtung': SP,
      'Auswertung & Betreuung': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>'}
def _i(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
FIC = {
 'Kern-Automatik': _i('<circle cx="12" cy="12" r="3"/><path d="M12 3v2.5M12 18.5V21M3 12h2.5M18.5 12H21M5.6 5.6l1.8 1.8M16.6 16.6l1.8 1.8M5.6 18.4l1.8-1.8M16.6 7.4l1.8-1.8"/>'),
 'Zielgruppensuche': _i('<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/>'),
 'Wachstum rund um die Uhr': _i('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'),
 'DeinPush AI': None,
 'Profil-Optimierer': _i('<circle cx="12" cy="8" r="3.8"/><path d="M4.5 20c1.3-3.6 4.1-5.5 7.5-5.5s6.2 1.9 7.5 5.5"/>'),
 'Ausrichtung auf Mitbewerber & Nische': _i('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1" fill="currentColor"/>'),
 'Ortsfilter': _i('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>'),
 'Demografie-Filter': _i('<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19c.9-3 3-4.6 5.5-4.6s4.6 1.6 5.5 4.6"/><path d="M16 6a3 3 0 0 1 0 5.6M17.5 14.6c1.6.6 2.6 2 3 4.4"/>'),
 'Ausrichtung nach Sprache': _i('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.5 5.2 3.5 8.5s-1.1 6.1-3.5 8.5c-2.4-2.4-3.5-5.2-3.5-8.5s1.1-6.1 3.5-8.5z"/>'),
 'KI-Beiträge / Monat': _i('<rect x="4" y="4" width="16" height="16" rx="3"/><path d="m4 15 4.5-4 4 3.5 3-2.5L20 15"/><circle cx="15" cy="8.5" r="1.4"/>'),
 'Auswertung in Echtzeit': _i('<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'),
 'Boost Post': _i('<path d="M13 3 5 13.5h6L10 21l8-10.5h-6z"/>'),
 'Inhalts-Vorlagen': _i('<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M4 10h16M10 10v10"/>'),
 'Wöchentliche PDF-Berichte': _i('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 14h6M9 17.5h4"/>'),
 'Persönlicher Ansprechpartner': _i('<path d="M20 12a8 8 0 0 1-11.6 7.1L4 20l1-4.2A8 8 0 1 1 20 12z"/>'),
}
FIC['DeinPush AI'] = SP
def where(r):
    inc = [NAMES[i] for i, v in enumerate(r[1:]) if v != DASH]
    if len(inc) == 3: return 'In allen Plänen enthalten.'
    if len(inc) == 1: return f'Nur in {inc[0]} enthalten.'
    return f'In {" und ".join(inc)} enthalten.'
def head(cls_btn=True, sticky=False):
    cells = ''.join(f'''<div class="h{' top' if p.get('top') else ''}">{'<span class="bdg">Beliebt</span>' if p.get('top') else ''}<b>{p['n']}</b><span class="pr"><em data-m="{p['m'][0]} €" data-y="{p['y'][0]} €">{p['m'][0]} €</em>/Monat</span>{f'<a href="{LP}">Starten</a>' if cls_btn else ''}</div>''' for p in PL)
    return f'<div class="vh{" st" if sticky else ""}"><div class="h0"><b>Pläne vergleichen</b><span>Alle Preise inkl. MwSt.</span></div>{cells}</div>'
def val(v, mode):
    if v == YES:
        return {'lin': f'<span class="ok yy">{CK}<i>Inklusive</i></span>', 'pill': '<span class="pl y">Inklusive</span>'}.get(mode, YES)
    if v == DASH:
        return {'lin': f'<span class="nx">{XI}<i>Nicht enthalten</i></span>', 'pill': '<span class="pl n">—</span>'}.get(mode, DASH)
    return {'lin': f'<span class="ok">{CK}<i>{v}</i></span>', 'pill': f'<span class="pl t">{v}</span>'}.get(mode, f'<span class="vtx">{v}</span>')
def rows(mode, tip=False, gicon=False, collapse=False, fic=False):
    out = ''
    for gi, (g, rs) in enumerate(CMP):
        body = ''.join(f'''<div class="vr"><div class="f">{('<i class="fi">'+FIC.get(r[0],'')+'</i>') if fic else ''}<span>{r[0]}</span>{f'<button type="button" class="tip" aria-label="Info">{INFO}<em>{where(r)}</em></button>' if tip else ''}</div>{''.join(f'<div class="vc{" top" if i == 1 else ""}">{val(v, mode)}</div>' for i, v in enumerate(r[1:]))}</div>''' for r in rs)
        gl = f'<span class="gi">{GI[g]}</span>' if gicon else ''
        if collapse:
            out += f'<details class="vg"{" open" if gi == 0 else ""}><summary>{gl}<b>{g}</b><span class="n">{len(rs)} Funktionen</span><i>{CHEV}</i></summary>{body}</details>'
        else:
            out += f'<div class="vgh">{gl}<b>{g}</b></div>{body}'
    return out
def table(cls, mode='def', tip=False, gicon=False, collapse=False, sticky=False, btn=True, fic=False, hk=None):
    hd = head(btn, sticky) if not hk else head_v(hk).replace('class="vh ', 'class="vh st ' if sticky else 'class="vh ', 1)
    if 'nl' in cls: hd = hd.replace('class="vh st', 'class="vh st nl', 1)
    return f'<div class="cmpw"><div class="vt2 {cls}">{hd}{rows(mode, tip, gicon, collapse, fic)}</div></div>'
def variants():
    return [
        ('V7', 'Wie bei Linear: Kopf mit Tarifen bleibt beim Scrollen oben stehen, „Inklusive“ / „Nicht enthalten“ als Text mit Icon, i-Symbol zeigt, in welchen Plänen etwas enthalten ist', table('t7', 'lin', tip=True, sticky=True), 'ov'),
        ('V8', 'Plus-Spalte als erhabene dunkle Karte über die ganze Tabelle, mit Abzeichen „Beliebt“', table('t8'), ''),
        ('V9', 'Gruppen mit Icon und Anzahl, zum Auf- und Zuklappen; Zeile wird beim Darüberfahren markiert', table('t9', gicon=True, collapse=True, tip=True), ''),
        ('V10', 'Werte als farbige Pillen („Inklusive“, „15/Monat“, „—“), Kopf mit Verlauf', table('t10', 'pill', gicon=True), ''),
        ('V11', 'Spalte wählen: Klick auf einen Tarif hebt seine Spalte hervor (Standard: Plus)', table('t11', tip=True) , ''),
        ('V12', 'Ganz ruhig und luftig: keine Kästen, nur Linien, große Gruppen-Überschriften, Kopf bleibt oben', table('t12', 'lin', sticky=True, gicon=True), 'ov'),
    ]
CSS = '''
.vframe.ov{overflow:visible}
.vt2{max-width:1260px;margin:0 auto;border-radius:20px;background:#fff;box-shadow:0 0 0 1px #E6E9F1;text-align:left;--cols:1.45fr repeat(3,1fr)}
.vt2 .vh,.vt2 .vr{display:grid;grid-template-columns:var(--cols);align-items:center}
.vt2 .vh{padding:8px 0;border-radius:20px 20px 0 0;background:#fff}
.vt2 .vh.st{position:sticky;top:72px;z-index:5;box-shadow:0 1px 0 #E6E9F1}
.vt2 .h0{padding:18px 22px}.vt2 .h0 b{display:block;font:900 20px/1.2 var(--font);color:var(--brand-navy)}.vt2 .h0 span{display:block;margin-top:6px;font:500 13px/1 var(--font);color:var(--muted)}
.vt2 .h{position:relative;padding:18px 14px;text-align:center}
.vt2 .h b{display:block;font:800 17px/1 var(--font);color:var(--brand-navy)}
.vt2 .h .pr{display:block;margin-top:8px;font:600 12.5px/1 var(--font);color:var(--muted)}.vt2 .h .pr em{margin-right:3px;font:900 22px/1 var(--font);font-style:normal;color:var(--brand-navy)}
.vt2 .h a{display:flex;align-items:center;justify-content:center;max-width:180px;height:38px;margin:12px auto 0;border-radius:99px;background:var(--brand-navy);color:#fff;font:800 13.5px/1 var(--font);text-decoration:none}
.vt2 .h.top a{background:var(--brand-blue)}
.vt2 .bdg{position:absolute;top:2px;left:50%;transform:translateX(-50%);display:none;padding:4px 9px;border-radius:99px;background:var(--brand-blue);color:#fff;font:800 11px/1 var(--font)}
.vt2 .vgh{display:flex;align-items:center;gap:10px;padding:22px 22px 10px;border-top:1px solid #EEF1F6;font:800 13px/1 var(--font);letter-spacing:.06em;text-transform:uppercase;color:var(--brand-navy)}
.vt2 .gi{display:grid;place-items:center;width:30px;height:30px;border-radius:9px;background:var(--brand-sky);color:var(--brand-blue)}.vt2 .gi svg{width:16px;height:16px}
.vt2 .vr{border-top:1px solid #F0F2F7}
.vt2 .vr .f{display:flex;align-items:center;gap:8px;padding:14px 22px;font:500 15px/1.35 var(--font);color:#3D4566}
.vt2 .vr .vc{display:flex;justify-content:center;padding:14px 10px;text-align:center;font:700 14.5px/1.35 var(--font);color:var(--brand-navy)}
.vt2 .vtx{font-weight:700}
.vt2 .tip{position:relative;display:grid;place-items:center;width:20px;height:20px;padding:0;border:0;background:none;color:#A3ABBC;cursor:help}.vt2 .tip svg{width:16px;height:16px}
.vt2 .tip em{position:absolute;bottom:calc(100% + 8px);left:50%;z-index:9;width:220px;padding:10px 12px;border-radius:10px;background:var(--brand-navy);color:#fff;font:500 13px/1.45 var(--font);font-style:normal;text-align:left;transform:translateX(-50%);opacity:0;pointer-events:none;transition:opacity .15s}
.vt2 .tip:hover em,.vt2 .tip:focus em{opacity:1}.vt2 .tip:hover{color:var(--brand-blue)}
.vt2 .ok,.vt2 .nx{display:inline-flex;align-items:center;gap:8px;font:600 14px/1.3 var(--font)}.vt2 .ok i,.vt2 .nx i{font-style:normal}
.vt2 .ok svg{flex:none;width:18px;height:18px;padding:3px;border-radius:50%;background:var(--brand-navy);color:#fff}.vt2 .ok{color:var(--brand-navy)}
.vt2 .nx svg{flex:none;width:18px;height:18px;padding:2.5px;border-radius:50%;background:#E9ECF2;color:#9AA2B6}.vt2 .nx{color:#9AA2B6}
/* V7 */
.t7 .vr .vc{justify-content:flex-start;padding-left:24px;text-align:left}.t7 .ok,.t7 .nx{align-items:flex-start;text-align:left}.t7 .ok svg,.t7 .nx svg{margin-top:1px}.t7 .h{text-align:left;padding-left:24px}.t7 .h a{margin-left:0}
/* V8 */
.t8{position:relative}.t8 .h.top,.t8 .vr .vc.top{background:#0B0F2E;color:#fff}
.t8 .h.top{border-radius:18px 18px 0 0;margin-top:-22px;padding-top:40px;box-shadow:0 -10px 30px -12px rgba(0,5,61,.5)}.t8 .h.top b,.t8 .h.top .pr em{color:#fff}.t8 .h.top .pr{color:#AEB7CF}.t8 .bdg{display:inline-block;top:12px;padding:5px 10px}
.t8 .vr .vc.top .yes{background:rgba(110,231,160,.18);color:#6EE7A0}.t8 .vr .vc.top .no{color:#4A5480}.t8 .vr .vc.top .vtx{color:#fff}
.t8 .vgh{position:relative}.t8 .vgh::after{content:"";position:absolute;top:-1px;bottom:0;left:calc(1.45/4.45*100%);width:calc(1/4.45*100%);background:#0B0F2E}
.t8 .vgh{display:grid;grid-template-columns:var(--cols)}.t8 .vgh b{grid-column:1}
.t8 .vr:last-child .vc.top{border-radius:0 0 18px 18px;box-shadow:0 20px 30px -16px rgba(0,5,61,.5)}
.t8 .vgh::after{content:none}.t8 .vgh{background:linear-gradient(90deg,transparent calc(2.45/4.45*100%),#0B0F2E 0,#0B0F2E calc(3.45/4.45*100%),transparent 0)}
/* V9 */
.t9 .vg{border-top:1px solid #EEF1F6}
.t9 summary{display:flex;align-items:center;gap:12px;padding:18px 22px;cursor:pointer;list-style:none}.t9 summary::-webkit-details-marker{display:none}
.t9 summary b{font:800 16px/1 var(--font);color:var(--brand-navy)}.t9 summary .n{padding:5px 9px;border-radius:99px;background:#F3F5F9;font:700 12px/1 var(--font);color:var(--muted)}
.t9 summary i{display:grid;margin-left:auto;color:var(--brand-navy)}.t9 summary i svg{width:18px;height:18px;transition:transform .2s}.t9 details[open] summary i svg{transform:rotate(180deg)}
.t9 .vr:hover{background:#F6F9FF}.t9 .vr .vc.top{background:rgba(1,119,252,.04)}
/* V10 */
.t10 .vh{background:linear-gradient(120deg,#0177FC,#0049B8);border-radius:20px 20px 0 0}.t10 .h0 b,.t10 .h b,.t10 .h .pr em{color:#fff}.t10 .h0 span,.t10 .h .pr{color:#CFE2FF}
.t10 .h a{background:#fff;color:#0054C8}.t10 .h.top a{background:var(--brand-navy);color:#fff}
.t10 .pl{display:inline-flex;align-items:center;justify-content:center;min-width:92px;padding:7px 12px;border-radius:99px;font:700 13px/1 var(--font)}
.t10 .pl.y{background:#E6F6EC;color:#127A3D}.t10 .pl.n{background:#F3F5F9;color:#A3ABBC}.t10 .pl.t{background:var(--brand-sky);color:#0B4FB8}
.t10 .vr .vc.top{background:rgba(1,119,252,.04)}
/* V11 */
.t11 .h{cursor:pointer;border-radius:14px;transition:background .15s}.t11 .h:hover{background:#F6F9FF}
.t11 .vh .h a{pointer-events:auto}
.t11[data-sel="0"] .vc:nth-child(2),.t11[data-sel="1"] .vc:nth-child(3),.t11[data-sel="2"] .vc:nth-child(4){background:rgba(1,119,252,.07)}
.t11[data-sel="0"] .h:nth-child(2),.t11[data-sel="1"] .h:nth-child(3),.t11[data-sel="2"] .h:nth-child(4){background:rgba(1,119,252,.07);box-shadow:inset 0 -3px 0 var(--brand-blue)}
.t11 .vc.top{background:none}
/* V12 */
.t12{background:none;box-shadow:none;border-radius:0}.t12 .vh{border-radius:0;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-bottom:2px solid var(--brand-navy)}
.t12 .vgh{padding:40px 0 14px;border-top:0;font:900 22px/1 var(--font);letter-spacing:0;text-transform:none}.t12 .vr{border-top:1px solid rgba(0,5,61,.08)}.t12 .vr .f{padding-left:0}.t12 .h0{padding-left:0}
.t12 .h a{background:#fff;color:var(--brand-navy);box-shadow:inset 0 0 0 1.5px #D2DAE8}.t12 .h.top a{background:var(--brand-blue);color:#fff;box-shadow:none}
@media(max-width:900px){.vt2{--cols:1.2fr repeat(3,1fr)}.vt2 .h a{display:none}.vt2 .vr .f{padding:12px}.vt2 .vr .vc{padding:12px 4px;font-size:12.5px}.vt2 .ok i,.vt2 .nx i{display:none}.vt2 .h0{padding:12px}.vt2 .h0 b{font-size:15px}.vt2 .h .pr em{font-size:16px}.t7 .vr .vc{justify-content:center;padding-left:4px}.t7 .h{text-align:center;padding-left:4px}}
'''
JS = '''<script>document.querySelectorAll('.t11').forEach(t=>{t.dataset.sel='1';t.querySelectorAll('.vh .h').forEach((h,i)=>h.addEventListener('click',e=>{if(e.target.closest('a'))return;t.dataset.sel=String(i)}))})</script>'''
CSS += '.t8 .vr{border-top-color:#F0F2F7}.t8 .vr .vc.top{box-shadow:0 -1px 0 #1B2046}\n'

# ---- Varianten für den Kopf von V7 ----
ARRW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9.5 6 6 6-6 6"/></svg>'
FIRE_ = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12.0625 2.06484C11.7729 1.93785 11.4876 2.02669 11.3041 2.21358C11.1259 2.39512 11.0367 2.67219 11.0992 2.95154C11.1979 3.39249 11.25 3.85124 11.25 4.32246C11.25 5.3983 10.9789 6.15181 10.5123 6.77645C10.038 7.41143 9.35149 7.92839 8.48466 8.51168L8.34179 8.64879C6.48195 9.85034 5.25 11.9424 5.25 14.3225C5.25 18.0504 8.27208 21.0725 12 21.0725C15.7279 21.0725 18.75 18.0504 18.75 14.3225C18.75 13.2279 18.4893 12.1935 18.0264 11.2787C17.9887 11.2043 17.9164 11.1535 17.8336 11.1434C17.7508 11.1333 17.6684 11.1651 17.614 11.2283L17.4064 11.4702C16.5281 12.4964 15.8193 13.3246 14.3662 13.6945C14.3044 13.7102 14.266 13.6985 14.2387 13.6815C14.2067 13.6615 14.1716 13.6215 14.1476 13.5576C14.0975 13.4245 14.119 13.2547 14.2216 13.1434C14.9988 12.3008 15.5509 11.157 15.7482 9.52993C16.1177 6.48203 14.7325 3.23543 12.0625 2.06484Z"/></svg>'
def _pr(p):
    return f'<em data-m="{p["m"][0]} €" data-y="{p["y"][0]} €">{p["m"][0]} €</em>'
def head_v(k):
    if k == 'k1':
        return head(True, False)
    cells = ''
    for p in PL:
        top = ' top' if p.get('top') else ''
        if k == 'k2':
            cells += f'''<div class="h hk2{top}"><div class="nm"><span class="pi">{p['ic']}</span><b>{p['n']}</b>{'<span class="fb">'+FIRE_+'Beliebt</span>' if top else ''}</div><span class="pr">{_pr(p)}/Monat</span><a href="{LP}">Jetzt starten {ARRW}</a></div>'''
        elif k == 'k3':
            cells += f'''<div class="h hk3{top}"><div class="ln"><b>{p['n']}</b><span class="pr">{_pr(p)}<small>/Monat</small></span></div><a href="{LP}">Starten {ARRW}</a></div>'''
        elif k == 'k4':
            cells += f'''<div class="h hk4{top}"><div class="cd">{'<span class="fb">'+FIRE_+'Beliebt</span>' if top else ''}<b>{p['n']}</b><span class="pr">{_pr(p)}/Monat</span><a href="{LP}">Starten</a></div></div>'''
        elif k == 'k5':
            cells += f'''<div class="h hk5{top}"><b>{p['n']}</b><span class="pr">{_pr(p)}/Monat</span><span class="dy" data-m="{p['m'][1]} € pro Tag" data-y="{p['y'][1]} € pro Tag">{p['m'][1]} € pro Tag</span><a href="{LP}">Starten</a></div>'''
        elif k == 'k6':
            cells += f'''<div class="h hk6{top}"><div class="nm"><span class="pi">{p['ic']}</span><span><b>{p['n']}</b><span class="pr">{_pr(p)}/Monat</span></span></div><a href="{LP}">{ARRW}</a></div>'''
    left = {'k5': '<div class="h0"><b>Pläne vergleichen</b><div class="sw2 tg1 mini"><button type="button" class="on" data-k="m">Monatlich</button><button type="button" data-k="y">Jährlich</button></div></div>'}.get(k, '<div class="h0"><b>Pläne vergleichen</b><span>Alle Preise inkl. MwSt.</span></div>')
    return f'<div class="vh hv-{k}">{left}{cells}</div>'
def head_variants():
    first = rows('lin', True).split('<div class="vgh">')[1]
    body = '<div class="vgh">' + first
    out = []
    for k, t in (('k1', 'aktuell'), ('k2', 'Tarif-Icon vor dem Namen, „Beliebt“ mit Flamme bei Plus, Button „Jetzt starten“ mit Pfeil'),
                 ('k3', 'Kompakt: Name und Preis in einer Zeile, Button mit Pfeil darunter – Kopf wird flacher'),
                 ('k4', 'Jeder Tarif als kleine Karte, Plus dunkel mit Flamme'), ('k5', 'Links Umschalter Monatlich/Jährlich statt „inkl. MwSt.“, unter dem Preis „… € pro Tag“'),
                 ('k6', 'Nur Icon, Name und Preis; rechts quadratischer Pfeil-Button – sehr schlank')):
        out.append((k.upper(), t, f'<div class="cmpw"><div class="vt2 t7">{head_v(k)}{body}</div></div>'))
    return out
CSS += '''
.vh .hk2,.vh .hk3,.vh .hk4,.vh .hk5,.vh .hk6{text-align:left;padding-left:24px}
.hk2 .nm{display:flex;align-items:center;gap:10px}.hk2 .pi,.hk6 .pi{display:grid;place-items:center;flex:none;width:36px;height:36px;border-radius:8px;background:var(--brand-sky);color:var(--brand-blue)}.hk2 .pi svg,.hk6 .pi svg{width:20px;height:20px}
.vt2 .fb{position:static;display:inline-flex;align-items:center;gap:4px;padding:5px 9px;border-radius:99px;background:var(--brand-blue);color:#fff;font:800 11.5px/1 var(--font)}.vt2 .fb svg{width:12px;height:12px;color:#FFB547}
.vt2 .vh .hk2 a,.vt2 .vh .hk3 a{display:inline-flex;gap:6px;max-width:none;width:100%;margin:12px 0 0}.vt2 .vh a svg{width:15px;height:15px}
.hk3 .ln{display:flex;align-items:baseline;justify-content:space-between;gap:8px}.hk3 .pr{margin:0}.hk3 .pr small{font:600 12px/1 var(--font);color:var(--muted)}
.vt2 .vh .hk3 a{height:34px;background:#fff;color:var(--brand-navy);box-shadow:inset 0 0 0 1.5px #D2DAE8}.vt2 .vh .hk3.top a{background:var(--brand-blue);color:#fff;box-shadow:none}
.hk4{padding:10px 8px!important}.hk4 .cd{padding:16px;border-radius:8px;background:#F6F8FC}.hk4.top .cd{background:#0B0F2E}.hk4.top b,.hk4.top .pr em{color:#fff!important}.hk4.top .pr{color:#AEB7CF}.hk4 .fb{margin-bottom:8px}
.vt2 .vh .hk4 a{max-width:none;margin:12px 0 0}.vt2 .vh .hk4.top a{background:var(--brand-blue)}
.hk5 .dy{display:inline-block;margin-top:8px;padding:5px 8px;border-radius:6px;background:#E6F6EC;color:#127A3D;font:800 12px/1 var(--font)}.vt2 .vh .hk5 a{margin:12px 0 0}
.sw2.mini{margin:12px 0 0;padding:4px}.sw2.mini button{height:32px;padding:0 12px;font-size:13px}
.hk6{display:flex;align-items:center;justify-content:space-between;gap:10px;padding-right:20px!important}.hk6 .nm{display:flex;align-items:center;gap:10px}.hk6 .pr{margin-top:4px!important}
.vt2 .vh .hk6 a{flex:none;width:40px;height:40px;margin:0;padding:0;border-radius:8px}
'''
CSS += """
.vt2{padding-bottom:10px}.vt2 .vr .f,.vt2 .vgh,.vt2 .h0{padding-left:28px}
.vt2 .fi{display:grid;place-items:center;flex:none;width:30px;height:30px;border-radius:8px;background:#F3F5F9;color:var(--brand-navy)}.vt2 .fi svg{width:17px;height:17px}
.vt2 .vr .f{gap:10px}
"""
# ---- Varianten für die ganze Tabelle (Basis V7) ----
def table_variants():
    base = dict(mode='lin', tip=True, sticky=False, fic=True)
    return [
        ('W1', 'Wie jetzt auf der Seite (mit Icons, größeren Kreuzen, mehr Luft)', table('t7', **base)),
        ('W2', 'Gruppen-Überschrift als hellblaues Band mit Icon, Zeilen etwas höher', table('t7 w2', gicon=True, **base)),
        ('W3', 'Plus-Spalte durchgehend zart blau hinterlegt, oben und unten gerundet', table('t7 w3', **base)),
        ('W4', 'Zeilen abwechselnd hell, ohne Trennlinien', table('t7 w4', **base)),
        ('W5', 'Jede Gruppe als eigener Block mit Abstand', table('t7 w5', gicon=True, **base)),
        ('W6', 'Zeile beim Darüberfahren blau markiert, Icons der Funktionen blau', table('t7 w6', **base)),
        ('W7', 'Nur Icons für „Inklusive“ / „Nicht enthalten“, Texte wie „KI-gestützte Zielgruppensuche“ bleiben', table('t7 w7', **base)),
        ('W8', 'Wie W7, Icons mittig in der Spalte', table('t7 w7 w8', **base)),
    ]
CSS += """
.w2 .vgh{margin:10px 14px 4px;padding:12px 14px;border:0;border-radius:8px;background:var(--brand-sky);color:#0B4FB8}.w2 .vgh .gi{background:#fff}.w2 .vr .f,.w2 .vr .vc{padding-top:17px;padding-bottom:17px}
.w3 .vr .vc:nth-child(3),.w3 .vh .h:nth-child(3){background:rgba(1,119,252,.05)}.w3 .vh .h:nth-child(3){border-radius:12px 12px 0 0}.w3 .vr:last-child .vc:nth-child(3){border-radius:0 0 12px 12px}
.w4 .vr{border-top:0}.w4 .vr:nth-of-type(even){background:#F7F9FC}.w4 .vgh{border-top:0;padding-top:28px}
.w5{background:none;box-shadow:none;padding:0}.w5 .vh{border-radius:16px;box-shadow:0 0 0 1px #E6E9F1;margin-bottom:14px}.w5 .vgh{margin-top:14px;border:0;border-radius:16px 16px 0 0;background:#fff;box-shadow:0 0 0 1px #E6E9F1;padding:18px 28px 14px}
.w5 .vr{background:#fff;box-shadow:1px 0 0 #E6E9F1,-1px 0 0 #E6E9F1}
.w7 .yy i,.w7 .nx i{display:none}.w7 .yy svg,.w7 .nx svg{width:22px;height:22px}
.w8 .vr .vc{justify-content:center;padding-left:10px}.w8 .vh .h{text-align:center;padding-left:14px}.w8 .vh .h a{margin-left:auto}.w8 .ok:not(.yy){text-align:center}
.w6 .vr{transition:background .12s}.w6 .vr:hover{background:#F3F8FF}.w6 .fi{background:var(--brand-sky);color:var(--brand-blue)}
"""
CSS += """
.w8 .ok:not(.yy) svg{display:none}.w8 .ok:not(.yy){justify-content:center;width:100%}.w8 .ok:not(.yy) i{display:block;width:100%;text-align:center}
.vt2 .vh.st.nl{box-shadow:none}.vt2 .vh.st.nl.stuck{box-shadow:0 1px 0 #E6E9F1}
.wp .vr .vc:nth-child(3),.wp .vh .h:nth-child(3){background:rgba(1,119,252,.05)}.wp .vh .h:nth-child(3){border-radius:12px 12px 0 0}.wp .vr:last-child .vc:nth-child(3){border-radius:0 0 12px 12px}
.wp .vgh{background:linear-gradient(90deg,transparent calc(2.45/4.45*100%),rgba(1,119,252,.05) 0,rgba(1,119,252,.05) calc(3.45/4.45*100%),transparent 0)}
"""
STUCK_JS = """<script>(function(){document.querySelectorAll('.vh.st.nl').forEach(h=>{const f=()=>{const t=h.getBoundingClientRect().top;h.classList.toggle('stuck',t<=parseFloat(getComputedStyle(h).top)+1&&h.parentElement.getBoundingClientRect().top<t-1)};addEventListener('scroll',f,{passive:true});f()})})();</script>"""
CSS += """
.vt2 .vr{align-items:stretch}.vt2 .vr .f,.vt2 .vr .vc{align-items:center}.vt2 .vh{align-items:stretch}
.sw2.mini{display:inline-flex;margin:14px 0 0;padding:4px;border-radius:99px!important}.sw2.mini button{height:36px;padding:0 16px;border-radius:99px;font-size:14px}
"""
CSS += """
.w8 .vh .h{padding-left:14px!important;padding-right:14px!important;text-align:center}.vt2.w8 .vh .h a{margin:12px auto 0!important;width:100%;max-width:180px}
"""
CSS += """
.wp .vh{padding-top:10px;padding-bottom:0}.wp .vh .h{padding-top:24px;padding-bottom:22px}.wp .vh .h0{align-self:center}
"""
CSS += """
.vt2 .vh>*,.vt2 .vr>*{min-width:0}
@media(max-width:900px){.vt2 .sw2.mini,.vt2 .hk5 .dy{display:none}.vt2 .vh .h{padding:14px 4px!important}.vt2 .h b{font-size:14px}.vt2 .h .pr{font-size:10.5px}.vt2 .h .pr em{display:block;margin:0 0 2px;font-size:16px}.vt2 .vr .f{padding-left:12px!important;gap:6px}.vt2 .fi{display:none}.vt2 .vr .f span{font-size:13px}.vt2 .h0{padding-left:12px!important}}
"""
CSS += """
.vt2 .vh+.vgh{border-top:0}
"""
CSS += """
@media(max-width:900px){.vt2 .vr .vc{padding:12px 3px}.vt2 .ok i,.vt2 .vtx{font-size:11px;line-height:1.3;hyphens:auto;-webkit-hyphens:auto;overflow-wrap:anywhere}.vt2 .vr .f span{hyphens:auto;-webkit-hyphens:auto}}
"""
CSS += """
@media(max-width:900px){.wp .vgh{background:linear-gradient(90deg,transparent calc(2.2/4.2*100%),rgba(1,119,252,.05) 0,rgba(1,119,252,.05) calc(3.2/4.2*100%),transparent 0)}}
"""
