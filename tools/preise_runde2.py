# Runde 2: viele neue Varianten für Preise (P1–P10) und Kontakt (K5–K14) -> preise-kontakt-runde-2.html
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
import unterseiten as U
import runde3_extra as X
import kontakt_var as KV
import vergleich_var as VV

R = U.R
SP, CK, ARR, MAIL, COPY, EXT, SHIELD = U.SP, U.CK, U.ARR, U.MAIL, U.COPY, U.EXT, U.SHIELD
PL, LP, MA = U.PLANS, U.LIVE_PRICING, U.MAILADR
I_BAG, I_COG, I_USER = U.I_BAG, U.I_COG, U.I_USER

def ic(d, w=2.2):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
I = dict(
    clock=ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'),
    chart=ic('<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'),
    x=ic('<circle cx="12" cy="12" r="8.5"/><path d="m9 9 6 6M15 9l-6 6"/>'),
    target=ic('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1" fill="currentColor"/>'),
    compass=ic('<circle cx="12" cy="12" r="8.5"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>'),
    user=ic('<circle cx="12" cy="8" r="3.8"/><path d="M4.5 20c1.3-3.6 4.1-5.5 7.5-5.5s6.2 1.9 7.5 5.5"/>'),
    post=ic('<rect x="4" y="4" width="16" height="16" rx="3"/><path d="m4 15 4.5-4 4 3.5 3-2.5L20 15"/><circle cx="15" cy="8.5" r="1.4"/>'),
    boost=ic('<path d="M13 3 5 13.5h6L10 21l8-10.5h-6z"/>'),
    chat=ic('<path d="M20 12a8 8 0 0 1-11.6 7.1L4 20l1-4.2A8 8 0 1 1 20 12z"/>'),
    tpl=ic('<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M4 10h16M10 10v10"/>'),
    pdf=ic('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 14h6M9 17.5h4"/>'),
    star=ic('<path d="m12 3.5 2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/>'),
    send=ic('<path d="M21 3 10.5 13.5M21 3l-6.5 18-4-7.5-7.5-4z"/>'),
    inbox=ic('<path d="M3 13h5l1.5 3h5L16 13h5"/><path d="M5.5 5h13L21 13v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-5z"/>'),
    reply=ic('<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 6 6v4"/>'),
    book=ic('<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>'),
    cal=ic('<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>'),
    shield=SHIELD, spark=SP, mail=MAIL, bag=I_BAG, cog=I_COG,
)
FI = {'Aktivierung': 'clock', 'Auswertung': 'chart', 'kündbar': 'x', 'DeinPush AI': 'spark', 'Mitbewerber': 'target', 'Nische': 'compass',
      'Profil': 'user', 'KI-Beiträge': 'post', 'Boost': 'boost', 'Ansprechpartner': 'chat', 'Vorlagen': 'tpl', 'PDF': 'pdf', 'Support': 'star'}
def ficon(t):
    for k, v in FI.items():
        if k in t: return I[v]
    return CK
def fnum(t):  # Zahlen fett, wie im Vorbild
    return re.sub(r'(\d+)', r'<b>\1</b>', t, count=1)

STAR = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.8l2.8 5.7 6.3.9-4.6 4.4 1.1 6.2L12 17.1 6.4 20l1.1-6.2L2.9 9.4l6.3-.9z"/></svg>'
FIRE = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12.0625 2.06484C11.7729 1.93785 11.4876 2.02669 11.3041 2.21358C11.1259 2.39512 11.0367 2.67219 11.0992 2.95154C11.1979 3.39249 11.25 3.85124 11.25 4.32246C11.25 5.3983 10.9789 6.15181 10.5123 6.77645C10.038 7.41143 9.35149 7.92839 8.48466 8.51168C8.47103 8.52084 8.45834 8.53133 8.44678 8.54299L8.34179 8.64879C6.48195 9.85034 5.25 11.9424 5.25 14.3225C5.25 18.0504 8.27208 21.0725 12 21.0725C15.7279 21.0725 18.75 18.0504 18.75 14.3225C18.75 13.2279 18.4893 12.1935 18.0264 11.2787C17.9887 11.2043 17.9164 11.1535 17.8336 11.1434C17.7508 11.1333 17.6684 11.1651 17.614 11.2283C17.5435 11.3101 17.4744 11.3907 17.4064 11.4702C16.5281 12.4964 15.8193 13.3246 14.3662 13.6945C14.3044 13.7102 14.266 13.6985 14.2387 13.6815C14.2067 13.6615 14.1716 13.6215 14.1476 13.5576C14.0975 13.4245 14.119 13.2547 14.2216 13.1434C14.9988 12.3008 15.5509 11.157 15.7482 9.52993C16.1177 6.48203 14.7325 3.23543 12.0625 2.06484Z"/></svg>'
YP = {'starter': '−41 %', 'plus': '−34 %', 'pro': '−37 %'}
def price(p, cls='amt'):
    return f'<b class="{cls}" data-m="{p["m"][0]} €" data-y="{p["y"][0]} €">{p["m"][0]} €</b>'
