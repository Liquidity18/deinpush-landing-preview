import { de } from './de.mjs';

const N = 'DeinPush';
const base = de(N);

// Weniger „Shop“, mehr Software: kein Rabatt-Banner, keine Shop-Bewertungen,
// keine fremden Markenlogos, keine Follower-/Reichweiten-Versprechen.
const FEATURES = ['Konkurrenzanalyse', 'KI-Content', 'Planung & Auswertung'];
const steps = structuredClone(base.steps);
steps.h2 = `So arbeitest du mit <span class="hl">${N}</span>`;
steps.items[2].m.note = 'Du bringst die Ideen ein, die KI übernimmt die Fleißarbeit.';
steps.items[3].m = { title: 'Geplante Beiträge', tag: 'Auto-Post', sub: 'Diese Woche', badge: 'Geplant',
  rows: [['Reel · Mo 18:00', 'people/mia.webp'], ['Karussell · Mi 12:30', 'people/lena.webp'], ['Story · Do 19:00', 'people/sophie.webp'], ['Short · Sa 10:00', 'people/jonas.webp']] };
steps.items[4].m.tag = 'Auswertung';
steps.items[4].m.rows = [['julia.moves', 'people/anna.webp'], ['tim.laeuft', 'people/luca.webp'], ['marie.daily', 'people/lena.webp'], ['nina.shots', 'people/mia.webp']];
steps.items[5] = { h3: 'Erkenntnisse nutzen', p: 'Die KI fasst zusammen, was in deinen Auswertungen auffällt, und schlägt dir passende Ideen für die nächsten Beiträge vor.',
  m: { ...steps.items[5].m, pics: ['people/sophie.webp', 'people/luca.webp'], tag: 'KI-Vorschlag', when: 'Entwurf',
    text: 'Dein Reel zum Café-Test lief überdurchschnittlich gut. Vorschlag: eine Serie „Neue Cafés in deiner Stadt“, jeden Freitag um 18 Uhr.', follower: 'Als Entwurf speichern', follow: 'Übernehmen' } };

const faq = structuredClone(base.faq);
faq.h2 = 'Häufige <span class="hl">Fragen</span>';
faq.closed = true;
faq.even = true;
faq.side = 'Alles Wichtige zu Funktionen, Konto und Daten. Deine Frage ist nicht dabei?';
faq.sideLink = 'Support kontaktieren';
faq.items = [["Was ist DeinPush?", "DeinPush ist eine Software für Social Media. Sie bündelt Konkurrenzanalyse, KI-gestützte Content-Erstellung, Beitragsplanung und Auswertungen an einem Ort."], ["Für wen ist DeinPush gedacht?", "Für Creator, Coaches, Selbstständige und kleine Marken, die ihre Social-Media-Kanäle selbst betreuen und dabei Zeit sparen möchten."], ["Welche Plattformen werden unterstützt?", "Instagram, TikTok, YouTube, Facebook und Twitch. Du kannst mehrere Konten verbinden und alles in einer Oberfläche verwalten."], ["Wie funktioniert die Konkurrenzanalyse?", "DeinPush wertet öffentliche Beiträge aus deiner Nische aus und zeigt dir, welche Themen, Formate und Uhrzeiten gerade gut funktionieren."], ["Was macht die KI genau?", "Sie schlägt Ideen vor und erstellt Entwürfe für Texte, Captions, Hashtags und Diashows. Du prüfst die Entwürfe und entscheidest, was veröffentlicht wird."], ["Kann ich Beiträge im Voraus planen?", "Ja. Du legst Beiträge in der Warteschlange an, wählst Datum und Uhrzeit, und sie werden zum geplanten Zeitpunkt veröffentlicht."], ["Wie verbinde ich mein Konto?", "Über die offizielle Schnittstelle der jeweiligen Plattform. Die Anmeldung erfolgt direkt bei der Plattform, du kannst die Verbindung jederzeit wieder trennen."], ["Veröffentlicht DeinPush etwas ohne meine Zustimmung?", "Nein. Es wird nur veröffentlicht, was du selbst geplant oder freigegeben hast."]];

