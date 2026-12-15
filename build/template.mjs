// Gemeinsame Struktur für alle Marken-Landingpages (DeinPush, FollowerWave, GetMoreFame).
// Inhalt + Design kommen aus build/brands/<marke>.mjs, das Aussehen aus themes/<marke>.css.
// Reihenfolge/Auswahl der Sektionen pro Marke: brand.sections (für spätere A/B-Anpassungen).

const ic = {
  q: '<svg width="16" height="16" viewBox="0 0 12 12" fill="none"><path d="M8.5 1.21497H3.5C2 1.21497 1 2.21497 1 3.71497V6.71497C1 8.21497 2 9.21497 3.5 9.21497V10.28C3.5 10.68 3.945 10.92 4.275 10.695L6.5 9.21497H8.5C10 9.21497 11 8.21497 11 6.71497V3.71497C11 2.21497 10 1.21497 8.5 1.21497ZM6 7.29997C5.79 7.29997 5.625 7.12997 5.625 6.92497C5.625 6.71997 5.79 6.54997 6 6.54997C6.21 6.54997 6.375 6.71997 6.375 6.92497C6.375 7.12997 6.21 7.29997 6 7.29997ZM6.63 5.22497C6.435 5.35497 6.375 5.43997 6.375 5.57997V5.68497C6.375 5.88997 6.205 6.05997 6 6.05997C5.795 6.05997 5.625 5.88997 5.625 5.68497V5.57997C5.625 4.99997 6.05 4.71497 6.21 4.60497C6.395 4.47997 6.455 4.39497 6.455 4.26497C6.455 4.01497 6.25 3.80997 6 3.80997C5.75 3.80997 5.545 4.01497 5.545 4.26497C5.545 4.46997 5.375 4.63997 5.17 4.63997C4.965 4.63997 4.795 4.46997 4.795 4.26497C4.795 3.59997 5.335 3.05997 6 3.05997C6.665 3.05997 7.205 3.59997 7.205 4.26497C7.205 4.83497 6.785 5.11997 6.63 5.22497Z" fill="currentColor"/></svg>',
  spark: '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2c.6 5 2.6 7.4 8 8-5.4.6-7.4 3-8 8-.6-5-2.6-7.4-8-8 5.4-.6 7.4-3 8-8z"/></svg>',
  arrow: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="m9 6 6 6-6 6"/></svg>',
  arrowR: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
  check: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="m5 12 5 5 9-10"/></svg>',
  bolt: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
  globe: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/></svg>',
  heart: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><path d="M12 21s-7.5-4.6-9.5-9.2C1 8.3 3.3 5 6.8 5c2 0 3.5 1.1 4.2 2.5h2C13.7 6.1 15.2 5 17.2 5c3.5 0 5.8 3.3 4.3 6.8C19.5 16.4 12 21 12 21z"/></svg>',
  list: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m3 7 2 2 4-4M3 17l2 2 4-4M13 7h8M13 17h8"/></svg>',
  stepCheck: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>',
  medal: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 8 5-3 5 3-1.5-8"/></svg>',
  chat: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12z"/><path d="M12 15s-3-1.8-3-3.8A1.7 1.7 0 0 1 12 10a1.7 1.7 0 0 1 3 1.2c0 2-3 3.8-3 3.8z"/></svg>',
  qOld: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17.5h.01"/></svg>',
  mail: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
  user: '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>',
  lock: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
  play: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9 5 3-5 3z"/></svg>',
  heart2: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20s-7-4.3-8.8-8.6C2 8.2 4.2 5 7.5 5c1.8 0 3.3 1 4.5 2.5C13.2 6 14.7 5 16.5 5 19.8 5 22 8.2 20.8 11.4 19 15.7 12 20 12 20z"/></svg>',
  shield: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/></svg>',
  card: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18"/></svg>',
  lock16: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
};
const secIcon = [ic.shield, ic.shield, ic.card, ic.lock16];
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');