def day(p, pre=''):
    return f'<span data-m="{pre}{p["m"][1]} € pro Tag" data-y="{pre}{p["y"][1]} € pro Tag">{pre}{p["m"][1]} € pro Tag</span>'
def bill(p):
    return f'<span data-m="monatliche Abrechnung" data-y="jährliche Abrechnung · {p["y"][2]} € gespart">monatliche Abrechnung</span>'
def seg(kind='a', pill='bis −41 %'):
    return f'<div class="sw2 {kind}" role="tablist"><button type="button" class="on" data-k="m">Monatlich</button><button type="button" data-k="y">Jährlich <em>{pill}</em></button></div>'
def btn(p, cls='b'):
    return f'<a class="{cls}" href="{LP}">Jetzt starten</a>'
SHORT = {'starter': ['Aktivierung innerhalb von 24 Stunden', 'Auswertung in Echtzeit', 'KI-gestützte Zielgruppensuche', 'Jederzeit kündbar'],
         'plus': PL[1]['f'][:6], 'pro': PL[2]['f'][1:7]}

# ---------- P1 · Stil wie Vorlage ----------
def p1(mod=''):
    cards = ''
    for p in PL:
        feats = ''.join(f'<li><i>{ficon(x)}</i><span>{fnum(x)}</span></li>' for x in p['f'])
        cards += f'''<article class="p1c{' dk' if p.get('top') else ''}"><div class="top"><div class="nm"><span class="pi">{p['ic']}</span><b>{p['n']}</b>{'<span class="tag">'+FIRE+'Am beliebtesten</span>' if p.get('top') else ''}</div><p>{p['d']}</p></div>
<div class="body"><div class="pr">{price(p)}<span class="per">/Monat</span><s>{p['old']} €</s></div><p class="sub">{day(p)} · {bill(p)}</p>
<a class="b" href="{LP}">Jetzt starten</a><p class="hil"><i>{SP}</i>{p['hi']}</p><hr><p class="mono">{p['inc'].rstrip(':').upper()}:</p><ul>{feats}</ul></div></article>'''
    return f'''<div class="p1 {mod}"><h2 class="vt">Wähle den Plan, <span>der zu dir passt</span></h2><p class="vl">30 Tage Geld-zurück-Garantie · jederzeit kündbar</p>{seg('p1s')}<div class="p1g">{cards}</div></div>'''

# ---------- P2 · Leuchtender Rahmen ----------
def p2():
    cards = ''
    for p in PL:
        feats = ''.join(f'<li><i>{CK}</i>{x}</li>' for x in SHORT[p['k']])
        cards += f'''<article class="p2c{' hot' if p.get('top') else ''}"><div class="in">{'<span class="glow">'+SP+' Am beliebtesten</span>' if p.get('top') else ''}
<span class="ico">{p['ic']}</span><b class="nm">{p['n']}</b><p class="d">{p['d']}</p>
<div class="pr"><s>{p['old']} €</s>{price(p)}<span>/Monat</span></div><p class="day">{day(p, 'nur ')}</p>
<a class="b" href="{LP}">Jetzt starten {ARR}</a><ul>{feats}</ul></div></article>'''
    return f'<div class="p2">{seg("p2s")}<div class="p2g">{cards}</div></div>'

# ---------- P3 · Zeilen ----------
def p3():
    rows = ''
    for p in PL:
        chips = ''.join(f'<span>{x}</span>' for x in SHORT[p['k']][:4])
        rows += f'''<div class="p3r{' top' if p.get('top') else ''}"><div class="a"><span class="ico">{p['ic']}</span><div><b>{p['n']}{'<em>Beliebt</em>' if p.get('top') else ''}</b><p>{p['d']}</p></div></div>
<div class="c">{chips}</div><div class="pr">{price(p)}<small>/Monat · {day(p)}</small></div><a class="b" href="{LP}">Starten {ARR}</a></div>'''
    return f'<div class="p3">{seg("p3s")}<div class="p3l">{rows}</div></div>'

# ---------- P4 · Bento ----------
def p4():
    p = PL[1]
    feats = ''.join(f'<li><i>{ficon(x)}</i><span>{fnum(x)}</span></li>' for x in p['f'][:6])
    small = ''
    for q in (PL[0], PL[2]):
        small += f'''<article class="sm"><div class="h"><span class="ico">{q['ic']}</span><b>{q['n']}</b><span class="d">{day(q)}</span></div><p>{q['d']}</p>
<div class="pr">{price(q)}<span>/Monat</span><s>{q['old']} €</s></div><a class="b" href="{LP}">{q['n']} wählen {ARR}</a></article>'''
    return f'''<div class="p4">{seg("p4s")}<div class="p4g"><article class="big"><span class="tag">{SP}Am beliebtesten</span><b class="nm">{p['n']}</b><p class="d">{p['d']}</p>
<div class="pr">{price(p)}<span>/Monat</span><s>{p['old']} €</s></div><p class="bl">{bill(p)} · {day(p)}</p><a class="b" href="{LP}">Plus starten {ARR}</a>
<ul>{feats}</ul></article><div class="st">{small}</div></div></div>'''

