// Erzeugt die Landingpages aus der gemeinsamen Struktur.
// Aufruf: node build/build.mjs [marke …]   (ohne Argument: alle Marken)
import { writeFileSync, mkdirSync } from 'node:fs';
import { render } from './template.mjs';
import deinpush from './brands/deinpush.mjs';
import followerwave from './brands/followerwave.mjs';

const v = Date.now().toString(36);
const out = [
  [deinpush, 'index.html', ''],
  [followerwave, 'followerwave/index.html', '../'],
  // später: [getmorefame, 'getmorefame/index.html', '../'],
];
const only = process.argv.slice(2);
for (const [brand, file, root] of out.filter(([b]) => !only.length || only.includes(b.key))) {
  if (file.includes('/')) mkdirSync(file.split('/')[0], { recursive: true });
  if (brand.reviews?.placeholder) console.warn(`ACHTUNG ${brand.name}: Bewertungen sind Platzhalter – vor Live durch echte TrustShop-Bewertungen ersetzen.`);
  writeFileSync(file, render({ ...brand, root, v }));
  console.log('geschrieben:', file);
}
