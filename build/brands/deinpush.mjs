import { readFileSync } from 'fs';
import { de } from './de.mjs';

const N = 'DeinPush';
const base = de(N);

// Weniger „Shop“, mehr Software: kein Rabatt-Banner, keine Shop-Bewertungen,
// keine fremden Markenlogos, keine Follower-/Reichweiten-Versprechen.
const FEATURES = ['Konkurrenzanalyse', 'KI-Content', 'Planung & Auswertung'];
const steps = structuredClone(base.steps);
steps.h2 = `So arbeitest du mit <span class="hl">${N}</span>`;
steps.items[0].m = { ...steps.items[0].m, html: readFileSync(new URL('./dp-step1.html', import.meta.url), 'utf8') };
steps.items[1].m = { ...steps.items[1].m, html: readFileSync(new URL('./dp-step2.html', import.meta.url), 'utf8') };
steps.items[2].m.note = 'Du bringst die Ideen ein, die KI übernimmt die Fleißarbeit.';
steps.items[2].m = { ...steps.items[2].m, html: readFileSync(new URL('./dp-step3.html', import.meta.url), 'utf8') };
steps.items[3].m = { html: readFileSync(new URL('./dp-step4.html', import.meta.url), 'utf8'), title: 'Geplante Beiträge', tag: 'Auto-Post', sub: 'Diese Woche', badge: 'Geplant',
  rows: [['Reel · Mo 18:00', 'people/mia.webp'], ['Karussell · Mi 12:30', 'people/lena.webp'], ['Story · Do 19:00', 'people/sophie.webp'], ['Short · Sa 10:00', 'people/jonas.webp']] };
steps.items[4].m = { ...steps.items[4].m, title: 'Deine Beiträge', tag: 'Auswertung', sub: 'Letzte 7 Tage', rowSub: 'Auswertung bereit', when: 'Diese Woche', note: 'Beispielhafte Darstellung.' };
steps.items[4].m.rows = [['Reel · Morgenroutine', 'people/anna.webp'], ['Karussell · Café-Test', 'people/luca.webp'], ['Story · Q&A', 'people/lena.webp'], ['Short · 3 Tipps', 'people/mia.webp']];
steps.items[4].m = { ...steps.items[4].m, html: readFileSync(new URL('./dp-step5.html', import.meta.url), 'utf8') };
steps.items[5] = { h3: 'Erkenntnisse nutzen', p: 'Die KI fasst zusammen, was in deinen Auswertungen auffällt, und schlägt dir passende Ideen für die nächsten Beiträge vor.',
  m: { ...steps.items[5].m, pics: ['people/sophie.webp', 'people/luca.webp'], tag: 'KI-Vorschlag', when: 'Entwurf',
    text: 'Dein Reel zum Café-Test lief überdurchschnittlich gut. Vorschlag: eine Serie „Neue Cafés in deiner Stadt“, jeden Freitag um 18 Uhr.', follower: 'Als Entwurf speichern', follow: 'Übernehmen' } };
steps.items[5].m = { ...steps.items[5].m, html: readFileSync(new URL('./dp-step6.html', import.meta.url), 'utf8') };