# ---------- P5 · Spalten ohne Karten ----------
def p5():
    cols = ''
    for p in PL:
        feats = ''.join(f'<li>{CK}{x}</li>' for x in p['f'][:6])
        cols += f'''<div class="col{' top' if p.get('top') else ''}">{'<span class="bar">Am beliebtesten</span>' if p.get('top') else '<span class="bar e"></span>'}
<b class="nm">{p['n']}</b><p class="d">{p['d']}</p><div class="pr">{price(p)}<span>/Monat</span></div><p class="day">{day(p)} · statt {p['old']} €</p>
<a class="b" href="{LP}">Jetzt starten</a><p class="inc">{p['inc']}</p><ul>{feats}</ul></div>'''
    return f'<div class="p5">{seg("p5s")}<div class="p5g">{cols}</div></div>'

# ---------- P6 · Preis pro Tag im Mittelpunkt ----------
def p6():
    cards = ''
    for p in PL:
        cards += f'''<article class="p6c{' top' if p.get('top') else ''}"><b class="nm">{p['n']}</b>{'<span class="tag">Beliebt</span>' if p.get('top') else ''}
<div class="dp"><b data-m="{p['m'][1]}" data-y="{p['y'][1]}">{p['m'][1]}</b><span>€<br>pro Tag</span></div>
<p class="mo"><span data-m="{p['m'][0]} € im Monat" data-y="{p['y'][0]} € im Monat, jährlich abgerechnet">{p['m'][0]} € im Monat</span></p>
<p class="d">{p['d']}</p><a class="b" href="{LP}">Jetzt starten</a><p class="hi"><i>{SP}</i>{p['hi']}</p></article>'''
    return f'<div class="p6">{seg("p6s")}<div class="p6g">{cards}</div></div>'

# ---------- P7 · Farbige Köpfe ----------
def p7():
    cards = ''
    for i, p in enumerate(PL):
        feats = ''.join(f'<li><i>{CK}</i>{x}</li>' for x in SHORT[p['k']])
        cards += f'''<article class="p7c c{i}"><div class="hd"><span class="ico">{p['ic']}</span><b>{p['n']}</b>{'<span class="tag">Am beliebtesten</span>' if p.get('top') else ''}<p>{p['d']}</p></div>
<div class="bd"><div class="pr">{price(p)}<span>/Monat</span><s>{p['old']} €</s></div><p class="bl">{bill(p)}</p><a class="b" href="{LP}">Jetzt starten {ARR}</a><ul>{feats}</ul></div></article>'''
    return f'<div class="p7">{seg("p7s")}<div class="p7g">{cards}</div></div>'

# ---------- P8 · Dunkle Fläche ----------
def p8():
    cards = ''
    for p in PL:
        feats = ''.join(f'<li><i>{CK}</i>{x}</li>' for x in SHORT[p['k']])
        cards += f'''<article class="p8c{' top' if p.get('top') else ''}">{'<span class="tag">'+SP+'Am beliebtesten</span>' if p.get('top') else ''}<b class="nm">{p['n']}</b><p class="d">{p['d']}</p>
<div class="pr">{price(p)}<span>/Monat</span></div><p class="day">{day(p)} · statt {p['old']} €</p><a class="b" href="{LP}">Jetzt starten {ARR}</a><ul>{feats}</ul></article>'''
    return f'''<div class="p8"><h2 class="vt">Ein Plan für <span>jede Phase</span></h2><p class="vl">30 Tage Geld-zurück-Garantie · jederzeit kündbar</p>{seg("p8s")}<div class="p8g">{cards}</div></div>'''

# ---------- P9 · Ticket ----------
def p9():
    cards = ''
    for p in PL:
        feats = ''.join(f'<li><i>{ficon(x)}</i><span>{fnum(x)}</span></li>' for x in SHORT[p['k']])
        cards += f'''<article class="p9c{' top' if p.get('top') else ''}"><div class="t"><div class="nm"><span class="ico">{p['ic']}</span><b>{p['n']}</b></div>{'<span class="tag">Beliebt</span>' if p.get('top') else ''}
<div class="pr">{price(p)}<span>/Monat</span></div><p class="day">{day(p)} · statt {p['old']} €</p></div><div class="cut"></div>
<div class="u"><ul>{feats}</ul><a class="b" href="{LP}">Jetzt starten</a></div></article>'''
    return f'<div class="p9">{seg("p9s")}<div class="p9g">{cards}</div></div>'