const ARR = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
function fcols(b, u, names) {
  const F = b.footer.cols;
  return names.map((n) => `<div class="fc"><h4>${n}</h4>${F[n].map((x) => Array.isArray(x) ? `<a href="#"><img src="${u(x[0])}" alt="">${x[1]}</a>` : (x && x.href) ? `<a href="${x.href}"${/^https?:/.test(x.href) ? ' target="_blank" rel="noopener"' : ''}>${x.t}</a>` : `<a href="#">${x}</a>`).join('')}</div>`).join('');
}
function soc(b, u) {
  if (!b.footer.social?.length) return '';
  return `<div class="soc">${b.footer.social.map(([f, n]) => `<a href="#" aria-label="${n}"><img src="${u(f)}" alt=""></a>`).join('')}</div>`;
}
const SHD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>';
const CHV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>';
export function footLoc(f, down) {
  return f.locale2 ? `<div class="loc">${f.locale2.map(([k, v]) => `<div class="dd${down ? ' dn' : ''}"><button type="button" class="ddb" data-k="${k}"><span>${v}</span>${CHV}</button></div>`).join('')}</div>` : '';
}
export function footTrust(f) {
  const t = f.trust ? `<span class="trs">${f.trust.map((x) => `<span>${SHD}${x}</span>`).join('')}</span>` : '';
  return t + (f.localeInBrand ? '' : footLoc(f));
}
function footerF1(b, u) {
  const f = b.footer;
  return `<footer class="f1" data-ft="f1">${f.ctaTitle ? `<div class="ctab"><div><b>${f.ctaTitle}</b><span>${f.ctaSub}</span></div><a class="btn white" href="${b.ctaHref || '#start'}">${f.btn1} ${ARR}</a></div>` : ''}
<div class="main"><div class="brand"><a class="lgl" href="#top" aria-label="${b.name} – nach oben"><img class="lg" src="${u(b.logo.src)}" alt="${b.name}"></a><p>${f.tagline}</p>${f.localeInBrand ? footLoc(f, true) : ''}${soc(b, u)}</div>${fcols(b, u, Object.keys(f.cols))}</div>
<div class="bot"><span>${f.copy}</span>${footTrust(f)}${f.payImg ? `<img class="pay" src="${f.payImg}" alt="${f.payAlt}">` : ''}</div>${f.legalOutside ? '' : `<p class="legal">${f.legal}</p>`}</footer>${f.legalOutside ? `<p class="legal-out">${f.legal}</p>` : ''}`;
}
function footerF6(b, u) {
  const f = b.footer;
  return `<footer class="f6" data-ft="f6"><div class="main"><div class="l"><h3>${f.f6Title}</h3><p>${f.f6Text}</p><div class="btns"><a class="btn" href="${b.ctaHref || '#start'}">${f.btn1}</a><a class="btn ghost" href="#fl-stimmen">${f.btn2}</a></div>${b.rating.score ? `<span class="ts"><img class="s" src="${u('stars-5.svg')}" alt="">${b.rating.score} · ${b.rating.label.replace(/^aus /, '')}</span>` : ''}</div><div class="r">${fcols(b, u, Object.keys(f.cols))}</div></div>
<div class="bot"><a class="lgl" href="#top" aria-label="${b.name} – nach oben"><img class="lg" src="${u(b.logo.src)}" alt="${b.name}"></a><span>${f.copy}</span>${soc(b, u)}</div><p class="legal">${f.legal}</p></footer>`;
}