export default {
  ...base,
  key: 'deinpush',
  name: N,
  title: 'DeinPush | KI-Plattform für Creator – Vorschau',
  logo: { src: 'deinpush-logo.svg', w: 175, h: 40 },
  tileIcons: { instagram: 'instagram-a.svg', tiktok: 'tiktok-a.svg', facebook: 'facebook-a.svg', youtube: 'youtube-a.svg', twitch: 'twitch-a.svg' },
  nav: [['Funktionen', '#fl-warum'], ['So funktioniert’s', '#fl-ablauf'], ['Erfahrungen', '#fl-stimmen'], ['FAQ', '#fl-fragen']],
  header: { contact: 'Kontakt', cta: 'Konto erstellen' },
  hero: { ...base.hero, h1a: 'Dein KI-Arbeitsplatz für', h1b: 'Content, Planung und Analyse', checks: FEATURES, trustHtml: '<span class="lvs"><i></i>Aktiv in über 50 Ländern</span><i class="tdv"></i><span class="tst"><svg viewBox="0 0 24 24"><path d="m12 2 3 6.5 7 .7-5.3 4.7 1.6 7L12 17.3 5.7 20.9l1.6-7L2 9.2l7-.7z"/></svg><svg viewBox="0 0 24 24"><path d="m12 2 3 6.5 7 .7-5.3 4.7 1.6 7L12 17.3 5.7 20.9l1.6-7L2 9.2l7-.7z"/></svg><svg viewBox="0 0 24 24"><path d="m12 2 3 6.5 7 .7-5.3 4.7 1.6 7L12 17.3 5.7 20.9l1.6-7L2 9.2l7-.7z"/></svg><svg viewBox="0 0 24 24"><path d="m12 2 3 6.5 7 .7-5.3 4.7 1.6 7L12 17.3 5.7 20.9l1.6-7L2 9.2l7-.7z"/></svg><svg viewBox="0 0 24 24"><path d="m12 2 3 6.5 7 .7-5.3 4.7 1.6 7L12 17.3 5.7 20.9l1.6-7L2 9.2l7-.7z"/></svg></span><b class="tsc">4,9</b><i class="tdv"></i><span class="tav s"><img src="people/lena.webp" alt=""><img src="people/jonas.webp" alt=""><img src="people/sophie.webp" alt=""><img src="people/luca.webp" alt=""><img src="people/anna.webp" alt=""></span><span class="tcr">25.000+ Creator</span>',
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
  textCards: {"pill": "So hilft dir DeinPush", "h2": "Drei Dinge, die die KI <span class=\"hl\">für dich übernimmt</span>", "cards": [["<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2\"/><circle cx=\"11.5\" cy=\"11.5\" r=\"3.5\"/><path d=\"m14 14 2.5 2.5\"/></svg>", "Nische verstehen", "DeinPush durchleuchtet deine Nische und zeigt dir, welche Beiträge bei der Konkurrenz gerade gut ankommen."], ["<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 3c.5 4 2 5.5 6 6-4 .5-5.5 2-6 6-.5-4-2-5.5-6-6 4-.5 5.5-2 6-6z\"/><path d=\"M19 15v4M17 17h4\"/></svg>", "Passende Inhalte", "Unsere KI erkennt, was deine Zielgruppe interessiert, und hilft dir, genau dazu passende Inhalte zu erstellen."], ["<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 20h16M7 16v-5M11 16V8M15 16v-3M19 16V6\"/></svg>", "Zahlen im Blick", "Du planst deine Woche, behältst deine Zahlen im Blick und siehst, was wirklich wirkt."]]},
  steps,
  why: { ...base.why, small: '', topBtn: 'Konto erstellen' },
  faq,
  reviews: { ...base.reviews, sum: '', source: null, noStarIcon: true, lead: 'So erleben Creator ihren Alltag mit DeinPush: mehr Struktur, regelmäßigere Posts und neue Kooperationen.<br>Jeder Weg ist anders, denn wie schnell du wächst, hängt von deiner Nische und deinem Einsatz ab.', h2: 'Wie Creator mit <span class="hl">DeinPush</span> arbeiten', tags: ['Konkurrenzanalyse', 'Konkurrenzanalyse', 'Planung', 'KI-Content', 'Auswertungen', 'Alles an einem Ort'] },
  final: { ...base.final, frame: true, noIcon: true, plain: true, dotCls: 'm3', dotW: 250, dotH: 72, dotIcons: ["<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1\"/><path d=\"M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1\"/></svg>", "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 3c.5 4 2 5.5 6 6-4 .5-5.5 2-6 6-.5-4-2-5.5-6-6 4-.5 5.5-2 6-6z\"/></svg>", "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"4\" y=\"5\" width=\"16\" height=\"15\" rx=\"3\"/><path d=\"M8 3v4M16 3v4M4 10h16\"/></svg>", "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 20h16M7 16v-5M11 16V8M15 16v-3M19 16V6\"/></svg>"], dots: [['Woche 1', 'Start', 'Konto verbunden'], ['Woche 2', 'Ideen', 'erste KI-Entwürfe'], ['Woche 4', 'Plan', 'Posts eingeplant'], ['Woche 8', 'Überblick', 'Auswertung, was wirkt', true]], h2: 'Mach aus Ideen<br><em>fertige Posts</em>', sub: 'Analysiere, erstelle und plane deine Inhalte an einem Ort.', cta: 'Konto erstellen', checks: FEATURES },
  footer: { ...base.footer, liveLegal: '', payImg: '', only: 'f1', ctaTitle: '', social: [], trust: ['DSGVO-konform', 'SOC 2 Typ II', 'Zahlungen nach PCI DSS', '256-Bit-Verschlüsselung'], locale2: [['lang', '🇩🇪 Deutsch'], ['cur', '€ EUR']], localeInBrand: true, legalOutside: true,
    tagline: `${N} ist dein KI-Arbeitsplatz für Social Media: Konkurrenzanalyse, KI-Content, Planung und Auswertung an einem Ort.`,
    cols: {
      Produkt: ['Konkurrenzanalyse', 'KI-Content', 'Planung', 'Auswertungen'],
      Ressourcen: ['So funktioniert’s', 'FAQ', 'Blog', 'Hilfe-Center'],
      Unternehmen: ['Über uns', 'Kontakt', 'Preise'],
      Rechtliches: ['Impressum', 'Datenschutz', 'AGB', 'Widerrufsbelehrung', 'Cookie-Einstellungen', 'Verträge hier kündigen'],
    },
    legal: `${N} ist eine Software für Social-Media-Analyse, KI-gestützte Content-Erstellung und Beitragsplanung. Meta, Google, Facebook, Instagram, TikTok, YouTube, Twitch und deren Tochterunternehmen sind weder mit ${N} verbunden noch unterstützen oder sponsern sie ${N}. Alle Logos, Marken und Markennamen gehören ihren jeweiligen Inhabern.` },
  sections: ['heroTiles', 'textCards', 'steps', 'why', 'reviews', 'faq', 'final'],
};
