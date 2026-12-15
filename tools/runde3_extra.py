# Varianten: Hinweis-Text (Lage + Stil) und Raketen-Icon. Wird von preise_runde2.py eingebunden.
import unterseiten as U
SP, SHIELD = U.SP, U.SHIELD
FINE = 'Followerzahlen und Interaktionen lassen sich nicht zusagen. Ergebnisse hängen von Inhalt, Nische und weiteren Faktoren ab. Pläne ab 1,60 € pro Tag. Jederzeit kündbar.'
FINE_S = 'Followerzahlen und Interaktionen lassen sich nicht zusagen. Ergebnisse hängen von Inhalt, Nische und weiteren Faktoren ab.'
INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.6v.1"/></svg>'
LEAD = 'Überzeugt dich der Service in den ersten 30 Tagen nicht, kannst du eine volle Erstattung anfragen (siehe <a href="agb.html">AGB</a>).'
GUAR = f'<div class="guar"><span>{SHIELD}30 Tage Geld-zurück</span><span>{SHIELD}Jederzeit kündbar</span><span>{SHIELD}Aktivierung innerhalb von 24 Stunden</span></div>'

def hero(fine_top='', star=''):
    return f'''<div class="fx-hero"><span class="pill">{SP}Preise</span><h1>In 30 Tagen zufrieden –<br><span class="hl">oder Geld zurück.{star}</span></h1><p class="lead">{LEAD}</p>{fine_top}</div>'''

def build(cards):
    v = []
    v.append(('H1', 'aktuell: kleiner grauer Text direkt unter dem Einleitungstext', hero(f'<p class="fx-a">{FINE}</p>') + cards + GUAR))
    v.append(('H2', 'Unter den Karten, mittig über den Garantie-Punkten, klein und grau', hero() + cards + f'<p class="fx-b">{FINE}</p>' + GUAR))
    v.append(('H3', 'Unter den Karten als dezente Info-Box mit i-Symbol', hero() + cards + GUAR + f'<div class="fx-c"><i>{INFO}</i><p>{FINE}</p></div>'))
    v.append(('H4', 'Fußnote: Sternchen an der Überschrift, Text ganz unten mit *', hero(star='<sup>*</sup>') + cards + GUAR + f'<p class="fx-d"><sup>*</sup>{FINE}</p>'))
    v.append(('H5', 'Ganz oben als schmale Leiste mit i-Symbol, über der Überschrift', f'<div class="fx-e"><i>{INFO}</i>{FINE_S}</div>' + hero() + cards + GUAR))
    v.append(('H6', 'In die Garantie-Zeile integriert: „Hinweis“ mit i-Symbol, Text erscheint beim Darüberfahren', hero() + cards + f'''<div class="guar"><span>{SHIELD}30 Tage Geld-zurück</span><span>{SHIELD}Jederzeit kündbar</span><span>{SHIELD}Aktivierung innerhalb von 24 Stunden</span><span class="fx-tip" tabindex="0">{INFO}Hinweis zu Ergebnissen<em>{FINE}</em></span></div>'''))
    v.append(('H7', 'Unter dem Umschalter, als zwei kleine Chips + Satz darunter', hero() + cards.replace('</div><div class="p1g">', f'</div><div class="fx-f"><span>Pläne ab 1,60 € pro Tag</span><span>Jederzeit kündbar</span><p>{FINE_S}</p></div><div class="p1g">', 1) + GUAR))
    return v

