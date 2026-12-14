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
faq.items = faq.items.map(([q, a]) => {
  if (q.startsWith('Ist mein Konto')) return [q, 'Ja. Die Verbindung läuft über offiziell freigegebene Schnittstellen der Plattformen und du behältst jederzeit die volle Kontrolle über dein Konto.'];
  if (q.startsWith(`Ist ${N} ein`)) return [q, `Ja. ${N} ist eine Software für Konkurrenzanalyse, KI-Content, Planung und Auswertung. Deine Inhalte erstellst und veröffentlichst du selbst, die KI unterstützt dich dabei.`];
  if (q.startsWith('Wie funktioniert die Rückerstattung')) return ['Wie kann ich mein Abo kündigen?', 'Kündigung und Erstattung sind in unseren AGB geregelt. Bei Fragen hilft dir unser Support gerne weiter.'];
  return [q, a];
});

export default {
  ...base,
  key: 'deinpush',
  name: N,
  title: 'DeinPush | KI-Plattform für Creator – Vorschau',
  logo: { src: 'deinpush-logo.svg', w: 175, h: 40 },
  tileIcons: { instagram: 'instagram-a.svg', tiktok: 'tiktok-a.svg', facebook: 'facebook-a.svg', youtube: 'youtube-a.svg', twitch: 'twitch-a.svg' },
  nav: [['Funktionen', '#fl-warum'], ['So funktioniert’s', '#fl-ablauf'], ['Erfahrungen', '#fl-stimmen'], ['FAQ', '#fl-fragen']],
  header: { contact: 'Kontakt', cta: 'Konto erstellen' },
  hero: { ...base.hero, h1a: 'Dein KI-Arbeitsplatz für', h1b: 'Content, Planung und Analyse', checks: FEATURES,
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
  steps,
  why: { ...base.why, small: '' },
  faq,
  reviews: { ...base.reviews, sum: '', source: null },
  final: { ...base.final, frame: true, h2: 'Mach aus Posten<br><em>echtes Wachstum</em>', sub: 'Analysiere, erstelle und plane deine Inhalte an einem Ort.', checks: FEATURES },
  footer: { ...base.footer, liveLegal: '', payImg: '',
    f6Title: 'Probier <span class="hl">DeinPush</span> mit deinem Profil aus', f6Text: 'Verbinde dein Konto und sieh in wenigen Minuten, was in deiner Nische funktioniert.',
    ctaTitle: 'Bereit für deinen KI-Arbeitsplatz?', ctaSub: FEATURES.join(' · '),
    legal: `${N} ist eine Software für Social-Media-Analyse, KI-gestützte Content-Erstellung und Beitragsplanung. Meta, Google, Facebook, Instagram, TikTok, YouTube, Twitch und deren Tochterunternehmen sind weder mit ${N} verbunden noch unterstützen oder sponsern sie ${N}. Alle Logos, Marken und Markennamen gehören ihren jeweiligen Inhabern.` },
  sections: ['heroTiles', 'text', 'steps', 'why', 'reviews', 'faq', 'final'],
};
