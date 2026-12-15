# Varianten für alle Abschnitte von Preise und Kontakt -> unterseiten-varianten.html
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
import unterseiten as U   # erzeugt dabei auch preise.html / kontakt.html neu

R = U.R
SP, CK, ARR, MAIL, COPY, EXT, SHIELD = U.SP, U.CK, U.ARR, U.MAIL, U.COPY, U.EXT, U.SHIELD
PL = U.PLANS
LP = U.LIVE_PRICING
MAILADR = U.MAILADR
I_BAG, I_COG, I_USER = U.I_BAG, U.I_COG, U.I_USER
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'
CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'

TXT_LEAD = 'Überzeugt dich der Service in den ersten 30 Tagen nicht, kannst du eine volle Erstattung anfragen (siehe AGB).'
TXT_FINE = 'Followerzahlen und Interaktionen lassen sich nicht zusagen. Ergebnisse hängen von Inhalt, Nische und weiteren Faktoren ab. Pläne ab 1,60 € pro Tag. Jederzeit kündbar.'
SW = '<div class="bill-sw"><button type="button" class="on" data-k="m">Monatlich</button><button type="button" data-k="y">Jährlich<em>41 % sparen</em></button></div>'
PILL = lambda t: f'<span class="pill">{SP}{t}</span>'

# ---------------- Preise · Kopf ----------------
PH1 = f'''<div class="sub-hero vbox">{PILL('Preise')}<h1>In 30 Tagen zufrieden – <span class="hl">oder Geld zurück.</span></h1><p class="lead">{TXT_LEAD}</p><p class="fine">{TXT_FINE}</p>{SW}</div>'''
PH2 = f'''<div class="v-ph2 vbox"><div class="l">{PILL('Preise')}<h1>In 30 Tagen zufrieden – <span class="hl">oder Geld zurück.</span></h1><p class="lead">{TXT_LEAD}</p><p class="fine">{TXT_FINE}</p></div>
<div class="r"><div class="seal"><b>30</b><span>Tage<br>Geld zurück</span></div><div class="from"><small>Pläne ab</small><b>1,60 €</b><span>pro Tag · jederzeit kündbar</span></div>{SW}</div></div>'''
PH3 = f'''<div class="sub-hero vbox v-ph3"><span class="badge30">{SHIELD}30 Tage Geld-zurück-Garantie</span><h1>Ein Plan für jede <span class="hl">Phase deines Kanals</span></h1><p class="lead">{TXT_LEAD}</p>
<div class="swrow">{SW}<span class="note">Pläne ab 1,60 € pro Tag · Jederzeit kündbar</span></div><p class="fine">Followerzahlen und Interaktionen lassen sich nicht zusagen. Ergebnisse hängen von Inhalt, Nische und weiteren Faktoren ab.</p></div>'''

# ---------------- Preise · Pläne ----------------
PC1 = f'<div class="plans vbox">{"".join(U.plan(p) for p in PL)}</div>'
def plan_dark(p):
    h = U.plan(p)
    return h.replace('<article class="plan top">', '<article class="plan top dark">', 1)