function footerF0(b, u) {
  const D = 'https://dein-push.de/img/';
  const cat = [['Pakete', ['Social Media Pakete', 'Instagram Pakete', 'TikTok Pakete']], ['Auto-Likes', ['Instagram Auto-Likes']], ['Instagram', ['Follower', 'Likes', 'Views', 'Kommentare']], ['TikTok', ['Follower', 'Likes', 'Views', 'Kommentare']], ['YouTube', ['Abonnenten', 'Likes', 'Views']], ['Twitch', ['Follower', 'Live-Zuschauer']], ['Facebook', ['Follower', 'Likes']]];
  const chev = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>';
  return `<footer class="f0" data-ft="f0"><div class="cards">
 <div class="box b1"><div class="brand"><a class="lgl" href="#top" aria-label="${b.name} – nach oben"><img class="lg" src="${u(b.logo.src)}" alt="${b.name}"></a><img class="rt" src="${D}wp/2025/04/Frame-2121315733.webp" alt="4,8"><div class="rtt">873 Bewertungen <i></i> Hervorragend</div><img class="vf" src="${D}brands/de/element.webp" alt="Verifiziertes Unternehmen"><img class="pe" src="${D}wp/2024/03/7bf7c3fc820960be8c2045d1e884f296.webp" alt="Proven Expert"><p>Folge uns auf Social Media!</p><div class="so"><a href="#" aria-label="Instagram"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a><a href="#" aria-label="Facebook"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M14 9h3V5h-3c-2.2 0-4 1.8-4 4v2H8v4h2v7h4v-7h3l1-4h-4V9.5c0-.3.2-.5.5-.5z"/></svg></a></div><img class="ihk" src="${D}wp/2025/04/IHK-Ausbildung-Nuernberg-2.jpg-1.webp" alt="Wir bilden aus 2024"></div>
  <div class="inf"><h4>Informationen</h4>${['Kontakt', 'FAQ', 'Blog', 'AGB', 'Impressum', 'Datenschutzerklärung', 'Widerrufsbelehrung', 'Vertrag widerrufen'].map((x) => `<a href="#">${x}</a>`).join('')}</div></div>
 <div class="box b2"><h4>Kategorien</h4>${cat.map(([t, l]) => `<details><summary>${t}${chev}</summary><div>${l.map((x) => `<a href="#">${t === 'Pakete' || t === 'Auto-Likes' ? x : t + ' ' + x}</a>`).join('')}</div></details>`).join('')}</div>
 <div class="box b3"><h4>Kontaktiere uns</h4><span class="mi"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M3 6.5A2.5 2.5 0 0 1 5.5 4h13A2.5 2.5 0 0 1 21 6.5v.3l-9 5.6-9-5.6z"/><path d="M3 9.2V17.5A2.5 2.5 0 0 0 5.5 20h13a2.5 2.5 0 0 0 2.5-2.5V9.2l-9 5.6z"/></svg></span>
  <p>E-Mail- &amp; Live-Chat-Support<br>Täglich: 9:00 Uhr - 23:00 Uhr</p><p>Telefonsupport: <a href="#">0441 / 21218585</a><br>Mo.-Fr.: 9:00 Uhr - 18:00 Uhr</p><p>E-Mail: <a href="#">support@dein-push.de</a></p><a class="wa" href="#"><img src="${D}brands/de/footer-whatsapp.webp" alt="WhatsApp Support – Jetzt chatten"></a></div>
</div>
<div class="bar"><span>© 2026 deinpush. Alle Rechte vorbehalten.</span><img src="${D}brands/de/payments.png" alt="PayPal, Klarna, Visa, Mastercard, American Express, Apple Pay, Google Pay und Revolut"></div>
<p class="vat">Alle Preise verstehen sich inklusive der gesetzlichen Mehrwertsteuer.</p>
<p class="lt">${b.footer.liveLegal || b.footer.legal}</p></footer>`;
}


