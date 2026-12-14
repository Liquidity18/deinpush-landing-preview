// Erzeugt die Landingpages aus der gemeinsamen Struktur.
// Aufruf: node build/build.mjs   (aktuell nur DeinPush → /index.html)
import { writeFileSync, mkdirSync } from 'node:fs';
import { render } from './template.mjs';
import deinpush from './brands/deinpush.mjs';

const v = Date.now().toString(36);
const out = [
  [deinpush, 'index.html', ''],
  // später: [followerwave, 'followerwave/index.html', '../'], [getmorefame, 'getmorefame/index.html', '../'],
];
for (const [brand, file, root] of out) {
  if (file.includes('/')) mkdirSync(file.split('/')[0], { recursive: true });
  if (brand.reviews?.placeholder) console.warn(`ACHTUNG ${brand.name}: Bewertungen sind Platzhalter – vor Live durch echte TrustShop-Bewertungen ersetzen.`);
  writeFileSync(file, render({ ...brand, root, v }));
  console.log('geschrieben:', file);
}