# ---------- P10 · Plus breit, Rest schmal ----------
def p10():
    p = PL[1]
    f1 = ''.join(f'<li><i>{ficon(x)}</i><span>{fnum(x)}</span></li>' for x in p['f'])
    side = ''
    for q in (PL[0], PL[2]):
        side += f'''<article class="s"><b class="nm">{q['n']}</b><div class="pr">{price(q)}<span>/Monat</span></div><p class="day">{day(q)}</p><p class="d">{q['d']}</p><a class="b" href="{LP}">{q['n']} wählen</a></article>'''
    return f'''<div class="p10">{seg("p10s")}<div class="p10g">{side.split('</article>')[0]}</article><article class="w"><div class="l"><span class="tag">{SP}Am beliebtesten</span><b class="nm">{p['n']}</b><p class="d">{p['d']}</p>
<div class="pr">{price(p)}<span>/Monat</span><s>{p['old']} €</s></div><p class="day">{day(p)} · {bill(p)}</p><a class="b" href="{LP}">Plus starten {ARR}</a></div>
<div class="r"><p class="mono">ALLES AUS STARTER, DAZU:</p><ul>{f1}</ul></div></article>{side.split('</article>')[1]}</article></div></div>'''

# ---------------- Kontakt ----------------
LEAD = 'Fragen zu DeinPush, zu deiner Bestellung oder zur Einrichtung deines Kontos? Schreib unserem Team direkt – wir lesen jede Nachricht und antworten so schnell wie möglich.'
def mt(subj): return f'mailto:{MA}?subject=' + subj.replace(' ', '%20')
TOP3 = [(I_BAG, 'Deine Bestellung', 'Plan, Zahlung oder Rechnung', 'Frage zu meiner Bestellung'),
        (I_COG, 'Einrichtung', 'Hilfe beim Verbinden deines Kontos', 'Hilfe bei der Einrichtung'),
        (I_USER, 'Dein Konto', 'Einstellungen, Kündigung und Daten', 'Frage zu meinem Konto')]
def cbtn(lbl='Adresse kopieren', cls='cp'):
    return f'<button type="button" class="{cls}" data-copy="{MA}">{COPY}<span data-l="{lbl}">{lbl}</span></button>'

def k5():
    lis = ''.join(f'<a href="{mt(s)}"><i>{a}</i><span><b>{b}</b>{c}</span>{ARR}</a>' for a, b, c, s in TOP3)
    return f'''<div class="k5"><div class="l"><span class="ki">{MAIL}</span><small>Support-E-Mail</small><b class="m">{MA}</b><p>Wir lesen jede Nachricht und antworten so schnell wie möglich.</p>
<div class="bt">{cbtn()}<a class="op" href="mailto:{MA}">{EXT}Öffnen</a></div></div><div class="r"><h3>Worum geht es?</h3><p class="s">Wähle ein Thema – der Betreff ist dann schon ausgefüllt.</p>{lis}</div></div>'''

def k6():
    tiles = ''.join(f'<a class="t" href="{mt(s)}"><i>{a}</i><b>{b}</b><p>{c}</p><span class="go">E-Mail schreiben {ARR}</span></a>' for a, b, c, s in TOP3)
    return f'''<div class="k6"><span class="pill">{SP}Kontakt</span><h2 class="vt">Wobei können wir <span>helfen?</span></h2><p class="vl">{LEAD}</p><div class="g">{tiles}</div>
<p class="alt">Anderes Anliegen? Schreib an <a href="mailto:{MA}">{MA}</a> {cbtn('Kopieren', 'mini')}</p></div>'''

def k7():
    return f'''<div class="k7"><div class="l"><span class="pill">{SP}Kontakt</span><h2 class="vt">Schreib uns – <span>wir antworten</span></h2><p class="vl">{LEAD}</p>
<div class="bt">{cbtn()}<a class="op" href="mailto:{MA}">{EXT}Im Mail-Programm öffnen</a></div></div>
<div class="r" aria-hidden="true"><div class="win"><div class="wh"><span></span><span></span><span></span><b>Neue Nachricht</b></div>
<div class="fl"><small>An</small><span class="to">{MA}</span></div><div class="fl"><small>Betreff</small><span>Frage zu meinem Plan</span></div>
<div class="mbody"><p>Hallo DeinPush-Team,</p><p>ich habe eine Frage zu …</p><i class="cur"></i></div><div class="sd"><span>{I['send']}Senden</span></div></div>
<div class="bub"><span class="av">{SP}</span><div><b>DeinPush Support</b><span>Wir lesen jede Nachricht.</span></div></div></div></div>'''