export const CF_AREA = 'M74.5 467H67.5V526H1388V97L1333.5 126.5L1288.5 160L1252.5 163.5L1215 183.5L1178.5 160L1141 173L1104 169.5L1063 202.5L1029 242L958 302L918.5 305.5L882 303L810 336L773 331.5L736.5 341.5L698.5 331.5L625 354L552.5 349.5L479 382L436.5 371.5L367.5 364.5L292.5 392.5L258 424H220L183.5 418L148 425L109.5 439.5L74.5 467Z';
export const CF_DOTS = [[184,418],[369,364],[1104,170],[1288,158]];
export function cfDots(list, cls = '', W = 170, H = 110, icons = []) {
  if (!list) return '';
  return list.map(([a, bb, c, hot], i) => { const [x, y] = CF_DOTS[i]; const up = i < 2 || i === 3; const c0 = x - W / 2; const fx = Math.max(116, Math.min(c0, 1340 - W)); const al = fx > c0 ? ' l' : fx < c0 ? ' r' : '';
    return `<foreignObject class="cf-an" x="${fx}" y="${up ? y - H - 18 : y + 18}" width="${W}" height="${H}"><div xmlns="http://www.w3.org/1999/xhtml" class="an ${up ? 'up' : 'dn'}${al}"><div class="mil ${cls}${hot ? ' hot' : ''}" style="--p:${(i + 1) * 25}%">${icons[i] ? `<em class="mi">${icons[i]}</em>` : ''}<i class="mn">${i + 1}</i><div class="mt"><small>${a}</small><b>${bb}</b><span>${c}</span></div><u class="mp"><s></s></u></div></div></foreignObject>`; }).join('');
}
export function cfFrame(f, annot = '', b = {}) {
  const lines = CF_DOTS.map(([x]) => `<line x1="${x}" y1="44" x2="${x}" y2="520" stroke="url(#cfg)" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="2 6" opacity=".2"/>`).join('');
  const dots = CF_DOTS.map(([x, y], i) => f.dotStyle === 'rings' ? (i === CF_DOTS.length - 1
    ? `<circle cx="${x}" cy="${y}" r="18" fill="#0176FB" fill-opacity=".18"/><circle cx="${x}" cy="${y}" r="9" fill="#0176FB" stroke="#fff" stroke-width="3"/>`
    : `<circle cx="${x}" cy="${y}" r="18" fill="none" stroke="#fff" stroke-opacity=".08"/><circle cx="${x}" cy="${y}" r="12" fill="none" stroke="#fff" stroke-opacity=".18"/><circle cx="${x}" cy="${y}" r="5.5" fill="#fff"/>`)
    : `<circle class="dg" cx="${x}" cy="${y}" r="12"/><circle class="dt" cx="${x}" cy="${y}" r="6"/>`).join('');
  const ck = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>';
  return `<div class="cf"><svg class="cf-bg" viewBox="68 44 1320 476" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="cfg" x1="0" y1="44" x2="0" y2="520" gradientUnits="userSpaceOnUse"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".15" stop-color="#fff"/><stop offset=".85" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="cfa" x1="0" y1="97" x2="0" y2="526" gradientUnits="userSpaceOnUse"><stop stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>${lines}<path d="${CF_AREA}" fill="url(#cfa)" fill-opacity=".1" stroke="#fff" stroke-opacity=".18" stroke-width="1.5"/>${dots}${annot}</svg>
<div class="cf-in">${f.noIcon ? '' : '<span class="cf-ic"><i></i><i></i><i></i><img src="cta-icon.svg" alt=""></span>'}<h2>${f.h2}</h2><p>${f.sub}</p><div class="cf-act"><a class="cf-btn" href="${b.ctaHref || '#start'}">${f.cta} <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 5 7 7-7 7"/></svg></a>${b.ctaNote ? `<ul class="cta-note">${b.ctaNote.split(' · ').map(t => `<li>${ck}${t}</li>`).join('')}</ul>` : ''}<ul class="cf-ck${f.plain ? ' plain' : ' chk'}">${(f.checks||[]).map(c => `<li>${f.plain ? '' : ck}${c}</li>`).join('')}</ul></div></div></div>`;
}