ROCKETS = [
    ('R0', 'aktuell', '<path d="M5 15c-1.5 1.3-2 4-2 6 2 0 4.7-.5 6-2"/><path d="M9 15 6 12c1.5-5 5.5-9 13-9 0 7.5-4 11.5-9 13z"/><circle cx="14.5" cy="9.5" r="1.8"/>', 'o'),
    ('R1', 'Rakete senkrecht, mit Flammen', '<path d="M12 2.5c3 2.2 4.5 5.6 4.5 9.5v4h-9v-4c0-3.9 1.5-7.3 4.5-9.5z"/><circle cx="12" cy="10" r="1.8"/><path d="M7.5 13 5 15.5V18l2.5-1.2M16.5 13l2.5 2.5V18l-2.5-1.2"/><path d="M10 19.5c.4 1 1 1.6 2 2 1-.4 1.6-1 2-2"/>', 'o'),
    ('R2', 'Rakete schräg, gefüllt', '<path d="M20.5 3.5c-6.5-.4-11 2.7-13.3 7.5l5.8 5.8c4.8-2.3 7.9-6.8 7.5-13.3z" fill="currentColor" stroke="none"/><circle cx="15" cy="9" r="1.7" fill="#fff" stroke="none"/><path d="M7.2 11 4 10.8 6.3 8.2c1.1-.9 2.6-1.2 4-.8M13 16.8l.2 3.2 2.6-2.3c.9-1.1 1.2-2.6.8-4" fill="currentColor" stroke="none"/><path d="M6.5 15.5c-1.6.6-2.6 2.4-2.8 4.8 2.4-.2 4.2-1.2 4.8-2.8"/>', 'o'),
    ('R3', 'Rakete mit Flugbahn-Linien', '<path d="M19.5 4.5c-5.6-.3-9.4 2.4-11.4 6.5l4.9 4.9c4.1-2 6.8-5.8 6.5-11.4z"/><circle cx="14.8" cy="9.2" r="1.6"/><path d="M3 21l3.5-3.5M3 16.5l2-2M7.5 21l2-2"/>', 'o'),
    ('R4', 'Rakete im Kreis-Abzeichen', '<circle cx="12" cy="12" r="9.5"/><path d="M16.5 7.5c-3.6-.2-6 1.5-7.3 4.2l3.1 3.1c2.7-1.3 4.4-3.7 4.2-7.3z"/><path d="M9.2 14.8c-.9.4-1.4 1.3-1.5 2.5 1.2-.1 2.1-.6 2.5-1.5"/>', 'o'),
    ('R5', 'Pfeil nach oben mit Schweif (Wachstum, abstrakt)', '<path d="M12 3v13"/><path d="m6.5 8.5 5.5-5.5 5.5 5.5"/><path d="M8 21c1-1.6 2.4-2.5 4-2.5s3 .9 4 2.5"/>', 'o'),
    ('R6', 'Blitz (Tempo statt Rakete)', '<path d="M13.5 2.5 5 13.5h6l-1 8 8.5-11h-6z"/>', 'o'),
    ('R7', 'Krone (Premium statt Rakete)', '<path d="M3.5 8.5 7.5 12l4.5-6.5 4.5 6.5 4-3.5-1.8 10H5.3z"/><path d="M5.5 21h13"/>', 'o'),
    ('R8', 'Diamant', '<path d="M6.5 4h11l3.5 5-9 11L3 9z"/><path d="M3 9h18M9.5 4 8 9l4 11 4-11-1.5-5"/>', 'o'),
    ('R9', 'Pokal', '<path d="M7.5 4h9v5a4.5 4.5 0 0 1-9 0z"/><path d="M7.5 6H4.5a3 3 0 0 0 3 4M16.5 6h3a3 3 0 0 1-3 4M12 13.5V17M8.5 20.5h7M9.5 17h5v3.5h-5z"/>', 'o'),
    ('R10', 'Medaille mit Stern', '<path d="M8 3h8l-2 6h-4z"/><circle cx="12" cy="15" r="5.5"/><path d="m12 12.3.9 1.8 2 .3-1.4 1.4.3 2-1.8-.9-1.8.9.3-2-1.4-1.4 2-.3z"/>', 'o'),
    ('R11', 'Stern-Funken (zwei Sterne)', '<path d="M10 3.5c.6 3.6 2.4 5.4 6 6-3.6.6-5.4 2.4-6 6-.6-3.6-2.4-5.4-6-6 3.6-.6 5.4-2.4 6-6z"/><path d="M17.5 14c.3 1.7 1.2 2.6 3 3-1.8.4-2.7 1.3-3 3-.3-1.7-1.2-2.6-3-3 1.8-.4 2.7-1.3 3-3z"/>', 'o'),
    ('R12', 'Diagramm mit Pfeil nach oben', '<path d="M4 20h16"/><path d="M7 16v-3M11 16v-6M15 16V8"/><path d="m14 4 4-0.5L18.5 7.5M18 3.5 12.5 9"/>', 'o'),
    ('R13', 'Fahne auf Berg (Ziel erreicht)', '<path d="m3 20 6.5-10 3.5 5 2.5-3.5L21 20z"/><path d="M12 10V3.5l5 2-5 2"/>', 'o'),
    ('R14', 'Schild mit Stern', '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><path d="m12 8.5 1.2 2.4 2.6.4-1.9 1.8.5 2.6-2.4-1.2-2.4 1.2.5-2.6-1.9-1.8 2.6-.4z"/>', 'o'),
    ('R15', 'Ebenen (Stapel, „alles drin“)', '<path d="m12 3.5 9 4.5-9 4.5L3 8z"/><path d="m3 12 9 4.5 9-4.5M3 16l9 4.5 9-4.5"/>', 'o'),
    ('R16', 'Ziel mit Pfeil', '<circle cx="11" cy="13" r="7.5"/><circle cx="11" cy="13" r="3.5"/><path d="M11 13 19.5 4.5M16 4.5h3.5V8"/>', 'o'),
    ('R17', 'Rakete, Umriss dicker, mit Fenster und Flosse', '<path d="M14.5 4c2.5-1 5-1 5.5-.5s.5 3-.5 5.5c-1.3 3.4-4.4 6.3-8.3 8L7 12.8c1.7-3.9 4.6-7 7.5-8.8z"/><circle cx="15" cy="9" r="1.8"/><path d="M7 12.8 4 12l3-3.5h3.5M11.2 17l.8 3 3.5-3v-3.5M5.5 18.5l-1.5 1.5"/>', 'o'),
    ('R18', 'Gefüllte Rakete im blauen Kreis (Abzeichen)', '<circle cx="12" cy="12" r="10" fill="currentColor" stroke="none"/><path d="M15.8 7.2c-2.9-.2-4.9 1.2-6 3.3l2.6 2.6c2.1-1.1 3.5-3.1 3.4-5.9z" fill="#fff" stroke="none"/><path d="M9.7 14.4c-.8.3-1.3 1.1-1.4 2.2 1.1-.1 1.9-.6 2.2-1.4" stroke="#fff"/>', 'o'),
    ('R19', 'Krone mit Funken', '<path d="M4 9 8 12.5l4-6 4 6L20 9l-1.6 9H5.6z"/><path d="M5.5 21h13"/><path d="M19.5 3v3M18 4.5h3"/>', 'o'),
]
def rocket_row():
    out = ''
    for k, t, d, _ in ROCKETS:
        svg = f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
        out += f'<div class="rk"><div class="rk-c"><span class="pi l">{svg}</span><span class="pi d">{svg}</span><b>Pro</b></div><p><b>{k}</b>{t}</p></div>'
    return f'<div class="rk-g">{out}</div>'