def k8():
    st = [(I['send'], 'Du schreibst uns', f'An {MA} – gern mit Bestellnummer, falls du eine hast.'),
          (I['inbox'], 'Wir lesen jede Nachricht', 'Dein Anliegen landet direkt bei unserem Team.'),
          (I['reply'], 'Du bekommst Antwort', 'So schnell wie möglich, per E-Mail an deine Adresse.')]
    s = ''.join(f'<div class="s"><span class="n">{i+1}</span><i>{a}</i><b>{b}</b><p>{c}</p></div>' for i, (a, b, c) in enumerate(st))
    return f'''<div class="k8"><span class="pill">{SP}Kontakt</span><h2 class="vt">So erreichst du <span>unser Team</span></h2><div class="g">{s}</div>
<div class="bar"><span class="ki">{MAIL}</span><b>{MA}</b>{cbtn('Kopieren')}<a class="op" href="mailto:{MA}">{EXT}Öffnen</a></div></div>'''

def k9():
    return f'''<div class="k9"><div class="glow"></div><span class="pill dk">{SP}Kontakt</span><h2>Wir sind <span>für dich da</span></h2><p>{LEAD}</p>
<div class="mb"><span class="ki">{MAIL}</span><b>{MA}</b></div><div class="bt">{cbtn()}<a class="op" href="mailto:{MA}">{EXT}Im Mail-Programm öffnen</a></div>
<div class="tp">{''.join(f'<span><i>{a}</i>{b}</span>' for a, b, c, s in TOP3)}</div></div>'''

def k10():
    return f'''<div class="k10"><div class="env" aria-hidden="true"><div class="flap"></div><div class="letter"><span class="sp">{SP}</span><b>Hallo!</b><span class="ln"></span><span class="ln s"></span><span class="ln"></span></div><div class="front"></div></div>
<div class="txt"><span class="pill">{SP}Kontakt</span><h2 class="vt">Eine Adresse für <span>alle Fragen</span></h2><p class="vl">{LEAD}</p><a class="m" href="mailto:{MA}">{MA}</a>
<div class="bt">{cbtn()}<a class="op" href="mailto:{MA}">{EXT}Öffnen</a></div></div></div>'''

def k11():
    qs = [('Wie verbinde ich mein Konto?', 'Über die offiziellen Anmeldungen der Plattformen. Du behältst jederzeit die volle Kontrolle über dein Konto.'),
          ('Wie lauten eure Rückerstattungsbedingungen?', 'Du kannst innerhalb von 30 Tagen nach dem Kauf eine Rückerstattung beantragen. Unser Support-Team prüft den Antrag und entscheidet darüber.'),
          ('Kann ich jederzeit kündigen?', 'Ja, alle Pläne sind jederzeit kündbar.'),
          ('Wie widerrufe ich einen Vertrag?', 'Über das Formular „Vertrag widerrufen“ – du bekommst sofort eine Eingangsbestätigung per E-Mail.')]
    d = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}<i>{U.ARR}</i></summary><p>{a}</p></details>' for i, (q, a) in enumerate(qs))
    return f'''<div class="k11"><div class="l"><span class="pill">{SP}Kontakt</span><h2 class="vt">Fragen? <span>Schreib uns.</span></h2><p class="vl">{LEAD}</p>
<div class="card"><small>Support-E-Mail</small><b>{MA}</b><div class="bt">{cbtn()}<a class="op" href="mailto:{MA}">{EXT}Öffnen</a></div></div></div>
<div class="r"><p class="mono">VIELLEICHT SCHON BEANTWORTET</p>{d}<a class="all" href="index.html#fl-fragen">Alle Fragen ansehen {ARR}</a></div></div>'''

def k12():
    return f'''<div class="k12"><small>Kontakt</small><h2>Schreib uns an</h2><a class="m" href="mailto:{MA}">{MA}</a><p>{LEAD}</p>
<div class="bt">{cbtn()}<a class="op" href="mailto:{MA}">{EXT}Im Mail-Programm öffnen</a></div></div>'''

def k13():
    tiles = ''.join(f'<a href="{mt(s)}"><i>{a}</i><b>{b}</b><span>{c}</span></a>' for a, b, c, s in TOP3)
    return f'''<div class="k13"><div class="main"><span class="pill">{SP}Kontakt</span><h2 class="vt">Wir sind <span>für dich da</span></h2><p class="vl">{LEAD}</p>
<div class="mrow"><span class="ki">{MAIL}</span><b>{MA}</b>{cbtn('Kopieren')}</div></div>{tiles}
<a class="faq" href="index.html#fl-fragen"><i>{I['book']}</i><b>Häufige Fragen</b><span>Antworten zum Selbst-Nachlesen</span></a>
<a class="legal" href="vertrag-widerrufen.html"><i>{I['reply']}</i><b>Vertrag widerrufen</b><span>Direkt online erklären</span></a></div>'''

def k14():
    return f'''<div class="k14"><div class="card"><div class="l"><span class="pill dk">{SP}Kontakt</span><h2>Eine Frage? <span>Wir helfen gern.</span></h2>
<p>{LEAD}</p></div><div class="r"><small>Support-E-Mail</small><b>{MA}</b>{cbtn()}<a class="op" href="mailto:{MA}">{EXT}Im Mail-Programm öffnen</a></div></div></div>'''

