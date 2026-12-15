# Varianten für den unteren Teil der Kontaktseite (Kontaktkarte + Formular)
import re
import unterseiten as U
R = U.R
K = open(R + 'kontakt.html').read()
FORM = K[K.find('<article class="kt2-form">'):K.find('</article>', K.find('<article class="kt2-form">')) + 10]
ONE = K[K.find('<article class="kc one">'):K.find('</article>', K.find('<article class="kc one">')) + 10]
FORM_NOFORMID = FORM.replace('id="ktForm" ', '')
P, M, CL = U.PHONE, U.MAILADR, U.I_CLOCK
IP, IM = U.I_PHONE, U.I_MAILF
def row(ic, small, big, href, hrs, cls=''):
    return f'<a class="kv-row {cls}" href="{href}"><i>{ic}</i><span><small>{small}</small><b>{big}</b><em>{CL}{hrs}</em></span><svg class="ch" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m9.5 6 6 6-6 6"/></svg></a>'
PH = lambda c='': row(IP, 'Telefon', P[0], 'tel:' + P[1], 'Mo.–Fr.: 9:00 – 18:00 Uhr', c)
ML = lambda c='': row(IM, 'E-Mail', M, 'mailto:' + M, 'Täglich: 9:00 – 23:00 Uhr', c)
def variants():
    f = FORM_NOFORMID
    return [
        ('C1', 'aktuell', f'<div class="kt2-row">{ONE}{f}</div>'),
        ('C2', 'Links ohne Karte: Überschrift und zwei Kontakt-Zeilen, rechts das Formular', f'''<div class="kv2"><div class="l"><span class="tg">Direkt erreichen</span><h2>Lieber anrufen oder<br>direkt schreiben?</h2><p>Unser Team ist persönlich für dich da und kümmert sich zeitnah um dein Anliegen.</p>{PH()}{ML()}</div>{f}</div>'''),
        ('C3', 'Eine große Karte: links dunkelblaue Fläche mit Telefon und E-Mail, rechts das Formular', f'''<div class="kv3"><div class="l"><h2>Direkt erreichen</h2><p>Ruf uns an oder schreib uns – wir kümmern uns zeitnah um dein Anliegen.</p>{PH('dk')}{ML('dk')}</div>{f.replace('<article class="kt2-form">','<div class="kt2-form fl">').replace('</form></article>','</form></div>')}</div>'''),
        ('C4', 'Oben zwei schmale Kontakt-Karten nebeneinander, darunter das Formular mittig', f'''<div class="kv4"><div class="top">{PH('cd')}{ML('cd')}</div>{f}</div>'''),
        ('C5', 'Formular links (breit), rechts zwei kleine gestapelte Karten', f'''<div class="kv5">{f}<div class="r">{PH('cd')}{ML('cd')}<div class="note"><b>Antwort per E-Mail</b><span>Wir melden uns an die Adresse, die du im Formular angibst.</span></div></div></div>'''),
        ('C6', 'Wie C1, aber Karte ohne Bild; Telefon und E-Mail als helle Zeilen statt blauer Buttons', f'''<div class="kt2-row"><article class="kc one kv6"><div class="kb"><span class="tg">Direkt erreichen</span><h2>Ruf an oder schreib uns</h2><p>Unser Team ist persönlich für dich da und kümmert sich zeitnah um dein Anliegen.</p>{PH()}{ML()}</div></article>{f}</div>'''),
    ]
CSS = '''
.vframe.kvf{padding:40px 30px;background:#F9FAFB url(hero-bg.webp) top center/max(1920px,100%) auto no-repeat}
.kv-row{display:flex;align-items:center;gap:14px;margin-top:12px;padding:16px 18px;border-radius:16px;background:#fff;box-shadow:0 0 0 1px #E6E9F1;text-decoration:none;text-align:left;transition:box-shadow .15s}
.kv-row:hover{box-shadow:0 0 0 2px var(--brand-blue)}
.kv-row>i{display:grid;place-items:center;flex:none;width:48px;height:48px;border-radius:14px;background:var(--brand-blue);color:#fff}.kv-row>i svg{width:22px;height:22px}
.kv-row>span{flex:1;min-width:0}.kv-row small{display:block;font:700 12px/1 var(--font);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.kv-row b{display:block;margin-top:6px;font:800 19px/1.2 var(--font);color:var(--brand-navy);word-break:break-all}
.kv-row em{display:flex;align-items:center;gap:5px;margin-top:6px;font:600 12.5px/1 var(--font);font-style:normal;color:var(--muted)}.kv-row em svg{width:13px;height:13px}
.kv-row .ch{flex:none;width:18px;height:18px;color:var(--brand-blue)}
.kv-row.dk{background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}.kv-row.dk b{color:#fff}.kv-row.dk small,.kv-row.dk em{color:#AEB7CF}.kv-row.dk .ch{color:#7DB4FF}
.kv-row.cd{margin:0;padding:20px}
.tg{display:inline-block;padding:6px 10px;border-radius:7px;background:var(--brand-sky);color:var(--brand-blue);font:800 13px/1 var(--font)}
.kv2{display:grid;grid-template-columns:1fr 1.15fr;gap:48px;max-width:1260px;margin:0 auto;align-items:center}
.kv2 h2{margin:14px 0 0;font:900 clamp(28px,3vw,40px)/1.15 var(--font);color:var(--brand-navy)}.kv2 .l>p{margin:14px 0 18px;font:500 16px/1.6 var(--font);color:#3D4566}
.kv3{display:grid;grid-template-columns:.9fr 1.2fr;max-width:1260px;margin:0 auto;border-radius:24px;background:#fff;box-shadow:0 0 0 1px #E6E9F1;overflow:hidden}
.kv3 .l{padding:40px 34px;background:radial-gradient(420px 260px at 0 0,rgba(1,119,252,.45),transparent 65%),#00053D;color:#fff}
.kv3 .l h2{margin:0;font:900 32px/1.15 var(--font);color:#fff}.kv3 .l>p{margin:12px 0 22px;font:500 15.5px/1.6 var(--font);color:#AEB7CF}
.kv3 .fl{padding:38px;box-shadow:none;border-radius:0}
.kv4 .top{display:grid;grid-template-columns:1fr 1fr;gap:18px;max-width:820px;margin:0 auto 22px}
.kv4 .kt2-form{max-width:820px;margin:0 auto}
.kv5{display:grid;grid-template-columns:1.6fr 1fr;gap:24px;max-width:1260px;margin:0 auto;align-items:start}
.kv5 .r{display:grid;gap:16px}.kv5 .note{padding:20px;border-radius:16px;background:rgba(0,5,61,.04);box-shadow:inset 0 0 0 1px rgba(0,5,61,.07)}.kv5 .note b{display:block;font:800 15.5px/1.2 var(--font);color:var(--brand-navy)}.kv5 .note span{display:block;margin-top:6px;font:500 14px/1.5 var(--font);color:var(--muted)}
.kv6 .kb{align-items:stretch;text-align:left;padding:30px 30px 28px}.kv6 .tg{align-self:flex-start}.kv6 h2{margin-top:14px}.kv6 .kb>p:not(.hrs){margin-bottom:10px}
@media(max-width:900px){.kv2,.kv3,.kv5,.kv4 .top{grid-template-columns:1fr}}
'''