CSS = '''
.fx-hero{text-align:center;margin-bottom:28px}.fx-hero h1{margin:16px auto 0;font:900 clamp(30px,4.2vw,54px)/1.08 var(--font);letter-spacing:-.02em;color:var(--brand-navy)}.fx-hero .hl{color:var(--brand-blue)}
.fx-hero sup{font-size:.45em;vertical-align:top;position:relative;top:.3em}
.fx-hero .lead{max-width:640px;margin:16px auto 0;font:500 16.5px/1.6 var(--font);color:#3D4566}.fx-hero .lead a{color:var(--brand-navy);font-weight:700}
.fx-a{max-width:620px;margin:10px auto 0;font:500 13.5px/1.55 var(--font);color:var(--muted)}
.fx-b{max-width:700px;margin:28px auto 0;text-align:center;font:500 13px/1.6 var(--font);color:var(--muted)}
.fx-c{display:flex;gap:12px;align-items:flex-start;max-width:820px;margin:26px auto 0;padding:16px 18px;border-radius:14px;background:rgba(0,5,61,.04);box-shadow:inset 0 0 0 1px rgba(0,5,61,.07);text-align:left}
.fx-c i{display:grid;flex:none;color:var(--brand-blue)}.fx-c i svg{width:20px;height:20px}.fx-c p{margin:0;font:500 13.5px/1.55 var(--font);color:#4A5275}
.fx-d{max-width:760px;margin:22px auto 0;padding-top:16px;border-top:1px solid rgba(0,5,61,.08);text-align:center;font:500 12.5px/1.6 var(--font);color:var(--muted)}.fx-d sup{margin-right:3px}
.fx-e{display:flex;justify-content:center;align-items:center;gap:8px;width:max-content;max-width:100%;margin:0 auto 22px;padding:8px 14px;border-radius:99px;background:rgba(0,5,61,.05);font:600 12.5px/1.4 var(--font);color:#4A5275}.fx-e i{display:grid;color:var(--brand-blue)}.fx-e svg{width:15px;height:15px}
.fx-tip{position:relative;cursor:help;color:var(--brand-navy)!important}.fx-tip svg{color:var(--brand-blue)!important}
.fx-tip em{position:absolute;bottom:calc(100% + 10px);left:50%;z-index:5;width:320px;padding:12px 14px;border-radius:12px;background:var(--brand-navy);color:#fff;font:500 13px/1.5 var(--font);font-style:normal;text-align:left;transform:translateX(-50%);opacity:0;pointer-events:none;transition:opacity .15s}
.fx-tip:hover em,.fx-tip:focus em{opacity:1}
.fx-f{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;max-width:640px;margin:-18px auto 28px}.fx-f span{padding:7px 12px;border-radius:99px;background:rgba(0,5,61,.06);font:700 13px/1 var(--font);color:var(--brand-navy)}.fx-f p{flex-basis:100%;margin:6px 0 0;text-align:center;font:500 13px/1.5 var(--font);color:var(--muted)}
.vframe .guar{display:flex;justify-content:center;flex-wrap:wrap;gap:10px 26px;margin-top:30px;font:600 14px/1 var(--font);color:var(--muted)}.vframe .guar span{display:inline-flex;align-items:center;gap:7px}.vframe .guar svg{width:17px;height:17px;color:#16A34A}
.rk-g{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.rk{padding:18px;border-radius:16px;background:#fff;box-shadow:0 0 0 1px #E6E9F1}
.rk-c{display:flex;align-items:center;gap:10px}.rk-c b{font:800 21px/1 var(--font);color:var(--brand-navy)}
.rk .pi{display:grid;place-items:center;width:40px;height:40px;border-radius:11px}.rk .pi svg{width:21px;height:21px}
.rk .pi.l{background:#F3F5F9;color:var(--brand-blue)}.rk .pi.d{background:#1B2046;color:#7DB4FF}
.rk p{margin:14px 0 0;font:500 13.5px/1.4 var(--font);color:var(--muted)}.rk p b{margin-right:6px;padding:3px 7px;border-radius:6px;background:var(--brand-blue);color:#fff;font:800 11.5px/1 var(--font)}
@media(max-width:900px){.rk-g{grid-template-columns:1fr 1fr}.fx-tip em{width:260px}}
'''
