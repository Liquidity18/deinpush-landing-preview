import { de, xbar } from './de.mjs';

// FollowerWave – gleiche Struktur und Texte wie DeinPush (de.mjs), Design wie follower-wave.de.
const N = 'FollowerWave';
const base = de(N);
const W = 'https://follower-wave.de/img/themes/wave/';

export default {
  ...base,
  key: 'followerwave',
  name: N,
  title: 'FollowerWave | KI-Plattform für Creator – Vorschau',
  logo: { src: W + 'logo.webp', w: 182, h: 18 },
  announce: { html: xbar({ code: 'SCHNEE20' }), countdownEnd: '2026-12-26T23:59:59+01:00' },
  // Sechseck-Icons wie auf den Plattform-Karten von follower-wave.de
  tileIcons: {
    instagram: W + 'icon-instagram.webp',
    tiktok: W + 'icon-tiktok.webp',
    youtube: W + 'icon-youtube.webp',
    twitch: W + 'icon-twitch.webp',
    facebook: W + 'icon-facebook.svg',
  },
  rating: { ...base.rating, score: '4,8', label: 'aus 458 Bewertungen' },
  why: { ...base.why, art: 'followerwave/why-{n}.svg' },
  reviews: { ...base.reviews, sum: 'Shopbewertung: <b>4,8</b> von 5 aus <b>458 Bewertungen</b>.', source: null },
  footer: { ...base.footer, social: [['instagram-a.svg', 'Instagram'], ['facebook-a.svg', 'Facebook']] },
};
