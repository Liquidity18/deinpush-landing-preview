import { de, xbar } from './de.mjs';

const N = 'DeinPush';
const base = de(N);

export default {
  ...base,
  key: 'deinpush',
  name: N,
  title: 'DeinPush | KI-Plattform für Creator – Vorschau',
  logo: { src: 'deinpush-logo.svg', w: 175, h: 40 },
  announce: { html: xbar({ code: 'XMAS20' }), countdownEnd: '2026-12-26T23:59:59+01:00' },
  rating: { ...base.rating, score: '4,8', label: 'aus 873 Bewertungen' },
  final: { ...base.final, frame: true, h2: 'Mach aus Posten<br><em>echtes Wachstum</em>', sub: 'Starte heute und behalte deine Reichweite im Griff.', checks: base.hero?.checks || ['Start in 2 Minuten', 'Ohne Passwort', '30-Tage-Garantie'] },
  reviews: { ...base.reviews, sum: 'Shopbewertung: <b>4,8</b> von 5 aus <b>873 Bewertungen</b>.', source: 'TrustShop' },
};