const reviewItems = structuredClone(base.reviews.items);
reviewItems[3][1] = 'Die KI-Diashows sparen mir jede Woche Stunden. Inzwischen fragen sogar Restaurants nach einer Zusammenarbeit.';
const faq = structuredClone(base.faq);
faq.h2 = 'Häufige <span class="hl">Fragen</span>';
faq.closed = true;
faq.even = true;
faq.side = 'Alles Wichtige zu Funktionen, Konto und Daten. Deine Frage ist nicht dabei?';
faq.sideLink = 'Support kontaktieren';
faq.more = ''; // keine eigene FAQ-Seite
faq.items = [["Ist DeinPush sicher für mein Social-Media-Konto?", "Ja. DeinPush verbindet sich über sichere, offizielle Methoden. Du behältst die volle Kontrolle über dein Konto. Über 25.000 Konten vertrauen uns."], ["Welche Tools sind bei DeinPush enthalten?", "Wettbewerbsanalyse, KI-gestützte Content-Erstellung (Viral-Bibliothek, KI-Diashows und Remix), intelligente Planung und Performance-Analysen – alles auf einer Plattform."], ["Wie funktioniert die Wettbewerbsanalyse?", "DeinPush analysiert Konten von Wettbewerbern in deiner Nische und zeigt Muster bei Inhalten und Trends bei der Performance. Mit KI-Remix machst du aus erfolgreichen Ideen eigene Beiträge."], ["Was unterscheidet DeinPush von anderen Social-Media-Tools?", "Wir verbinden Wettbewerbsanalyse und KI-gestützte Content-Workflows auf einer Plattform. Deine Ergebnisse hängen von deiner Nische ab und davon, wie regelmäßig du veröffentlichst."], ["Funktioniert das für jede Art von Konto?", "Ja. Ob Fitness, Mode, Food oder ein anderes Thema – DeinPush passt die Tools an deine Nische an."], ["Ist DeinPush eine Software für Social-Media-Management?", "Ja. DeinPush ist eine Software für Wettbewerbsanalyse, KI-gestützte Content-Erstellung, Beitragsplanung und Workflow-Automatisierung. Es ist kein Marktplatz für Interaktionen, kein Bot-Dienst und kein Anbieter von Kennzahlen ohne Aussagekraft."], ["Wie lauten eure Rückerstattungsbedingungen?", "Du kannst innerhalb von 30 Tagen nach dem Kauf eine Rückerstattung beantragen. Unser Support-Team prüft den Antrag und entscheidet darüber. Rückerstattungen gelten nicht für Gratisguthaben oder Aktionsleistungen. DeinPush garantiert keine bestimmten Ergebnisse auf den Plattformen. Die vollständigen Bedingungen findest du in unseren Rückerstattungs- und Abrechnungsrichtlinien."]];

// Schritte im Scout-Stil: Icon, Nummer, Titel, Text
steps.icons = JSON.parse(readFileSync(new URL('./dp-step-icons.json', import.meta.url), 'utf8'));