PC2 = f'<div class="plans vbox v-pc2">{U.plan(PL[0])}{plan_dark(PL[1])}{U.plan(PL[2])}</div>'
def plan_short(p):
    feats = ''.join(f'<li><i>{CK}</i>{x}</li>' for x in p['f'][:3])
    return f'''<article class="plan sh{' top' if p.get('top') else ''}">{'<span class="ribbon">'+SP+'Am beliebtesten</span>' if p.get('top') else ''}
<div class="ph"><span class="pic">{p['ic']}</span><b>{p['n']}</b></div>
<div class="pr2"><b>{p['m'][0]} €</b><span>/Monat</span><s>{p['old']} €</s></div><div class="perday">nur {p['m'][1]} € pro Tag</div>
<p class="pd">{p['d']}</p><a class="pbtn" href="{LP}">Jetzt starten {ARR}</a>
<p class="inc">{p['inc']}</p><ul>{feats}</ul><a class="more" href="#vergleich">Alle Funktionen ansehen {CHEV}</a></article>'''
PC3 = f'<div class="plans vbox">{"".join(plan_short(p) for p in PL)}</div>'
def pc4():
    tabs = ''.join(f'<button type="button" class="{"on" if p.get("top") else ""}"><b>{p["n"]}</b><span>{p["m"][0]} €/Monat</span></button>' for p in PL)
    p = PL[1]
    feats = ''.join(f'<li><i>{CK}</i>{x}</li>' for x in p['f'])
    return f'''<div class="v-pc4 vbox"><div class="tabs">{tabs}</div><div class="det"><div class="l"><span class="ribbon2">{SP}Am beliebtesten</span><h3>{p['n']}</h3><p>{p['d']}</p>
<div class="pr"><s>{p['old']} €</s><b>{p['m'][0]} €</b><span>/Monat</span></div><p class="bill">monatliche Abrechnung · {p['m'][1]} € pro Tag</p><a class="pbtn" href="{LP}">Jetzt starten {ARR}</a></div>
<div class="r"><p class="inc">{p['inc']}</p><ul class="two">{feats}</ul></div></div></div>'''
PC4 = pc4()

# ---------------- Preise · Vergleich ----------------
CT1 = f'<div class="vbox">{U.cmp_table()}</div>'
def ct2():
    out = ''
    for k, (g, rs) in enumerate(U.CMP):
        rows = ''.join('<div class="cr"><span>' + r[0] + '</span>' + ''.join(f'<span class="{"top" if i == 1 else ""}">{x}</span>' for i, x in enumerate(r[1:])) + '</div>' for r in rs)
        out += f'<details class="acc"{" open" if k == 0 else ""}><summary>{g}<i>{CHEV}</i></summary><div class="cmp in">{rows}</div></details>'
    head = '<div class="cmp hd"><div class="cr ch"><span></span>' + ''.join(f'<span class="{"top" if p.get("top") else ""}"><b>{p["n"]}</b><em>{p["m"][0]} €</em><small>/Monat</small></span>' for p in PL) + '</div></div>'
    return f'<div class="vbox v-ct2">{head}{out}</div>'
CT2 = ct2()
def ct3():
    cols = ''
    for p in PL:
        incl = []
        for g, rs in U.CMP:
            for r in rs:
                v = r[1 + PL.index(p)]
                if v == U.DASH: continue
                lab = r[0] if v == U.YES else f'{r[0]}: {re.sub("<[^>]+>", "", v)}'
                incl.append(lab)
        lis = ''.join(f'<li><i>{CK}</i>{x}</li>' for x in incl)
        cols += f'<div class="col{" top" if p.get("top") else ""}"><div class="h"><b>{p["n"]}</b><span>{len(incl)} Funktionen</span></div><ul>{lis}</ul><a class="pbtn" href="{LP}">{p["n"]} wählen</a></div>'
    return f'<div class="vbox v-ct3">{cols}</div>'
CT3 = ct3()