CSS = open(os.path.join(os.path.dirname(__file__), 'preise_runde2.css')).read() + X.CSS + KV.CSS + VV.CSS
JS = '''<script>(function(){
document.querySelectorAll('.sw2').forEach(sw=>sw.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k,f=sw.closest('.vframe');sw.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));sw.classList.toggle('y',k==='y');f.querySelectorAll('[data-m][data-y]').forEach(el=>{el.textContent=el.dataset[k]})}));
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{const v=b.dataset.copy,s=b.querySelector('span');try{await navigator.clipboard.writeText(v)}catch(e){const t=document.createElement('textarea');t.value=v;document.body.appendChild(t);t.select();try{document.execCommand('copy')}catch(_){}t.remove()}b.classList.add('done');s.textContent='Kopiert';setTimeout(()=>{b.classList.remove('done');s.textContent=s.dataset.l},1800)}));
})();</script>'''

def item(k, t, h, cls=''):
    return f'<div class="vitem"><p class="vcap"><b>{k}</b>{t}</p><div class="vframe {cls}">{h}</div></div>'
P1V = [
    ('P1·a', 'Weiß mit feiner Linie, die obere Karte hellblau (Markenfarbe)', 'c-a'),
    ('P1·b', 'Körper hellblau, obere Karte weiß', 'c-b'),
    ('P1·c', 'Ganz weiß, obere Karte grau abgesetzt (umgekehrt)', 'c-c'),
    ('P1·d', 'Milchglas: halbtransparentes Weiß, Verlauf scheint durch', 'c-d'),
    ('P1·e', 'Weiß, obere Karte mit zartem Blau-Verlauf', 'c-e'),
    ('P1·f', 'Weiß mit blauer Linie oben, obere Karte weiß mit Rahmen', 'c-f'),
    ('P1·g', 'Starter und Pro wie Umschalter T1: Dunkelblau 5 % mit feiner Linie, obere Karte weiß', 'c-g'),
]
TV = [
    ('T1', 'Dunkelblau 5 % Deckkraft, feine dunkelblaue Linie', 'tg1'),
    ('T2', 'Dunkelblau 8 %, ohne Linie', 'tg2'),
    ('T3', 'Dunkelblau 12 %, etwas kräftiger', 'tg3'),
    ('T4', 'Dunkelblau 6 %, aktiver Knopf dunkelblau mit weißer Schrift', 'tg4'),
    ('T5', 'Dunkelblau 90 %, aktiver Knopf weiß', 'tg5'),
    ('T6', 'Markenblau 8 % statt Dunkelblau, zum Vergleich', 'tg6'),
]
def tv(m):
    return f'<div class="tvx">{seg(m)}</div>'
_c = p1('c-c'); P1C = '<div class="p1 c-c">' + _c[_c.find('<div class="sw2'):_c.rfind('</div>')] + '</div>'
def badge_row():
    out=''
    for k,t,ic,cls in (('B1','Stern, gefüllt',STAR,''),('B2','Flamme, gefüllt (jetzt auf der Seite)',FIRE,''),('B3','Stern, weißes Abzeichen mit blauem Stern',STAR,'w'),('B4','Flamme, oranges Abzeichen',FIRE,'or')):
        out+=f'<div class="bd"><div class="p1c dk"><div class="top"><div class="nm"><span class="pi">{SP}</span><b>Plus</b><span class="tag {cls}">{ic}Am beliebtesten</span></div><p>Stärkeres Wachstum mit KI-gestützter Ausrichtung.</p></div></div><p><b>{k}</b>{t}</p></div>'
    return f'<div class="bd-g">{out}</div>'
CMPV = [('V1','Wie jetzt, aber auf voller Rasterbreite',''),('V2','Plus-Spalte blau umrandet und hinterlegt, Kopf von Plus dunkel','cv2'),('V3','Kopfzeile dunkel, Zeilen abwechselnd hell/weiß','cv3'),('V4','Ohne Kartenrahmen, Gruppen als blaue Etiketten, nur feine Linien','cv4'),('V5','Jede Gruppe als eigene Karte mit Abstand','cv5'),('V6','Häkchen als blaue Punkte, Striche als graue Kreise, etwas kompakter','cv6')]
def cmpv(cls):
    t = U.cmp_table().replace('<div class="cmp">', f'<div class="cmp {cls}">', 1)
    return f'<div class="cmpw">{t}</div>'
