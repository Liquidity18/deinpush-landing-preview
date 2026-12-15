# Vergleichstabelle, Runde 2: V7–V12 (Ideen aus Linear, Notion u. a.)
import unterseiten as U
PL, CMP, YES, DASH, CK, SP, LP = U.PLANS, U.CMP, U.YES, U.DASH, U.CK, U.SP, U.LIVE_PRICING
NAMES = [p['n'] for p in PL]
INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.7v.1"/></svg>'
XI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="m8 8 8 8M16 8l-8 8"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'
GI = {'Wachstum & Interaktion': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/></svg>',
      'KI & Ausrichtung': SP,
      'Auswertung & Betreuung': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>'}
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
        return {'lin': f'<span class="ok">{CK}<i>Inklusive</i></span>', 'pill': '<span class="pl y">Inklusive</span>'}.get(mode, YES)
    if v == DASH:
        return {'lin': f'<span class="nx">{XI}<i>Nicht enthalten</i></span>', 'pill': '<span class="pl n">—</span>'}.get(mode, DASH)
    return {'lin': f'<span class="ok">{CK}<i>{v}</i></span>', 'pill': f'<span class="pl t">{v}</span>'}.get(mode, f'<span class="vtx">{v}</span>')
def rows(mode, tip=False, gicon=False, collapse=False):
    out = ''
    for gi, (g, rs) in enumerate(CMP):
        body = ''.join(f'''<div class="vr"><div class="f"><span>{r[0]}</span>{f'<button type="button" class="tip" aria-label="Info">{INFO}<em>{where(r)}</em></button>' if tip else ''}</div>{''.join(f'<div class="c{" top" if i == 1 else ""}">{val(v, mode)}</div>' for i, v in enumerate(r[1:]))}</div>''' for r in rs)
        gl = f'<span class="gi">{GI[g]}</span>' if gicon else ''
        if collapse:
            out += f'<details class="vg"{" open" if gi == 0 else ""}><summary>{gl}<b>{g}</b><span class="n">{len(rs)} Funktionen</span><i>{CHEV}</i></summary>{body}</details>'
        else:
            out += f'<div class="vgh">{gl}<b>{g}</b></div>{body}'
    return out
def table(cls, mode='def', tip=False, gicon=False, collapse=False, sticky=False, btn=True):
    return f'<div class="cmpw"><div class="vt2 {cls}">{head(btn, sticky)}{rows(mode, tip, gicon, collapse)}</div></div>'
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
.vt2 .vr .c{display:flex;justify-content:center;padding:14px 10px;text-align:center;font:700 14.5px/1.35 var(--font);color:var(--brand-navy)}
.vt2 .vtx{font-weight:700}
.vt2 .tip{position:relative;display:grid;place-items:center;width:20px;height:20px;padding:0;border:0;background:none;color:#A3ABBC;cursor:help}.vt2 .tip svg{width:16px;height:16px}
.vt2 .tip em{position:absolute;bottom:calc(100% + 8px);left:50%;z-index:9;width:220px;padding:10px 12px;border-radius:10px;background:var(--brand-navy);color:#fff;font:500 13px/1.45 var(--font);font-style:normal;text-align:left;transform:translateX(-50%);opacity:0;pointer-events:none;transition:opacity .15s}
.vt2 .tip:hover em,.vt2 .tip:focus em{opacity:1}.vt2 .tip:hover{color:var(--brand-blue)}
.vt2 .ok,.vt2 .nx{display:inline-flex;align-items:center;gap:8px;font:600 14px/1.3 var(--font)}.vt2 .ok i,.vt2 .nx i{font-style:normal}
.vt2 .ok svg{flex:none;width:18px;height:18px;padding:3px;border-radius:50%;background:var(--brand-navy);color:#fff}.vt2 .ok{color:var(--brand-navy)}
.vt2 .nx svg{flex:none;width:18px;height:18px;padding:3px;border-radius:50%;background:#E9ECF2;color:#9AA2B6}.vt2 .nx{color:#9AA2B6}
/* V7 */
.t7 .vr .c{justify-content:flex-start;padding-left:24px}.t7 .h{text-align:left;padding-left:24px}.t7 .h a{margin-left:0}
/* V8 */
.t8{position:relative}.t8 .h.top,.t8 .vr .c.top{background:#0B0F2E;color:#fff}
.t8 .h.top{border-radius:18px 18px 0 0;margin-top:-22px;padding-top:40px;box-shadow:0 -10px 30px -12px rgba(0,5,61,.5)}.t8 .h.top b,.t8 .h.top .pr em{color:#fff}.t8 .h.top .pr{color:#AEB7CF}.t8 .bdg{display:inline-block;top:12px;padding:5px 10px}
.t8 .vr .c.top .yes{background:rgba(110,231,160,.18);color:#6EE7A0}.t8 .vr .c.top .no{color:#4A5480}.t8 .vr .c.top .vtx{color:#fff}
.t8 .vgh{position:relative}.t8 .vgh::after{content:"";position:absolute;top:-1px;bottom:0;left:calc(1.45/4.45*100%);width:calc(1/4.45*100%);background:#0B0F2E}
.t8 .vgh{display:grid;grid-template-columns:var(--cols)}.t8 .vgh b{grid-column:1}
.t8 .vr:last-child .c.top{border-radius:0 0 18px 18px;box-shadow:0 20px 30px -16px rgba(0,5,61,.5)}
.t8 .vgh::after{content:none}.t8 .vgh{background:linear-gradient(90deg,transparent calc(2.45/4.45*100%),#0B0F2E 0,#0B0F2E calc(3.45/4.45*100%),transparent 0)}
/* V9 */
.t9 .vg{border-top:1px solid #EEF1F6}
.t9 summary{display:flex;align-items:center;gap:12px;padding:18px 22px;cursor:pointer;list-style:none}.t9 summary::-webkit-details-marker{display:none}
.t9 summary b{font:800 16px/1 var(--font);color:var(--brand-navy)}.t9 summary .n{padding:5px 9px;border-radius:99px;background:#F3F5F9;font:700 12px/1 var(--font);color:var(--muted)}
.t9 summary i{display:grid;margin-left:auto;color:var(--brand-navy)}.t9 summary i svg{width:18px;height:18px;transition:transform .2s}.t9 details[open] summary i svg{transform:rotate(180deg)}
.t9 .vr:hover{background:#F6F9FF}.t9 .vr .c.top{background:rgba(1,119,252,.04)}
/* V10 */
.t10 .vh{background:linear-gradient(120deg,#0177FC,#0049B8);border-radius:20px 20px 0 0}.t10 .h0 b,.t10 .h b,.t10 .h .pr em{color:#fff}.t10 .h0 span,.t10 .h .pr{color:#CFE2FF}
.t10 .h a{background:#fff;color:#0054C8}.t10 .h.top a{background:var(--brand-navy);color:#fff}
.t10 .pl{display:inline-flex;align-items:center;justify-content:center;min-width:92px;padding:7px 12px;border-radius:99px;font:700 13px/1 var(--font)}
.t10 .pl.y{background:#E6F6EC;color:#127A3D}.t10 .pl.n{background:#F3F5F9;color:#A3ABBC}.t10 .pl.t{background:var(--brand-sky);color:#0B4FB8}
.t10 .vr .c.top{background:rgba(1,119,252,.04)}
/* V11 */
.t11 .h{cursor:pointer;border-radius:14px;transition:background .15s}.t11 .h:hover{background:#F6F9FF}
.t11 .vh .h a{pointer-events:auto}
.t11[data-sel="0"] .c:nth-child(2),.t11[data-sel="1"] .c:nth-child(3),.t11[data-sel="2"] .c:nth-child(4){background:rgba(1,119,252,.07)}
.t11[data-sel="0"] .h:nth-child(2),.t11[data-sel="1"] .h:nth-child(3),.t11[data-sel="2"] .h:nth-child(4){background:rgba(1,119,252,.07);box-shadow:inset 0 -3px 0 var(--brand-blue)}
.t11 .c.top{background:none}
/* V12 */
.t12{background:none;box-shadow:none;border-radius:0}.t12 .vh{border-radius:0;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-bottom:2px solid var(--brand-navy)}
.t12 .vgh{padding:40px 0 14px;border-top:0;font:900 22px/1 var(--font);letter-spacing:0;text-transform:none}.t12 .vr{border-top:1px solid rgba(0,5,61,.08)}.t12 .vr .f{padding-left:0}.t12 .h0{padding-left:0}
.t12 .h a{background:#fff;color:var(--brand-navy);box-shadow:inset 0 0 0 1.5px #D2DAE8}.t12 .h.top a{background:var(--brand-blue);color:#fff;box-shadow:none}
@media(max-width:900px){.vt2{--cols:1.2fr repeat(3,1fr)}.vt2 .h a{display:none}.vt2 .vr .f{padding:12px}.vt2 .vr .c{padding:12px 4px;font-size:12.5px}.vt2 .ok i,.vt2 .nx i{display:none}.vt2 .h0{padding:12px}.vt2 .h0 b{font-size:15px}.vt2 .h .pr em{font-size:16px}.t7 .vr .c{justify-content:center;padding-left:4px}.t7 .h{text-align:center;padding-left:4px}}
'''
JS = '''<script>document.querySelectorAll('.t11').forEach(t=>{t.dataset.sel='1';t.querySelectorAll('.vh .h').forEach((h,i)=>h.addEventListener('click',e=>{if(e.target.closest('a'))return;t.dataset.sel=String(i)}))})</script>'''
CSS += '.t8 .vr{border-top-color:#F0F2F7}.t8 .vr .c.top{box-shadow:0 -1px 0 #1B2046}\n'