# ---------------- Kontakt ----------------
KT_LEAD = 'Fragen zu DeinPush, zu deiner Bestellung oder zur Einrichtung deines Kontos? Schreib unserem Team direkt – wir lesen jede Nachricht und antworten so schnell wie möglich.'
CARD = f'''<div class="kt-card"><span class="ki">{MAIL}</span><small>Support-E-Mail</small><a class="mail" href="mailto:{MAILADR}">{MAILADR}</a>
<div class="kt-btns"><button type="button" class="pri">{COPY}<span>Adresse kopieren</span></button><a class="sec" href="mailto:{MAILADR}">{EXT}Im Mail-Programm öffnen</a></div></div>'''
TOPICS = f'''<div class="kt-topics"><div><i>{I_BAG}</i><b>Deine Bestellung</b><p>Fragen zu Plan, Zahlung oder Rechnung.</p></div><div><i>{I_COG}</i><b>Einrichtung</b><p>Hilfe beim Verbinden deines Kontos.</p></div><div><i>{I_USER}</i><b>Dein Konto</b><p>Einstellungen, Kündigung und Daten.</p></div></div>'''
K1 = f'''<div class="sub-hero vbox">{PILL('Kontakt')}<h1>Wir sind <span class="hl">für dich da</span></h1><p class="lead">{KT_LEAD}</p>{CARD}{TOPICS}<p class="kt-self">Lieber selbst nachlesen? <a href="index.html#fl-fragen">Zu den häufigen Fragen</a></p></div>'''
K2 = f'''<div class="v-k2 vbox"><div class="l">{PILL('Kontakt')}<h1>Wir sind <span class="hl">für dich da</span></h1><p class="lead">{KT_LEAD}</p>
<ul class="ls"><li><i>{I_BAG}</i><span><b>Deine Bestellung</b>Plan, Zahlung oder Rechnung</span></li><li><i>{I_COG}</i><span><b>Einrichtung</b>Konto verbinden</span></li><li><i>{I_USER}</i><span><b>Dein Konto</b>Einstellungen, Kündigung, Daten</span></li></ul>
<p class="kt-self">Lieber selbst nachlesen? <a href="index.html#fl-fragen">Zu den häufigen Fragen</a></p></div><div class="r">{CARD}</div></div>'''
K3 = f'''<div class="sub-hero vbox v-k3">{PILL('Kontakt')}<h1>Schreib uns an <span class="hl">{MAILADR}</span></h1><p class="lead">{KT_LEAD}</p>
<div class="inl"><button type="button" class="pri">{COPY}<span>Adresse kopieren</span></button><a class="sec" href="mailto:{MAILADR}">{EXT}Im Mail-Programm öffnen</a></div>
<div class="qf"><p class="t">Häufige Fragen vorab</p>
<details open><summary>Wie verbinde ich mein Konto?<i>{CHEV}</i></summary><p>Über die offiziellen Anmeldungen der Plattformen. Du behältst jederzeit die volle Kontrolle über dein Konto.</p></details>
<details><summary>Wie lauten eure Rückerstattungsbedingungen?<i>{CHEV}</i></summary><p>Du kannst innerhalb von 30 Tagen nach dem Kauf eine Rückerstattung beantragen. Unser Support-Team prüft den Antrag und entscheidet darüber.</p></details>
<details><summary>Kann ich jederzeit kündigen?<i>{CHEV}</i></summary><p>Ja, alle Pläne sind jederzeit kündbar.</p></details>
<a class="all" href="index.html#fl-fragen">Alle Fragen ansehen {ARR}</a></div></div>'''
K4 = f'''<div class="v-k4 vbox"><div class="card2"><div class="top"><span class="ki">{MAIL}</span><div><b>Wir sind für dich da</b><span>{KT_LEAD}</span></div></div>
<div class="mrow"><span class="m">{MAILADR}</span><button type="button" class="pri">{COPY}<span>Kopieren</span></button><a class="sec" href="mailto:{MAILADR}">{EXT}Öffnen</a></div>
<div class="tp">{"".join(f'<span><i>{ic}</i>{t}</span>' for ic, t in ((I_BAG, "Bestellung"), (I_COG, "Einrichtung"), (I_USER, "Konto")))}</div></div></div>'''