SECTIONS = [
    ('Preise · Vergleichstabelle verbessern', 'Varianten für den ganzen Tabellenkörper (Basis: V7 auf der Seite).', [(k, t, h, 'g wide') for k, t, h in VV.table_variants()]),
    ('Preise · Kopf der Vergleichstabelle', 'Varianten für die Kopfzeile von V7 (jetzt auf der Seite). Darunter zur Orientierung die erste Gruppe.', [(k, t, h, 'g wide') for k, t, h in VV.head_variants()]),
    ('Kontakt · Telefon- und E-Mail-Zeile', 'Andere Anordnungen der beiden Kontakt-Zeilen in der Karte „Direkt erreichen“. Ecken überall 8 px wie im CTA-Banner.', [(k, t, h, 'g') for k, t, h in KV.zvariants()]),
    ('Preise · Pläne vergleichen, Runde 2', 'Neue Ideen nach Linear, Notion & Co. Auf voller Rasterbreite. V7 und V12: beim Scrollen bleibt der Kopf oben.', [(k, t, h, 'g wide ' + c) for k, t, h, c in VV.variants()]),
    ('Preise · Karten wie Umschalter T1', 'Starter und Pro in Dunkelblau 5 % mit feiner Linie, die obere Karte weiß. Umschalter schon T1.', [('P1·g', 'neu', p1('c-g'), 'g')]),
    ('Kontakt · Karte und Formular', 'Andere Anordnungen für den Bereich unter „Kontaktiere uns!“. Hintergrund wie auf der Seite.', [(k, t, h, 'kvf') for k, t, h in KV.variants()]),
    ('Preise · Abzeichen „Am beliebtesten“', 'Mit gefülltem Icon, in unserer Schrift.', [('B', 'Vier Möglichkeiten', badge_row(), 'g')]),
    ('Preise · Pläne vergleichen', 'Alle auf voller Breite des Rasters (wie Kopfzeile und Footer).', [(k, t, cmpv(c), 'g wide') for k, t, c in CMPV]),
    ('Preise · Hinweis-Text', 'Wo und wie der Satz „Followerzahlen … nicht zusagen …“ steht. Überschrift jetzt mit „oder“ in neuer Zeile.', [(k, t, h, 'g') for k, t, h in X.build(P1C)]),
    ('Preise · Icon für Pro', 'Statt der jetzigen Rakete – je links auf heller, rechts auf dunkler Karte.', [('R', 'Zwanzig Möglichkeiten', X.rocket_row(), 'g')]),
    ('Preise · Umschalter Monatlich/Jährlich', 'Nur der Hintergrund des Umschalters ist anders. Die Umschalter funktionieren.', [(k, t, tv(m), 'g tvf') for k, t, m in TV]),
    ('Preise · P1 in anderen Farben', 'Nur die Farbe der Karten ist anders, alles andere wie P1. Plus bleibt dunkel.', [(k, t, p1(m), 'g') for k, t, m in P1V]),
    ('Preise · Tarif-Karten', 'Alle Umschalter funktionieren – Jährlich zeigt die Jahrespreise. Kopf und Vergleichstabelle bleiben wie gewählt.', [
        ('P1', 'Wie deine Vorlage: oben eine erhöhte Karte mit Name und Text, darunter Preis, runder Button, gepunktete Linie, Liste mit Icons, Plus dunkel', p1(), 'g'),
        ('P2', 'Plus mit leuchtendem Verlaufsrahmen, große Preise, „nur … € pro Tag“ in Grün', p2(), 'g'),
        ('P3', 'Pläne als breite Zeilen: Name, Funktionen als Chips, Preis, Button', p3(), 'g'),
        ('P4', 'Bento: Plus als große blaue Karte, Starter und Pro rechts gestapelt', p4(), 'g'),
        ('P5', 'Ruhig, ohne Karten: drei Spalten mit dünnen Linien, Plus mit blauem Balken oben', p5(), ''),
        ('P6', 'Preis pro Tag im Mittelpunkt, Monatspreis klein darunter', p6(), 'g'),
        ('P7', 'Farbige Köpfe je Tarif (hellblau, blau, navy), weißer Körper', p7(), ''),
        ('P8', 'Ganze Fläche dunkel, Karten aus Glas, Plus in Blau', p8(), 'dk'),
        ('P9', 'Ticket-Karten mit Lochkante zwischen Preis und Leistungen', p9(), 'g'),
        ('P10', 'Plus in der Mitte breit mit allen Leistungen in zwei Spalten, Starter und Pro schmal daneben', p10(), 'g'),
    ]),
    ('Kontakt', 'Kopieren und die Themen-Links funktionieren (Themen öffnen eine E-Mail mit ausgefülltem Betreff).', [
        ('K5', 'Geteilte Karte: links blaue Fläche mit der Adresse, rechts Themen mit fertigem Betreff', k5(), 'g'),
        ('K6', 'Drei große Themen-Kacheln, jede öffnet eine E-Mail mit Betreff', k6(), 'g'),
        ('K7', 'Text links, rechts ein gezeichnetes Mail-Fenster mit „Neue Nachricht“', k7(), 'g'),
        ('K8', 'Drei Schritte „Du schreibst – wir lesen – du bekommst Antwort“, darunter die E-Mail-Leiste', k8(), 'g'),
        ('K9', 'Dunkle Karte mit blauem Schein, E-Mail groß in der Mitte', k9(), ''),
        ('K10', 'Gezeichneter Umschlag mit Brief links, Text und E-Mail rechts', k10(), 'g'),
        ('K11', 'Links Text und E-Mail-Karte, rechts vier häufige Fragen zum Aufklappen', k11(), 'g'),
        ('K12', 'Ganz schlicht: die E-Mail-Adresse als große Überschrift', k12(), 'g'),
        ('K13', 'Bento-Raster: große Karte mit E-Mail, Themen, FAQ und Widerruf als Kacheln', k13(), 'g'),
        ('K14', 'Breites Banner wie der Abschluss-Banner der Startseite, E-Mail rechts', k14(), ''),
    ]),
]
body = ''.join(f'<section class="vsec"><h2>{t}</h2><p class="d">{d}</p>' + ''.join(item(*x) for x in its) + '</section>' for t, d, its in SECTIONS)
head = U.head.replace('</head>', f'<link rel="stylesheet" href="themes/dp-sub.css"><link rel="stylesheet" href="shared/variants.css"><style>.pill svg{{width:15px;height:16px}}{CSS}</style></head>')
head = re.sub(r'<title>[^<]*</title>', '<title>DeinPush – Preise und Kontakt, Runde 2</title>', head)
html = head + U.body_tag + f'''<div class="vhead"><h1>Preise und Kontakt · Runde 2</h1><p>10 neue Varianten für die Tarif-Karten und 10 für die Kontaktseite. Die erste Runde bleibt unter <a href="unterseiten-varianten.html">Runde 1</a>.</p>
<nav><a href="preise.html">Preise</a><a href="kontakt.html">Kontakt</a><a href="unterseiten-varianten.html">Runde 1</a><a href="index.html">Startseite</a></nav></div>{body}<div style="height:80px"></div>{JS}{VV.JS}</body></html>'''
open(R + 'preise-kontakt-runde-2.html', 'w').write(html)
print('ok runde 2')

