// Gemeinsame deutsche Texte für DeinPush und FollowerWave.
// Gleiche Idee und Abfolge wie die BuzzHike-Vorlage, aber eigene Formulierungen.
// {N} wird durch den Markennamen ersetzt.

export const IMG = 'https://deinpush.de/img/funnel/landing/';

export const platforms = {
  rotate: ['Instagram', 'TikTok', 'YouTube', 'Facebook', 'Twitch'],
  tabs: ['Instagram', 'TikTok', 'Facebook', 'YouTube', 'Twitch'],
  files: { Instagram: 'instagram', TikTok: 'tiktok', YouTube: 'youtube', Facebook: 'facebook', Twitch: 'twitch' },
};

export const de = (N) => ({
  lang: 'de',
  imgBase: IMG,
  platforms,
  nav: [['Analysen', '#fl-ablauf'], ['Inhalte', '#fl-ablauf'], ['Planung', '#fl-ablauf'], ['Bewertungen', '#fl-stimmen'], ['Ergebnisse', '#fl-warum']],
  header: { contact: 'Kontakt', cta: 'Jetzt starten' },
  hero: {
    eyebrow: 'KI-Plattform für Creator',
    h1a: 'Mehr Reichweite auf',
    h1b: 'mit smarter KI',
    cta: 'Jetzt starten',
    checks: ['Start in 2 Minuten', 'Ohne Passwort', '30-Tage-Garantie'],
    tilesSub: '👉 Wähle dein Netzwerk, verbinde dein Profil und deine KI legt sofort los.',
    tileCta: 'Jetzt starten',
  },
  plat: {
    pill: 'Schnellstart',
    h3: 'Wo möchtest du wachsen?',
    p: '👉 Wähle dein Netzwerk, verbinde dein Profil und deine KI legt sofort los.',
    btn: 'Weiter mit {p}',
    liveTag: 'LIVE',
    live: 'Creator aus über 50 Ländern sind schon dabei.',
  },
  rating: {
    avatars: ['people/lena.webp', 'people/jonas.webp', 'people/sophie.webp', 'people/luca.webp', 'people/anna.webp'],
    people: 'Mehr als 25.000 Creator und Marken',
  },
  logos: {
    h2: 'Diese Marken und Creator <span class="hl">setzen auf uns</span>',
    list: ['farfetch', 'mixtiles', 'mont_blanc', 'sennheiser', 'bonprix', 'victorias_secret', 'birkenstock', 'dbrand'],
  },
  text: {
    lines: [
      `${N} durchleuchtet deine Nische|scan|und zeigt dir, welche Beiträge bei der Konkurrenz gerade zünden.`,
      'Unsere KI erkennt, wer sich für dein Thema interessiert,|spark|und bringt deine Inhalte genau zu diesen Menschen.',
      'Du gibst das Tempo vor, behältst deine Zahlen im Blick|chart|und wirst Woche für Woche sichtbarer.',
    ],
    loved: 'Creator im ganzen Land sind begeistert.',
    chips: [
      ['Fitness-Creatorin', 'Hamburg', 'Zielgruppe wächst', 'people/lena.webp'],
      ['Reise-Creatorin', 'München', 'Konstant im Plus', 'people/sophie.webp'],
      ['Tech-Creator', 'Berlin', 'Mehr Reichweite im Thema', 'people/jonas.webp'],
      ['Food-Creator', 'Köln', 'Community wächst', 'people/luca.webp'],
      ['Kunst-Creatorin', 'Leipzig', 'Neue Fans gewonnen', 'people/anna.webp'],
    ],
  },
  steps: {
    pill: 'In 6 Schritten',
    h2: `So wächst du mit <span class="hl">${N}</span>`,
    lead: 'Dein kompletter Social-Media-Ablauf an einem Ort.',
    label: 'Schritt',
    items: [
      { h3: 'Profil verbinden', p: 'Verbinde deine Konten mit wenigen Klicks. Schon in den ersten Minuten lernt die KI deine Nische kennen.',
        m: { title: 'Instagram verbinden', field: '@deinname', btn: 'Profil verbinden', secure: 'Verschlüsselte Verbindung' } },
      { h3: 'Konkurrenz verstehen, eigene Ideen entwickeln', p: 'Vergleiche Beiträge, Engagement und Trends anderer Accounts. Die KI macht aus funktionierenden Ansätzen neue Bilder und Texte in deinem Stil, fertig zum Posten.',
        m: { title: 'Ideen-Remix', tag: 'KI', sub: 'Öffentliche Beiträge aus deiner Nische werden ausgewertet …',
          rows: [['@fitlab.berlin', 'Morgenroutine in 5 Schritten …', '12.400', '89'], ['@studio.mira', 'Warum dieses Reel viral ging …', '8.200', '42'], ['@brandhaus', 'Der Workflow, der alles ändert …', '24.100', '312']],
          note: 'Erkenne, was ankommt, und mach etwas Eigenes daraus.' } },
      { h3: 'Inhalte mit KI erstellen', p: 'Viral-Bibliothek, KI-Diashows und smarte Vorlagen helfen dir, regelmäßig zu posten, ohne stundenlang daran zu sitzen.',
        m: { title: 'Content-Studio', tag: 'Inklusive', t1: 'Diashow', t2: 'Reaktion', prog: 'KI erstellt deinen Beitrag …', note: 'Du kümmerst dich um die Inhalte, dein Growth Manager um die Reichweite.' } },
      { h3: 'Planen und automatisch posten', p: 'Lege Beiträge im Voraus an und bestimme, wie oft gepostet wird. Dein Kanal bleibt aktiv, auch wenn du gerade offline bist.',
        m: { title: 'Passende Zielgruppe', tag: 'KI-Targeting', sub: 'Gleiche Nische', badge: 'Passt',
          rows: [['lisa.unterwegs', 'https://randomuser.me/api/portraits/women/65.jpg'], ['jana.style', 'https://randomuser.me/api/portraits/women/21.jpg'], ['paul.tech', 'https://randomuser.me/api/portraits/men/22.jpg'], ['emma.kocht', 'https://randomuser.me/api/portraits/women/90.jpg']] } },
      { h3: 'Ergebnisse auswerten', p: 'Sieh auf einen Blick, welche Beiträge funktionieren und welche nicht, und verbessere deine Strategie mit jedem Post.',
        m: { title: 'Deine Community', tag: 'Wächst stetig', sub: 'Neue Interaktionen', rowSub: 'hat auf deinen Beitrag reagiert', when: 'Gerade eben',
          rows: [['julia.moves', 'https://randomuser.me/api/portraits/women/33.jpg'], ['tim.laeuft', 'https://randomuser.me/api/portraits/men/41.jpg'], ['marie.daily', 'https://randomuser.me/api/portraits/women/57.jpg'], ['nina.shots', 'https://randomuser.me/api/portraits/women/79.jpg']],
          note: 'Beispielhafte Darstellung. Echte Ergebnisse können deutlich abweichen.' } },
      { h3: 'Erkenntnisse nutzen', p: 'Mit optionalen Reichweiten-Tools finden mehr passende Menschen zu deinem Profil und interagieren mit deinen Inhalten.',
        m: { user: 'clara.creates', pics: ['https://randomuser.me/api/portraits/women/26.jpg', 'https://randomuser.me/api/portraits/men/52.jpg'], when: 'Vor 5 Minuten', tag: 'Neu', text: 'Endlich das neue Café um die Ecke getestet ☕️ Super gemütlich und das Team ist total herzlich. Klare Empfehlung, ich komme ganz sicher wieder!', more: 'Mehr anzeigen', follower: '@leon.hart', follow: '+ Folgen' } },
    ],
  },
  why: {
    pill: `Darum ${N}`,
    h2: 'Alles, was Creator brauchen, <span class="hl">an einem Ort</span>',
    lead: `${N} bündelt Konkurrenzanalyse, KI-Content und Planung in einer Plattform. So arbeitest du wie mit einer eigenen Social-Media-Agentur, nur ohne deren Kosten.`,
    cards: [
      ['Konkurrenz im Blick', '🔍', 'Finde heraus, welche Beiträge in deiner Nische funktionieren, und übertrage erfolgreiche Muster per KI auf deine eigenen Inhalte.'],
      ['Planung ohne Chaos', '📅', 'Entwürfe, Warteschlange und Veröffentlichung an einem Ort. Kein Hin und Her mehr zwischen Tabellen, Notizen und Erinnerungen.'],
      ['Sichere Anbindung', '🛡️', 'Deine Konten werden über offiziell freigegebene Schnittstellen der Plattformen verbunden.'],
      ['Content per KI', '✨', 'Viral-Bibliothek, Diashows und fertige Entwürfe: Du postest öfter und hast trotzdem weniger Arbeit.'],
      ['Klare Auswertungen', '📈', 'Erkenne, was funktioniert und wo du ansetzen solltest, mit Kennzahlen, die wirklich etwas aussagen.'],
      ['Spart Zeit und Geld', '⏱️', 'Eine Plattform statt vieler Tools und Freelancer. Oft günstiger als eine Teilzeitkraft für Social Media.'],
    ],
    cta: 'Jetzt starten',
    small: 'Keine Vertragsbindung · Jederzeit kündbar',
  },
  reviews: {
    pill: 'Erfahrungen',
    h2: 'Echte Creator, <span class="hl">echte Erfahrungen</span>',
    // PLATZHALTER: vor Live-Schaltung durch echte TrustShop-Bewertungen ersetzen (Titel, Text, Name, Rolle, Foto, Datum)
    placeholder: true,
    items: [
      ['Endlich Plan statt Bauchgefühl', 'Früher habe ich einfach drauflos gepostet. Jetzt weiß ich vorher, welche Themen in meiner Nische laufen, und meine Reels werden endlich gesehen.', 'Lena M.', 'Fitness-Creatorin', 'people/lena.webp', '3. Dezember 2026'],
      ['Die erste bezahlte Review', 'Die Konkurrenzanalyse hat mir gezeigt, welche Formate fehlen. Zwei Monate später kam die erste Anfrage für eine bezahlte Produkt-Review.', 'Jonas B.', 'Tech-Creator', 'people/jonas.webp', '17. Oktober 2026'],
      ['Mein Profil läuft auch auf Reisen', 'Ich plane meine Reiseposts jetzt eine Woche im Voraus. Mein Profil bleibt aktiv, auch wenn ich unterwegs kaum Netz habe.', 'Sophie K.', 'Reise-Creatorin', 'people/sophie.webp', '22. August 2026'],
      ['Kooperationen von selbst', 'Die KI-Diashows sparen mir jede Woche Stunden. Und mittlerweile fragen sogar Restaurants von sich aus nach einer Zusammenarbeit.', 'Luca A.', 'Food-Creator', 'people/luca.webp', '9. November 2026'],
      ['Mehr Aufträge als je zuvor', 'Ich sehe genau, welche Bilder gut ankommen. Seitdem bekomme ich spürbar mehr Anfragen für Auftragsarbeiten.', 'Anna S.', 'Kunst-Creatorin', 'people/anna.webp', '28. Juni 2026'],
      ['Schluss mit Zettelwirtschaft', 'Alles an einem Ort statt drei Apps und einer Excel-Liste. Ich poste regelmäßiger und habe trotzdem mehr Zeit fürs Training.', 'Mia L.', 'Lauf-Creatorin', 'people/mia.webp', '14. September 2026'],
    ],
    lead: 'So erleben Creator ihren Alltag mit '+N+': mehr Struktur, regelmäßigere Posts und neue Kooperationen. Jeder Weg ist anders, denn wie schnell du wächst, hängt von deiner Nische und deinem Einsatz ab.',
  },
  faq: {
    h2: 'Häufig gestellte <span class="hl">Fragen &amp; Antworten</span>',
    items: [
      ['Wie läuft die Konkurrenzanalyse ab?', 'Wir werten öffentliche Accounts aus deiner Nische aus und zeigen dir, welche Inhalte und Formate gerade gut laufen. Per Remix entstehen daraus eigene Beiträge.'],
      [`Ist mein Konto bei ${N} sicher?`, 'Ja. Die Verbindung läuft über sichere, offizielle Wege und du behältst jederzeit die volle Kontrolle über dein Konto. Mehr als 25.000 Konten sind bereits dabei.'],
      [`Was steckt alles in ${N}?`, 'Konkurrenzanalyse, KI-Content (Viral-Bibliothek, Diashows und Remix), Beitragsplanung und Auswertungen, gebündelt in einer Plattform.'],
      [`Was macht ${N} anders als andere Tools?`, 'Bei uns greifen Analyse und KI-Content-Erstellung direkt ineinander. Wie schnell du wächst, hängt von deiner Nische ab und davon, wie regelmäßig du postest.'],
      [`Passt ${N} zu meinem Thema?`, 'Ja. Ob Fitness, Fashion, Food oder etwas ganz anderes: Die Tools stellen sich auf deine Nische ein.'],
      [`Ist ${N} ein Social-Media-Tool?`, `Ja. ${N} ist eine Software für Konkurrenzanalyse, KI-Content, Planung und Automatisierung. Wir sind kein Bot-Dienst und verkaufen keine leeren Kennzahlen.`],
      ['Wie funktioniert die Rückerstattung?', 'Innerhalb von 30 Tagen nach dem Kauf kannst du eine Erstattung beantragen, unser Support prüft jeden Antrag einzeln. Gratisguthaben und Aktionsleistungen sind davon ausgenommen. Bestimmte Ergebnisse auf den Plattformen können wir nicht garantieren. Alle Details findest du in unseren Erstattungs- und Abrechnungsrichtlinien.'],
    ],
    more: 'Deine Frage war nicht dabei? <a href="#">Alle FAQ’s anschauen.</a>',
  },
  final: { h2: 'Social Media,<br>endlich entspannt', cta: 'Jetzt starten', small: 'Keine Vertragsbindung · Jederzeit kündbar' },
  footer: {
    h3: `Über 25.000 Creator und Marken in mehr als 50 Ländern wachsen bereits mit ${N}.`,
    btn1: 'Jetzt starten', btn2: 'Erfahrungen lesen',
    platformsH: 'Plattformen', securityH: 'Sicherheit',
    ctaTitle: 'Bereit für mehr Reichweite?', ctaSub: 'In 2 Minuten eingerichtet · Ohne Passwort',
    tagline: `Die KI-Plattform für Creator: Konkurrenzanalyse, KI-Content und Planung an einem Ort.`,
    f6Title: 'Schließ dich <span class="hl">25.000+ Creatorn</span> an', f6Text: 'Starte heute und sieh in wenigen Minuten, was in deiner Nische funktioniert.',
    payImg: 'https://dein-push.de/img/adhero/payments.png', payAlt: 'PayPal, Apple Pay, Google Pay, Visa, Mastercard, American Express, Revolut, Klarna',
    social: [['instagram-a.svg', 'Instagram'], ['tiktok-a.svg', 'TikTok'], ['youtube-a.svg', 'YouTube'], ['facebook-a.svg', 'Facebook']],
    cols: {
      Plattformen: [['instagram-a.svg', 'Instagram'], ['tiktok-a.svg', 'TikTok'], ['youtube-a.svg', 'YouTube'], ['facebook-a.svg', 'Facebook'], ['twitch-a.svg', 'Twitch']],
      Produkt: ['Konkurrenzanalyse', 'KI-Content', 'Planung', 'Auswertungen', 'Bewertungen'],
      Hilfe: ['Kontakt', 'FAQ', 'Blog', 'Preise'],
      Rechtliches: ['Impressum', 'Datenschutzerklärung', 'AGB', 'Widerrufsbelehrung', 'Vertrag widerrufen'],
    },
    security: ['DSGVO-konform', 'SOC 2 Typ II', 'Zahlungen nach PCI DSS', '256-Bit-Verschlüsselung'],
    locale: '🇩🇪 Deutsch · € EUR',
    legal: `${N} ist eine unabhängige Social-Media-Marketing-Agentur. Meta, Google, Facebook, Instagram, TikTok, YouTube, Twitch und deren Tochterunternehmen sind weder mit ${N} verbunden noch unterstützen oder sponsern sie ${N}. Wir schützen deine Privatsphäre: Für unsere Leistungen brauchen wir nur deinen Benutzernamen, niemals dein Passwort oder andere persönliche Daten. Alle Logos, Marken und Markennamen gehören ihren jeweiligen Inhabern, wir erheben darauf keine Eigentumsansprüche. Wir halten die Community-Regeln und Richtlinien dieser Plattformen vollständig ein.`,
    copy: `© 2026 ${N}. Alle Rechte vorbehalten.`,
    liveLegal: 'DeinPush vermittelt Reichweite für soziale Netzwerke wie Instagram, TikTok und Facebook – darunter Follower, Likes und Videoaufrufe zu attraktiven Konditionen. Wir legen großen Wert auf eine schnelle Abwicklung und freundlichen Support. Aus ethischen und rechtlichen Gründen behalten wir uns vor, bestimmte Inhalte von unseren Leistungen auszuschließen. Dazu gehören unter anderem politische Parteien und Personen, illegale Inhalte, FSK-18-Material, rassistische Beiträge, Produktbewertungen, Gewinnspiele und Abstimmungen. Näheres regeln unsere Allgemeinen Geschäftsbedingungen. Wichtig: DeinPush ist kein offizieller Partner der genannten sozialen Netzwerke. Alle verwendeten Markennamen wie Instagram™, Facebook™ und TikTok™ sind Eigentum ihrer jeweiligen Unternehmen – Instagram LLC, Facebook Inc. und ByteDance Ltd.',
    links: ['Impressum', 'Datenschutzerklärung', 'Allgemeine Geschäftsbedingungen', 'Widerrufsbelehrung', 'Vertrag widerrufen', 'Preise', 'Kontakt'],
  },
  sections: ['heroTiles', 'logos', 'text', 'steps', 'why', 'reviews', 'faq', 'final'],
});

export const xbar = ({ code, img, imgM }) => `<div class="xbar"><div class="bgd"></div><div class="in">
 <span class="t"><em>🎄</em>Merry Christmas-Special!</span>
 <span class="m"><span class="long">Mit dem Code</span><span class="code">${code}</span><span class="long">– 20% Rabatt auf alles ab 25 € Bestellwert.</span><span class="short">20% Rabatt ab 25 €!</span></span>
 <div class="cdn" id="xcd"><div><b class="d">12</b><span>Tage</span></div><i></i><div><b class="h">16</b><span>Std</span></div><i></i><div><b class="mi">35</b><span>Min</span></div></div>
</div></div>`;