CSS = '''
body{background:#F6F7FB}
.vsec{max-width:1320px;margin:0 auto;padding:44px 30px 0}
.vsec>h2{margin:0 0 6px;font:900 26px/1.2 var(--font);color:var(--brand-navy);text-align:left}
.vsec>p.d{margin:0 0 18px;font:500 15px/1.4 var(--font);color:var(--muted);text-align:left}
.vitem{margin-bottom:26px}
.vcap{display:flex;gap:8px;align-items:baseline;margin:0 0 10px;font:600 14px/1.4 var(--font);color:var(--muted)}
.vcap b{padding:4px 9px;border-radius:7px;background:var(--brand-blue);color:#fff;font:900 12.5px/1 var(--font)}.vcap.now b{background:#9AA2B6}
.vframe{border-radius:20px;background:#fff;box-shadow:0 0 0 1px #E6E9F1;padding:40px 30px;overflow:hidden}
.vframe.g{background:var(--sec-grad),#fff}
.vbox{margin:0 auto}
.vframe .sub-hero{padding:0;background:none}
/* PH2 */
.v-ph2{display:grid;grid-template-columns:1.3fr 1fr;gap:40px;align-items:center;max-width:1120px;text-align:left}
.v-ph2 h1{margin:16px 0 0;font:900 clamp(32px,4vw,50px)/1.08 var(--font);color:var(--brand-navy)}.v-ph2 .hl{color:var(--brand-blue)}
.v-ph2 .lead{margin:16px 0 0;font:500 16.5px/1.6 var(--font);color:#3D4566}.v-ph2 .fine{margin:10px 0 0;font:500 13px/1.55 var(--font);color:var(--muted)}
.v-ph2 .r{display:flex;flex-direction:column;align-items:center;gap:18px;padding:30px;border-radius:20px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 24px 48px -32px rgba(0,16,75,.35)}
.v-ph2 .seal{display:flex;align-items:center;gap:12px}.v-ph2 .seal b{display:grid;place-items:center;width:64px;height:64px;border-radius:50%;background:var(--brand-blue);color:#fff;font:900 26px/1 var(--font);box-shadow:0 0 0 6px var(--brand-sky)}
.v-ph2 .seal span{font:800 15px/1.2 var(--font);color:var(--brand-navy)}
.v-ph2 .from{text-align:center}.v-ph2 .from small{display:block;font:700 12px/1 var(--font);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}.v-ph2 .from b{display:block;margin-top:6px;font:900 40px/1 var(--font);color:var(--brand-navy)}.v-ph2 .from span{display:block;margin-top:6px;font:500 13.5px/1 var(--font);color:var(--muted)}
.v-ph2 .bill-sw{margin-top:0}
/* PH3 */
.v-ph3 .badge30{display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:99px;background:#E6F6EC;color:#127A3D;font:800 14px/1 var(--font)}.v-ph3 .badge30 svg{width:18px;height:18px}
.v-ph3 .swrow{display:flex;justify-content:center;align-items:center;flex-wrap:wrap;gap:16px;margin-top:26px}.v-ph3 .swrow .bill-sw{margin:0}.v-ph3 .note{font:600 14px/1 var(--font);color:var(--brand-navy)}
.v-ph3 .fine{margin-top:16px}
/* PC2 */
.plan.dark{background:var(--brand-navy);box-shadow:0 30px 60px -30px rgba(0,5,61,.6)}
.plan.dark .ph b,.plan.dark .pr b{color:#fff}.plan.dark .pd,.plan.dark .bill,.plan.dark .pr span{color:#AEB7CF}.plan.dark .pr s{color:#6E7AA0}
.plan.dark .ph .day{background:rgba(255,255,255,.1);color:#C9D2EA}.plan.dark .ph .pic{background:rgba(255,255,255,.1);color:#7DB4FF}
.plan.dark .feat{background:rgba(255,255,255,.08);color:#CFE0FF}.plan.dark .feat i{background:rgba(255,255,255,.12);color:#7DB4FF}
.plan.dark .inc{color:#fff}.plan.dark li{color:#DCE3F5}.plan.dark li i{background:rgba(22,163,74,.25);color:#6EE7A0}
.v-pc2 .plan{align-self:stretch}
/* PC3 */
.plan.sh .pr2{display:flex;align-items:baseline;gap:8px;margin-top:18px}.plan.sh .pr2 b{font:900 46px/1 var(--font);color:var(--brand-navy)}.plan.sh .pr2 span{font:600 15px/1 var(--font);color:var(--muted)}.plan.sh .pr2 s{margin-left:auto;font:600 15px/1 var(--font);color:#A3ABBC}
.plan.sh .perday{display:inline-block;margin-top:10px;padding:6px 10px;border-radius:8px;background:#E6F6EC;color:#127A3D;font:800 12.5px/1 var(--font)}
.plan.sh .pd{min-height:0;margin-top:14px}
.plan.sh .more{display:inline-flex;align-items:center;gap:6px;margin-top:10px;font:700 14px/1 var(--font);color:var(--brand-blue)}.plan.sh .more svg{width:15px;height:15px}
/* PC4 */
.v-pc4{max-width:980px}
.v-pc4 .tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.v-pc4 .tabs button{padding:16px;border:0;border-radius:14px;background:#fff;box-shadow:inset 0 0 0 1px #E3E8F1;text-align:left;cursor:pointer}
.v-pc4 .tabs b{display:block;font:800 17px/1 var(--font);color:var(--brand-navy)}.v-pc4 .tabs span{display:block;margin-top:6px;font:600 13.5px/1 var(--font);color:var(--muted)}
.v-pc4 .tabs .on{box-shadow:inset 0 0 0 2px var(--brand-blue);background:#F3F8FF}
.v-pc4 .det{display:grid;grid-template-columns:1fr 1.2fr;gap:28px;margin-top:14px;padding:30px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 24px 48px -32px rgba(0,16,75,.35);text-align:left}
.v-pc4 .ribbon2{display:inline-flex;align-items:center;gap:6px;padding:6px 11px;border-radius:99px;background:var(--brand-blue);color:#fff;font:800 11.5px/1 var(--font);text-transform:uppercase}.v-pc4 .ribbon2 svg{width:12px;height:13px}
.v-pc4 h3{margin:14px 0 0;font:900 30px/1 var(--font);color:var(--brand-navy)}.v-pc4 .l>p{margin:10px 0 0;font:500 15px/1.5 var(--font);color:var(--muted)}
.v-pc4 .pbtn{background:var(--brand-blue)}
.v-pc4 ul.two{display:grid;grid-template-columns:1fr 1fr;gap:0 18px;margin:0;padding:0;list-style:none}
.v-pc4 ul.two li{display:flex;align-items:center;gap:10px;padding:8px 0;font:500 14.5px/1.35 var(--font);color:#3D4566}.v-pc4 ul.two li i{display:grid;place-items:center;flex:none;width:20px;height:20px;border-radius:50%;background:#E6F6EC;color:#16A34A}.v-pc4 ul.two li i svg{width:11px;height:11px}
.v-pc4 .r .inc{margin-top:0}
/* CT2 */
.v-ct2{max-width:1120px}
.v-ct2 .cmp.hd{margin:0;border-radius:16px 16px 0 0}
.v-ct2 .acc{margin-top:10px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px #E6E9F1;overflow:hidden}
.v-ct2 summary{display:flex;align-items:center;justify-content:space-between;padding:16px 18px;cursor:pointer;list-style:none;font:800 15px/1 var(--font);color:var(--brand-navy)}
.v-ct2 summary::-webkit-details-marker{display:none}.v-ct2 summary i svg{width:18px;height:18px;transition:transform .2s}.v-ct2 details[open] summary i svg{transform:rotate(180deg)}
.v-ct2 .cmp.in{margin:0;border-radius:0;box-shadow:none}
/* CT3 */
.v-ct3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;max-width:1120px;text-align:left}
.v-ct3 .col{padding:22px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px #E6E9F1}
.v-ct3 .col.top{box-shadow:0 0 0 2px var(--brand-blue)}
.v-ct3 .h{display:flex;align-items:baseline;justify-content:space-between;padding-bottom:14px;border-bottom:1px solid #EEF1F6}.v-ct3 .h b{font:900 20px/1 var(--font);color:var(--brand-navy)}.v-ct3 .h span{font:700 13px/1 var(--font);color:var(--muted)}
.v-ct3 ul{margin:12px 0 0;padding:0;list-style:none}.v-ct3 li{display:flex;align-items:center;gap:10px;padding:6px 0;font:500 14px/1.35 var(--font);color:#3D4566}.v-ct3 li i{display:grid;place-items:center;flex:none;width:20px;height:20px;border-radius:50%;background:#E6F6EC;color:#16A34A}.v-ct3 li i svg{width:11px;height:11px}
.v-ct3 .col.top .pbtn{background:var(--brand-blue)}
/* K2 */
.v-k2{display:grid;grid-template-columns:1.1fr 1fr;gap:44px;align-items:center;max-width:1120px;text-align:left}
.v-k2 h1{margin:16px 0 0;font:900 clamp(32px,4vw,52px)/1.08 var(--font);color:var(--brand-navy)}.v-k2 .hl{color:var(--brand-blue)}
.v-k2 .lead{margin:16px 0 0;font:500 16.5px/1.6 var(--font);color:#3D4566}
.v-k2 .ls{margin:22px 0 0;padding:0;list-style:none}.v-k2 .ls li{display:flex;align-items:center;gap:14px;padding:12px 0;border-top:1px solid #EEF1F6}
.v-k2 .ls i{display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:var(--brand-sky);color:var(--brand-blue)}.v-k2 .ls i svg{width:20px;height:20px}
.v-k2 .ls span{font:500 14px/1.4 var(--font);color:var(--muted)}.v-k2 .ls b{display:block;font:800 15.5px/1.2 var(--font);color:var(--brand-navy)}
.v-k2 .kt-card{margin:0}.v-k2 .kt-self{text-align:left}
/* K3 */
.v-k3 h1{font-size:clamp(26px,3.6vw,46px)!important}.v-k3 h1 .hl{white-space:nowrap}
.v-k3 .inl{display:flex;justify-content:center;flex-wrap:wrap;gap:10px;margin-top:24px}
.v-k3 .inl button,.v-k3 .inl a{display:inline-flex;align-items:center;gap:8px;height:50px;padding:0 22px;border-radius:12px;border:0;font:800 15px/1 var(--font);text-decoration:none;cursor:pointer}.v-k3 .inl svg{width:18px;height:18px}
.v-k3 .inl .pri{background:var(--brand-blue);color:#fff}.v-k3 .inl .sec{background:#fff;color:var(--brand-navy);box-shadow:inset 0 0 0 1.5px #D9E0EC}
.v-k3 .qf{max-width:720px;margin:36px auto 0;text-align:left}.v-k3 .qf .t{margin:0 0 10px;font:800 13px/1 var(--font);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.v-k3 details{margin-top:8px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px #E6E9F1}
.v-k3 summary{display:flex;justify-content:space-between;align-items:center;padding:16px 18px;cursor:pointer;list-style:none;font:700 16px/1.3 var(--font);color:var(--brand-navy)}.v-k3 summary::-webkit-details-marker{display:none}.v-k3 summary i svg{width:18px;height:18px}
.v-k3 details p{margin:0;padding:0 18px 16px;font:500 15px/1.55 var(--font);color:var(--muted)}
.v-k3 .all{display:inline-flex;align-items:center;gap:6px;margin-top:14px;font:800 14.5px/1 var(--font);color:var(--brand-blue)}.v-k3 .all svg{width:14px;height:14px}
/* K4 */
.v-k4 .card2{max-width:760px;margin:0 auto;padding:30px;border-radius:20px;background:#fff;box-shadow:0 0 0 1px #E6E9F1,0 30px 60px -36px rgba(0,16,75,.4);text-align:left}
.v-k4 .top{display:flex;gap:18px}.v-k4 .ki{display:grid;place-items:center;flex:none;width:56px;height:56px;border-radius:16px;background:var(--brand-sky);color:var(--brand-blue)}.v-k4 .ki svg{width:28px;height:28px}
.v-k4 .top>div b{display:block;font:900 26px/1.15 var(--font);color:var(--brand-navy)}.v-k4 .top>div span{display:block;margin-top:8px;font:500 15px/1.55 var(--font);color:var(--muted)}
.v-k4 .mrow{display:flex;align-items:center;gap:10px;margin-top:22px;padding:10px 10px 10px 18px;border-radius:14px;background:#F5F7FB;box-shadow:inset 0 0 0 1px #E6EAF2}
.v-k4 .m{flex:1;font:800 19px/1.2 var(--font);color:var(--brand-navy);word-break:break-all}
.v-k4 .mrow button,.v-k4 .mrow a{display:inline-flex;align-items:center;gap:7px;height:42px;padding:0 15px;border-radius:10px;border:0;font:800 14px/1 var(--font);text-decoration:none;cursor:pointer}.v-k4 .mrow svg{width:16px;height:16px}
.v-k4 .pri{background:var(--brand-blue);color:#fff}.v-k4 .sec{background:#fff;color:var(--brand-navy);box-shadow:inset 0 0 0 1.5px #D9E0EC}
.v-k4 .tp{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}.v-k4 .tp span{display:inline-flex;align-items:center;gap:7px;padding:8px 12px;border-radius:10px;background:#F3F8FF;font:700 13.5px/1 var(--font);color:#0B4FB8}.v-k4 .tp i{display:grid;color:var(--brand-blue)}.v-k4 .tp svg{width:16px;height:16px}
@media(max-width:900px){.v-ph2,.v-k2,.v-pc4 .det{grid-template-columns:1fr}.v-ct3{grid-template-columns:1fr}.v-pc4 ul.two{grid-template-columns:1fr}.vframe{padding:24px 14px}}
'''