export function render(b) {
  const R = b.root;
  const u = (x) => (/^https?:/.test(x) ? x : R + x); // '' oder '../'
  const S = b.steps.items;
  const sections = {
    rawS1: () => b.rawS1 || '',
    rawS4: () => b.rawS4 || '',
    hero: () => `
<!-- HERO -->
<section class="hero" id="start">
 <div class="bgi"></div><div class="fade"></div>${b.hero.decor || ''}
 <div class="in">
  <span class="pill eyebrow">${ic.spark}${b.hero.eyebrow}</span>
  <h1>${b.hero.h1a} <span class="rot" id="rot"><span>${b.platforms.rotate[0]}</span></span><br>${b.hero.h1b}</h1>
  ${b.hero.sub ? `<p class="hsub">${b.hero.sub}</p>` : ''}
  <a class="btn cta" href="#plattform"><span>${b.hero.cta}</span>${ic.arrow}</a>
  <div class="checks">${b.hero.checks.map((c) => `<span>${ic.check}${c}</span>`).join('')}</div>

  <div class="pcard" id="plattform">
   <div class="tabs" id="plats" role="tablist"></div>
   <div class="pbody">
    <div class="l">
     <span class="pill">${ic.bolt}${b.plat.pill}</span>
     <h3>${b.plat.h3}</h3>
     <p>${b.plat.p}</p>
     <a class="btn" id="platBtn" href="#fl-ablauf"><img id="platBtnIc" src="${R}instagram.svg" alt="" width="19" height="19" style="filter:brightness(0) invert(1)"><span id="platBtnTx"></span></a>
    </div>
    <div class="r">
     <div class="live"><span class="ic">${ic.globe}</span><div><small>${b.plat.liveTag}</small><div>${b.plat.live}</div></div></div>
     <svg class="globe" id="globe" viewBox="0 0 340 340" aria-hidden="true"></svg>
    </div>
   </div>
   <div class="ptrust">
    ${b.rating.score ? `<span class="rating"><b style="font-weight:900">${b.rating.score}</b><span class="stars" id="stars5"></span><span style="color:var(--muted)">${b.rating.label}</span></span>
    <span class="vsep"></span>` : ''}
    <span class="avs"><span>${b.rating.people}</span><span class="avrow" id="heroAv"></span></span>
   </div>
  </div>
 </div>
</section>`,
    heroTiles: () => `
<!-- HERO (Plattform-Kacheln) -->
<section class="hero hero-tiles" id="start">
 <div class="bgi"></div><div class="fade"></div>
 <div class="in">
  <span class="pill eyebrow">${ic.spark}${b.hero.eyebrow}</span>
  <h1>${b.hero.h1a} <span class="rot" id="rot"><span>${b.platforms.rotate[0]}</span></span><br>${b.hero.h1b}</h1>
  <p class="hsub">${b.hero.tilesSub}</p>
  <div class="ptiles" id="plattform">
${b.platforms.tabs.map((p) => `   <a class="ptile" data-p="${b.platforms.files[p]}" data-destination="${b.platforms.files[p]}" href="${b.tileHref ? b.tileHref.replace('{p}', b.platforms.files[p]) : '#fl-ablauf'}"><img src="${b.tileIcons?.[b.platforms.files[p]] || `https://dein-push.de/img/adhero/tab-${b.platforms.files[p]}.svg`}" alt="" width="52" height="52"><b>${p}</b><span>${b.hero.tileCta} ${ic.arrow}</span></a>`).join('\n')}
  </div>
  <div class="checks">${b.hero.checks.map((c) => `<span>${ic.check}${c}</span>`).join('')}</div>
  ${b.hero.trustHtml ? `<div class="ptrust2">${b.hero.trustHtml}</div>` : `  <div class="ptrust">
   ${b.rating.score ? `<span class="rating"><b style="font-weight:900">${b.rating.score}</b><span class="stars" id="stars5"></span><span style="color:var(--muted)">${b.rating.label}</span></span>
   <span class="vsep"></span>` : ''}
   <span class="avs"><span class="avrow" id="heroAv"></span><span>${b.rating.people}</span></span>
  </div>`}
 </div>
</section>`,
    logos: () => `
<!-- LOGOS -->
<section class="logos">
 <div class="wrap"><h2>${b.logos.h2}</h2></div>
 <div class="marq"><div class="tr" id="logoTrack"></div></div>
</section>`,
    text: () => `
<!-- TEXT -->
<section class="tx soft">
 <div class="wrap">
  <div class="box" id="txBox">
${b.text.lines.map((t) => `   <p data-t="${esc(t)}"></p>`).join('\n')}
  </div>
  <div class="loved">${ic.heart}${b.text.loved}</div>
 </div>
 <div class="chips"><div class="tr" id="chipTrack"></div></div>
</section>`,
    steps: () => `
<!-- ABLAUF -->
<section class="sec" id="fl-ablauf">
 <div class="wrap">
  <div class="steps-head">
   <span class="pill">${ic.list}${b.steps.pill}</span>
   <h2>${b.steps.h2}</h2>
   <p class="lead">${b.steps.lead}</p>
  </div>
  ${b.steps.icons ? `<div class="sc">
${S.map((s, k) => `   <div class="sc-row reveal">
    <div class="mock" aria-hidden="true"><div class="art"><div class="ui">${s.m && s.m.html ? s.m.html : mock(k, s.m, R)}</div></div></div>
    <div class="sc-tx"><span class="sc-ic">${b.steps.icons[k]}</span><span class="sn-lb">${b.steps.label} 0${k + 1} <em>/ 0${S.length}</em></span><h3>${s.h3}</h3><p>${s.p}</p></div>
   </div>`).join('\n')}
  </div>` : `<div class="steps">
${S.map((s, k) => `   <div class="step reveal">
    <div class="txt"><span class="num">${ic.stepCheck}${b.steps.label} 0${k + 1}</span><h3>${s.h3}</h3><p>${s.p}</p></div>
    <div class="mock" aria-hidden="true"><div class="art"><div class="ui">${s.m && s.m.html ? s.m.html : mock(k, s.m, R)}</div></div></div>
   </div>`).join('\n')}
  </div>`}
 </div>
</section>`,
    why: () => `
<!-- WARUM -->
<section class="sec why soft center" id="fl-warum">
 <div class="bgimg"></div>
 <div class="wrap" style="position:relative">
  <div style="max-width:760px;margin:0 auto">
   <span class="pill">${ic.medal}${b.why.pill}</span>
   <h2>${b.why.h2}</h2>
   <p class="lead">${b.why.lead}</p>
   ${b.why.topBtn ? `<a class="cf-btn why-btn" href="${b.ctaHref || '#start'}">${b.why.topBtn} <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 5 7 7-7 7"/></svg></a>${b.ctaNote ? `<ul class="cta-note why-note">${b.ctaNote.split(' · ').map(t => `<li>${'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>'}${t}</li>`).join('')}</ul>` : ''}` : ''}
  </div>
  <div class="grid" id="whyGrid"></div>
  ${b.why.topBtn ? '' : `<div class="cta-line"><a class="btn" href="${b.ctaHref || '#start'}">${b.why.cta}</a><small>${b.why.small}</small></div>`}
 </div>
</section>`,
    reviews: () => `
<!-- STIMMEN -->
<section class="sec wall" id="fl-stimmen">
 <div class="wrap center">
  <span class="pill">${b.reviews.noStarIcon ? '' : `<img src="${R}star-pill.svg" width="16" height="16" alt="">`}${b.reviews.pill}</span>
  <h2>${b.reviews.h2}</h2>
  ${b.reviews.lead ? `<p class="lead">${b.reviews.lead}</p>` : ''}
  <div class="wallgrid" id="wall"></div>
  ${b.reviews.sum ? `<div class="wallsum">${b.reviews.sum}</div>` : ''}
  ${b.reviews.source ? `<div class="tsl"><img src="${R}trustshop-icon.svg" width="22" height="22" alt="">${b.reviews.source}</div>` : ''}
  ${b.reviews.disc ? `<div class="disc">${b.reviews.disc}</div>` : ''}
 </div>
</section>`,
    textCards: () => `
<!-- TEXT als 3 Karten -->
<section class="sec tcards" id="fl-was">
 <div class="wrap">
  <div class="tch"><span class="pill">${b.textCards.pill}</span><h2>${b.textCards.h2}</h2></div>
  <div class="tcg">${b.textCards.cards.map(([icn, h, p]) => `<div class="tcc"><span class="tci">${icn}</span><h3>${h}</h3><p>${p}</p></div>`).join('')}</div>
 </div>
</section>`,
    faq: () => b.faq.layout === 'side' ? `
<!-- FAQ (Titel links, Fragen rechts) -->
<section class="faq faq-side" id="fl-fragen">
 <div class="faqbg"></div>
 <div class="wrap fs">
  <div class="fsl"><span class="pill">${ic.q}FAQ</span><h2>${b.faq.h2}</h2><p>${b.faq.side}</p><a class="fslk" href="#fl-fuss">${b.faq.sideLink} →</a></div>
  <div class="cols one" id="faqCols" data-one="1"></div>
 </div>
</section>` : `
<!-- FAQ -->
<section class="faq center" id="fl-fragen">
 <div class="faqbg"></div>
 <div class="wrap" style="position:relative">
  <span class="pill">${ic.q}FAQ</span>
  <h2>${b.faq.h2}</h2>
  <div class="cols" id="faqCols" style="text-align:left"></div>
  ${b.faq.more ? `<p class="faqmore">${b.faq.more}</p>` : ""}
 </div>
</section>`,
    final: () => b.final.frame ? `
<!-- CTA -->
<section class="final2" id="jetzt"><div class="wrap">${cfFrame(b.final, cfDots(b.final.dots, b.final.dotCls || '', b.final.dotW || 170, b.final.dotH || 110, b.final.dotIcons || []), b)}</div></section>` : `
<!-- CTA -->
<section class="final">
 <div class="wrap"><div class="box">
  <div class="bgimg"></div>${b.final.decor || ''}
  <h2>${b.final.h2}</h2>
  <a class="btn white" href="${b.ctaHref || '#start'}">${b.final.cta} ${ic.arrowR}</a>
  <small>${b.final.small}</small>
 </div></div>
</section>`,
  };

  const data = {
    root: R,
    img: b.imgBase,
    platforms: b.platforms,
    btnTpl: b.plat.btn,
    avatars: b.rating.avatars,
    logos: b.logos.list,
    chips: b.text.chips,
    targets: S[3].m.rows,
    inter: S[4].m.rows,
    postPics: S[5].m.pics,
    why: b.why.cards,
    wall: b.reviews.items,
    faq: b.faq.items,
    faqClosed: !!b.faq.closed,
    revTags: b.reviews.tags || null,
    faqSplit: !!b.faq.even,
    reviewSource: null, // "Verifiziert von …" pro Karte aus
    starColor: b.rating.starColor || null,
    countdownEnd: b.announce?.countdownEnd || null,
    words: b.text.words || {},
    whyArt: b.why.art || null,
    whyHtml: b.why.html || null, // HTML statt Bild je Karte // z. B. 'followerwave/why-{n}.svg'
  };

  return `<!DOCTYPE html>
<html lang="${b.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>${b.title}</title>
${b.head || ''}
<link rel="stylesheet" href="${R}shared/base.css?v=${b.v}">
<link rel="stylesheet" href="${R}themes/${b.key}.css?v=${b.v}">${(b.extraCss||[]).map((f) => `<link rel="stylesheet" href="${R}themes/${f}?v=${b.v}">`).join('')}
</head>
<body class="brand-${b.key}" id="top">
${b.announce ? b.announce.html : ''}
<header>
 <div class="bar">
  <a class="logo" href="#top"><img src="${u(b.logo.src)}" alt="${b.name}" width="${b.logo.w}" height="${b.logo.h}"></a>
  <nav>
${b.nav.map(([t, h]) => `   <a href="${h}">${t}</a>`).join('\n')}
  </nav>
  <div class="right">
   ${b.header.noContact ? '' : `<a class="kt" href="${b.header.contactHref || '#fl-fuss'}">${ic.mail}${b.header.contact}</a>
   <span class="dv"></span>`}<a class="btn sm${b.header.arrow ? ' hcta' : ''}" href="${b.ctaHref || '#start'}">${b.header.cta}${b.header.arrow ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9.5 6 6 6-6 6"/></svg>' : ''}</a>
  </div>
 </div>
</header>
${b.sections.map((k) => sections[k]()).join('\n')}

${b.footer.html ? `<div class="ftv ftx" id="fl-fuss"><div class="wrap">${b.footer.html.replace('{{LOC}}', footLoc(b.footer, false))}</div></div>` : `<div class="ftv" id="fl-fuss"><div class="wrap">
${b.footer.liveLegal ? footerF0(b, u) : ''}
${b.footer.only === 'f1' ? '' : footerF6(b, u)}
${footerF1(b, u)}
</div></div>`}
${b.footer.only ? '' : `<div class="ftsw" id="ftsw" aria-label="Footer-Variante wählen"><span>Footer</span>${b.footer.liveLegal ? '<button type="button" data-f="f0">Live</button>' : ''}<button type="button" data-f="f6" class="on">F6</button><button type="button" data-f="f1">F1</button></div>`}

<script>
const D=${JSON.stringify(data)};
</script>
<script src="${R}shared/landing.js?v=${b.v}"></script>${(b.extraJs||[]).map((f) => `<script src="${R}themes/${f}?v=${b.v}"></script>`).join('')}
</body>
</html>
`;
}

function mock(k, m, R) {
  if (k === 0) return `
     <h4>${m.title} <img src="${R}instagram-a.svg" width="22" height="22" alt=""></h4>
     <div class="avatar-c">${ic.user}</div>
     <div class="field">${m.field}</div>
     <a class="btn">${m.btn}</a>
     <div class="secure">${ic.lock}${m.secure}</div>
    `;
  if (k === 1) return `
     <h4>${m.title} <small>${m.tag}</small></h4>
     <div class="sub">${m.sub}</div>
${m.rows.map(([h, t, l, c]) => `     <div class="row"><span class="doc">📄</span><div class="f"><b>${h}</b><span>${t}</span></div><div class="k">♥ ${l} · 💬 ${c}</div></div>`).join('\n')}
     <div class="note">${m.note}</div>
    `;
  if (k === 2) return `
     <h4>${m.title} <small>${m.tag}</small></h4>
     <div class="tiles2"><div class="t1">${ic.play}${m.t1}</div><div class="t2">${ic.heart2}${m.t2}</div></div>
     <div class="prog">✨ ${m.prog} <i><b></b></i></div>
     <div class="note">${m.note}</div>
    `;
  if (k === 3) return `
     <h4>${m.title} <small>${m.tag}</small></h4>
     <div id="targetRows" data-sub="${esc(m.sub)}" data-badge="${esc(m.badge)}"></div>
    `;
  if (k === 4) return `
     <h4>${m.title} <span class="badge g">${m.tag}</span></h4>
     <div class="sub">${m.sub}</div>
     <div id="interRows" data-sub="${esc(m.rowSub)}" data-when="${esc(m.when)}"></div>
     <div class="spark"><i style="height:30%"></i><i style="height:38%"></i><i style="height:34%"></i><i style="height:50%"></i><i style="height:58%"></i><i style="height:72%"></i><i style="height:92%"></i></div>
     <div class="note">📈 ${m.note}</div>
    `;
  return `
     <div class="post"><div class="hd"><img id="zaraImg" style="width:36px;height:36px;border-radius:50%;object-fit:cover" alt=""><div style="flex:1"><b class="pname">${m.user}</b><div class="pwhen">${m.when}</div></div><span class="badge">${m.tag}</span></div>
      <p>${m.text}</p>
      <div class="pmore">${m.more}</div></div>
     <div class="follow"><img id="marcusImg" style="width:34px;height:34px;border-radius:50%;object-fit:cover" alt=""><b>${m.follower}</b><a>${m.follow}</a></div>
    `;
}