export default {
  ...base,
  key: 'deinpush',
  name: N,
  title: 'DeinPush | KI-Plattform für Creator – Vorschau',
  logo: { src: 'deinpush-logo.svg', w: 175, h: 40 },
  tileIcons: { instagram: 'instagram-a.svg', tiktok: 'tiktok-a.svg', facebook: 'facebook-a.svg', youtube: 'youtube-a.svg', twitch: 'twitch-a.svg' },
  nav: [['Funktionen', '#fl-warum'], ['So funktioniert’s', '#fl-ablauf'], ['Erfahrungen', '#fl-stimmen'], ['Preise', 'preise.html'], ['FAQ', '#fl-fragen']],
  ctaNote: 'Ohne Verpflichtung · Jederzeit kündbar',
  header: { contact: 'Kontakt', cta: 'Jetzt starten', contactHref: 'kontakt.html', noContact: true, arrow: true },
  // Wie auf deinpush.de/start: Plattform-Kacheln und „Konto erstellen" führen in die Bestellstrecke.
  // Die Strecke startet nur über deinpush.de/start (direkte /setup-Links leiten zur Startseite um),
  // daher hier auf die Plattform-Auswahl der Live-Seite. Beim Einbau in Next: data-destination → landingNavigate.
  ctaHref: 'https://deinpush.de/start#fl-plattform',
  tileHref: 'https://deinpush.de/start#fl-plattform',
  hero: { ...base.hero, h1a: 'Dein KI-Arbeitsplatz für', h1b: 'Content, Planung und Analyse', checks: FEATURES, trustHtml: '<span class="tbar"><span class="ti"><i class="ldot"></i>Aktiv in 50+ Ländern</span><i class="tdv"></i><span class="ti"><span class="tav s"><img src="people/lena.webp" alt=""><img src="people/jonas.webp" alt=""><img src="people/sophie.webp" alt=""></span>25.000+ Creator</span></span>',
    tilesSub: '👉 Wähle dein Netzwerk, verbinde dein Profil und die KI analysiert deine Nische.', tileCta: 'Verbinden' },
  rating: { ...base.rating, score: '', label: '', people: 'Für Creator, Coaches und kleine Marken' },
  text: { ...base.text, words: { ...(base.text.words || {}), you: '' },
    lines: [
      `${N} durchleuchtet deine Nische|scan|und zeigt dir, welche Beiträge bei der Konkurrenz gerade gut ankommen.`,
      'Unsere KI erkennt, was deine Zielgruppe interessiert,|spark|und hilft dir, genau dazu passende Inhalte zu erstellen.',
      'Du planst deine Woche, behältst deine Zahlen im Blick|chart|und siehst, was wirklich wirkt.',
    ],
    chips: [
      ['Fitness-Creatorin', 'Hamburg', 'Plant eine Woche im Voraus', 'people/lena.webp'],
      ['Reise-Creatorin', 'München', 'Erstellt Diashows per KI', 'people/sophie.webp'],
      ['Tech-Creator', 'Berlin', 'Nutzt die Konkurrenzanalyse', 'people/jonas.webp'],
      ['Food-Creator', 'Köln', 'Postet regelmäßiger', 'people/luca.webp'],
      ['Kunst-Creatorin', 'Leipzig', 'Wertet seine Reels aus', 'people/anna.webp'],
    ] },
  textCards: {"pill": "So hilft dir DeinPush", "h2": "Drei Dinge, die die KI <span class=\"hl\">für dich übernimmt</span>", "cards": [["<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2\"/><circle cx=\"11.5\" cy=\"11.5\" r=\"3.5\"/><path d=\"m14 14 2.5 2.5\"/></svg>", "Nische verstehen", "DeinPush durchleuchtet deine Nische und zeigt dir, welche Beiträge bei der Konkurrenz gerade gut ankommen."], ["<svg viewBox=\"0 0 12 12\" fill=\"none\"><path d=\"M7.36477 1H4.63477V3.18H7.36477V1Z\" fill=\"currentColor\"/><path d=\"M8.11523 1V3.18H10.9352C10.6802 1.805 9.66523 1.005 8.11523 1Z\" fill=\"currentColor\"/><path d=\"M1 3.92993V8.09493C1 9.91493 2.085 10.9999 3.905 10.9999H8.095C9.915 10.9999 11 9.91493 11 8.09493V3.92993H1ZM7.22 8.08993L6.18 8.68993C5.96 8.81493 5.745 8.87993 5.545 8.87993C5.395 8.87993 5.26 8.84493 5.135 8.77493C4.845 8.60993 4.685 8.26993 4.685 7.82993V6.62993C4.685 6.18993 4.845 5.84993 5.135 5.68493C5.425 5.51493 5.795 5.54493 6.18 5.76993L7.22 6.36993C7.605 6.58993 7.815 6.89993 7.815 7.23493C7.815 7.56993 7.6 7.86493 7.22 8.08993Z\" fill=\"currentColor\"/><path d=\"M3.88641 1C2.33641 1.005 1.32141 1.805 1.06641 3.18H3.88641V1Z\" fill=\"currentColor\"/></svg>", "Passende Inhalte", "Unsere KI erkennt, was deine Zielgruppe interessiert, und hilft dir, genau dazu passende Inhalte zu erstellen."], ["<svg viewBox=\"0 0 12 12\" fill=\"none\"><path d=\"M11 11H1C0.795 11 0.625 10.83 0.625 10.625C0.625 10.42 0.795 10.25 1 10.25H11C11.205 10.25 11.375 10.42 11.375 10.625C11.375 10.83 11.205 11 11 11Z\" fill=\"currentColor\"/><path d=\"M4.875 2V11H7.125V2C7.125 1.45 6.9 1 6.225 1H5.775C5.1 1 4.875 1.45 4.875 2Z\" fill=\"currentColor\"/><path d=\"M1.5 5V11H3.5V5C3.5 4.45 3.3 4 2.7 4H2.3C1.7 4 1.5 4.45 1.5 5Z\" fill=\"currentColor\"/><path d=\"M8.5 7.5V11H10.5V7.5C10.5 6.95 10.3 6.5 9.7 6.5H9.3C8.7 6.5 8.5 6.95 8.5 7.5Z\" fill=\"currentColor\"/></svg>", "Zahlen im Blick", "Du planst deine Woche, behältst deine Zahlen im Blick und siehst, was wirklich wirkt."]]},
  steps,
  // Reihenfolge: Planung, Auswertungen, Anbindung oben; Konkurrenz, Content, Zeit unten.
  // Bilder als HTML (dp-why.json, erzeugt von tools/runde7.py), dadurch scharf.
  why: { ...base.why, small: '', topBtn: 'Jetzt starten', art: 'dp-why/why-{n}.svg?v=1215a',
    cards: [1, 4, 2, 0, 3, 5].map((i) => base.why.cards[i]),
    html: JSON.parse(readFileSync(new URL('./dp-why.json', import.meta.url), 'utf8')) },
  faq,
  reviews: { ...base.reviews, items: reviewItems, sum: '', source: null, noStarIcon: true, lead: 'So erleben Creator ihren Alltag mit DeinPush: mehr Struktur, regelmäßigere Posts und neue Kooperationen.<br>Jeder Weg ist anders, denn was du erreichst, hängt von deiner Nische und deinem Einsatz ab.', h2: 'Wie Creator mit <span class="hl">DeinPush</span> arbeiten', tags: ['Konkurrenzanalyse', 'Konkurrenzanalyse', 'Planung', 'KI-Content', 'Auswertungen', 'Alles an einem Ort'] },
  final: { ...base.final, cta: 'Jetzt starten', frame: true, dotStyle: 'rings', noIcon: true, plain: false, dotCls: 'm3', dotW: 250, dotH: 72, dotIcons: ["<svg viewBox=\"0 0 24 24\" fill=\"none\"><path d=\"M3.25 12C3.25 7.16751 7.16751 3.25 12 3.25C16.8325 3.25 20.75 7.16751 20.75 12C20.75 16.8325 16.8325 20.75 12 20.75C7.16751 20.75 3.25 16.8325 3.25 12ZM12 6.25C12.4142 6.25 12.75 6.58579 12.75 7V12C12.75 12.4142 12.4142 12.75 12 12.75C11.5858 12.75 11.25 12.4142 11.25 12V7C11.25 6.58579 11.5858 6.25 12 6.25ZM10 8.08223C10 7.89949 9.81059 7.7796 9.65181 7.87007C8.21726 8.68749 7.25 10.2308 7.25 12C7.25 14.6234 9.37665 16.75 12 16.75C14.6234 16.75 16.75 14.6234 16.75 12C16.75 10.2308 15.7827 8.68749 14.3482 7.87007C14.1894 7.7796 14 7.89948 14 8.08223V9.31619C14 9.39312 14.0358 9.46532 14.0946 9.51493C14.8012 10.1111 15.25 11.0031 15.25 12C15.25 13.7949 13.7949 15.25 12 15.25C10.2051 15.25 8.75 13.7949 8.75 12C8.75 11.0031 9.19881 10.1111 9.90539 9.51493C9.96419 9.46532 10 9.39312 10 9.31619V8.08223Z\" fill-rule=\"evenodd\" clip-rule=\"evenodd\" fill=\"currentColor\"/></svg>", "<svg viewBox=\"0 0 24 24\" fill=\"none\"><path d=\"M4.5 9.76594C4.5 5.73718 7.87403 2.5 12 2.5C16.126 2.5 19.5 5.73718 19.5 9.76594C19.5 12.1199 18.5269 14.2437 16.7051 15.5831C16.5794 15.6756 16.5033 15.7902 16.4767 15.9028C16.418 16.1521 16.353 16.441 16.2864 16.751C16.2666 16.8434 16.185 16.9095 16.0905 16.9095H12.95C12.8395 16.9095 12.75 16.82 12.75 16.7095V16.0456L13.7993 14.3975C14.0064 14.0722 13.9331 13.643 13.6299 13.4048L11.8308 11.992L12.6327 10.7326C12.8551 10.3832 12.7522 9.91958 12.4028 9.69712C12.0534 9.47466 11.5898 9.57757 11.3673 9.92698L10.2007 11.7594C9.9936 12.0847 10.0669 12.5139 10.3701 12.7521L12.1692 14.1649L11.3673 15.4243C11.2907 15.5447 11.25 15.6844 11.25 15.8271V16.7095C11.25 16.82 11.1605 16.9095 11.05 16.9095H7.90949C7.815 16.9095 7.73344 16.8434 7.71359 16.751C7.64697 16.441 7.58199 16.1522 7.52325 15.9028C7.49675 15.7902 7.42064 15.6756 7.2949 15.5831C5.47313 14.2437 4.5 12.1199 4.5 9.76594Z\" fill=\"currentColor\"/><path d=\"M8.28101 18.4095C8.15644 18.4095 8.06223 18.5223 8.08341 18.645C8.1876 19.249 8.26458 19.7924 8.28682 20.1599C8.34981 21.2011 9.11672 22.0588 10.1422 22.2803L10.3382 22.3227C11.4326 22.5591 12.5674 22.5591 13.6618 22.3227L13.8578 22.2803C14.8833 22.0588 15.6502 21.2011 15.7132 20.1599C15.7354 19.7924 15.8124 19.2491 15.9166 18.645C15.9378 18.5223 15.8436 18.4095 15.719 18.4095H8.28101Z\" fill=\"currentColor\"/></svg>", "<svg viewBox=\"0 0 24 24\" fill=\"none\"><path d=\"M7.74933 4C7.74933 3.58579 7.41354 3.25 6.99933 3.25C6.58511 3.25 6.24933 3.58579 6.24933 4V5.81643C4.75626 6.02751 3.57671 7.20845 3.37703 8.71484L3.29048 9.36779C3.2758 9.47849 3.26177 9.58926 3.24838 9.70008C3.21287 9.99405 3.44447 10.25 3.74058 10.25H20.258C20.5541 10.25 20.7857 9.99405 20.7502 9.70008C20.7368 9.58926 20.7228 9.47849 20.7081 9.36779L20.6216 8.71484C20.4219 7.20847 19.2424 6.02754 17.7493 5.81644V4C17.7493 3.58579 17.4135 3.25 16.9993 3.25C16.5851 3.25 16.2493 3.58579 16.2493 4V5.66763C13.4216 5.4158 10.5771 5.4158 7.74933 5.66763V4Z\" fill=\"currentColor\"/><path d=\"M20.9439 12.2256C20.9351 11.9591 20.715 11.75 20.4484 11.75H3.55019C3.28362 11.75 3.06346 11.9591 3.0547 12.2256C2.9953 14.0332 3.10511 15.8446 3.38384 17.6359C3.59485 18.9919 4.69651 20.0335 6.06225 20.1681L7.25525 20.2858C10.4103 20.5969 13.5883 20.5969 16.7433 20.2858L17.9363 20.1681C19.3021 20.0335 20.4037 18.9919 20.6148 17.6359C20.8935 15.8446 21.0033 14.0332 20.9439 12.2256Z\" fill=\"currentColor\"/></svg>", "<svg viewBox=\"0 0 24 24\" fill=\"none\"><path d=\"M21.9384 10.0018C21.4878 6.38151 18.6183 3.51202 14.998 3.06149C14.45 2.99329 14 3.44756 14 3.99984V10.4998C14 10.776 14.2239 10.9998 14.5 10.9998H21C21.5523 10.9998 22.0066 10.5499 21.9384 10.0018Z\" fill=\"currentColor\"/><path d=\"M12 4.49985C7.30558 4.49985 3.5 8.30543 3.5 12.9998C3.5 17.6943 7.30558 21.4998 12 21.4998C16.6944 21.4998 20.5 17.6943 20.5 12.9998C20.5 12.7237 20.2761 12.4998 20 12.4998H13C12.7239 12.4998 12.5 12.276 12.5 11.9998V4.99985C12.5 4.72371 12.2761 4.49985 12 4.49985Z\" fill=\"currentColor\"/></svg>"], dots: [['Woche 1', 'Start', 'Konto verbunden'], ['Woche 2', 'Ideen', 'erste KI-Entwürfe'], ['Woche 4', 'Plan', 'Posts eingeplant'], ['Woche 8', 'Überblick', 'Auswertung, was wirkt', true]], h2: 'Mach aus Ideen<br><em>fertige Posts</em>', sub: 'Analysiere, erstelle und plane deine Inhalte an einem Ort.', cta: 'Jetzt starten', checks: FEATURES },
  footer: { ...base.footer, html: readFileSync(new URL('./dp-footer.html', import.meta.url), 'utf8'), liveLegal: '', payImg: '', only: 'f1', ctaTitle: '', social: [], trust: ['DSGVO-konform', 'SOC 2 Typ II', 'Zahlungen nach PCI DSS', '256-Bit-Verschlüsselung'], locale2: [['lang', '🇩🇪 Deutsch'], ['cur', '€ EUR']], localeInBrand: true, legalOutside: true,
    tagline: `${N} ist dein KI-Arbeitsplatz für Social Media: Konkurrenzanalyse, KI-Content, Planung und Auswertung an einem Ort.`,
    cols: {
      Produkt: [{ t: 'Funktionen', href: '#fl-warum' }, { t: 'Preise', href: 'https://deinpush.de/pricing' }, { t: 'So funktioniert’s', href: '#fl-ablauf' }, { t: 'Erfahrungen', href: '#fl-stimmen' }],
      Hilfe: [{ t: 'FAQ', href: '#fl-fragen' }, { t: 'Kontakt', href: 'https://deinpush.de/contact' }],
      Rechtliches: [{ t: 'Impressum', href: 'https://deinpush.de/impressum' }, { t: 'Datenschutz', href: 'https://deinpush.de/privacy' }, { t: 'AGB', href: 'https://deinpush.de/terms-of-service' }, { t: 'Widerrufsbelehrung', href: 'https://deinpush.de/refund-policy' }, { t: 'Vertrag widerrufen', href: 'https://dein-push.de/vertrag-widerrufen' }],
    },
    legal: `${N} ist eine Software für Social-Media-Analyse, KI-gestützte Content-Erstellung und Beitragsplanung. Meta, Google, Facebook, Instagram, TikTok, YouTube, Twitch und deren Tochterunternehmen sind weder mit ${N} verbunden noch unterstützen oder sponsern sie ${N}. Alle Logos, Marken und Markennamen gehören ihren jeweiligen Inhabern.` },
  rawS1: readFileSync(new URL('./dp-steps-s1.html', import.meta.url), 'utf8'),
  rawS4: readFileSync(new URL('./dp-steps-s4.html', import.meta.url), 'utf8'),
  extraCss: ['dp-steps.css', 'dp-ui.css', 'dp-art.css', 'dp-s7.css', 'dp-footer.css'],
  extraJs: ['dp-linie.js'],
  sections: ['heroTiles', 'textCards', 'steps', 'why', 'reviews', 'faq', 'final'],
};