def item(k, t, h, now=False, g=True):
    return f'<div class="vitem"><p class="vcap{" now" if now else ""}"><b>{k}</b>{t}</p><div class="vframe{" g" if g else ""}">{h}</div></div>'
SECTIONS = [
    ('Preise · Kopf', 'Überschrift, Garantie, Umschalter Monatlich/Jährlich', [('PH1', 'aktuell auf der Seite', PH1, True), ('PH2', 'Zweispaltig: Text links, rechts Karte mit 30-Tage-Siegel, „ab 1,60 €“ und Umschalter', PH2), ('PH3', 'Grünes Garantie-Abzeichen oben, Umschalter und Hinweis in einer Zeile', PH3)]),
    ('Preise · Pläne', 'Die drei Tarif-Karten', [('PC1', 'aktuell auf der Seite', PC1, True), ('PC2', 'Plus als dunkle Karte, hebt sich stärker ab', PC2), ('PC3', 'Kürzer: Preis groß oben, „nur … € pro Tag“, drei Punkte, Link „Alle Funktionen“', PC3), ('PC4', 'Tarif oben wählen, darunter eine große Karte mit allen Details', PC4)]),
    ('Preise · Pläne vergleichen', 'Tabelle mit allen Funktionen', [('CT1', 'aktuell auf der Seite', CT1, True), ('CT2', 'Gruppen zum Aufklappen, Kopf mit Preisen', CT2), ('CT3', 'Drei Spalten: pro Tarif die Liste aller enthaltenen Funktionen', CT3)]),
    ('Kontakt', 'Kopf, E-Mail und Themen', [('K1', 'aktuell auf der Seite', K1, True), ('K2', 'Zweispaltig: links Text und Themen als Liste, rechts die E-Mail-Karte', K2), ('K3', 'E-Mail direkt in der Überschrift, darunter drei häufige Fragen', K3), ('K4', 'Eine kompakte Karte: E-Mail-Zeile mit Kopieren und Öffnen, Themen als Chips', K4)]),
]
body = ''.join(f'<section class="vsec"><h2>{t}</h2><p class="d">{d}</p>' + ''.join(item(*x) for x in its) + '</section>' for t, d, its in SECTIONS)
head = U.head.replace('</head>', f'<link rel="stylesheet" href="themes/dp-sub.css"><link rel="stylesheet" href="shared/variants.css"><style>.pill svg{{width:15px;height:16px}}{CSS}</style></head>')
head = re.sub(r'<title>[^<]*</title>', '<title>DeinPush – Preise und Kontakt, Varianten</title>', head)
html = head + U.body_tag + f'''<div class="vhead"><h1>Preise und Kontakt · Varianten</h1><p>Je Abschnitt: grau die aktuelle Fassung, daneben Alternativen. Die FAQ, der Abschluss-Banner und der Footer sind dieselben wie auf der Startseite.</p>
<nav><a href="preise.html">Preise</a><a href="kontakt.html">Kontakt</a><a href="index.html">Startseite</a></nav></div>{body}<div style="height:80px"></div>{U.TOGGLE_JS}</body></html>'''
open(R + 'unterseiten-varianten.html', 'w').write(html)
print('ok varianten')