# ---- Gewählt: P1·c mit Icon -> auf preise.html übernehmen ----
LIVE_JS = "<script>(function(){const sws=document.querySelectorAll('.pl-live .sw2,.cmp-live .sw2');sws.forEach(sw=>sw.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;sws.forEach(s=>s.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x.dataset.k===k)));document.querySelectorAll('.pl-live [data-m][data-y]').forEach(el=>{el.textContent=el.dataset[k]})}))})();</script>"
def p1_cards():
    h = p1('c-c').replace('<div class="sw2 p1s"', '<div class="sw2 p1s tg1"')
    return h[h.find('<div class="sw2'):h.rfind('</div>')]
pr = open(R + 'preise.html').read()
a = pr.find('<div class="bill-sw"'); b = pr.find('<div class="guar">')
pr = pr[:a] + '<div class="p1 c-c pl-live">' + p1_cards() + '</div>\n' + pr[b:]
pr = re.sub(r"<script>\(function\(\)\{const sw=document\.querySelector\('\.bill-sw'\).*?</script>", '', pr, flags=re.S)
a = pr.find('<div class="cmp">'); b = pr.find('</div></section>', a)
pr = pr[:a] + VV.table('t7 w7 w8 wp nl', 'lin', tip=False, sticky=True, fic=True, hk='k5').replace('<div class="cmpw">', '<div class="cmpw cmp-live">', 1) + pr[b:]
pr = pr.replace('</body>', VV.STUCK_JS + LIVE_JS.replace("document.querySelectorAll('.pl-live [data-m][data-y]')", "document.querySelectorAll('.pl-live [data-m][data-y],.cmpw.cmp-live [data-m][data-y]')") + '</body>')
pr = pr.replace('<link rel="stylesheet" href="themes/dp-sub.css">', '<link rel="stylesheet" href="themes/dp-sub.css"><link rel="stylesheet" href="themes/dp-p1.css">', 1)
open(R + 'preise.html', 'w').write(pr)
_css = open(os.path.join(os.path.dirname(__file__), 'preise_runde2.css')).read()
_keep = [l for l in _css.split('\n') if l.startswith(('.sw2', '.p1', '.ico')) and not l.startswith('.p1g,')]
open(R + 'themes/dp-p1.css', 'w').write('/* Tarif-Karten P1·c, erzeugt von tools/preise_runde2.py */\n' + '\n'.join(_keep) + '\n' + VV.CSS + '\n.cmpw.cmp-live{margin-top:34px;padding:0}\n.pl-live ul{margin:0;padding:0;list-style:none}.pl-live *{box-sizing:border-box}.pl-live{margin-top:30px}.pl-live .p1g{max-width:1260px;text-align:left}\n@media(max-width:900px){.pl-live .p1g{grid-template-columns:1fr;max-width:480px}}\n')
print('ok preise.html mit P1·c')
