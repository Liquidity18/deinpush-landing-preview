/* Gemeinsames Verhalten aller Marken-Landingpages. Daten kommen aus window.D (pro Marke). */
(function () {
  const $ = (s) => document.querySelector(s);
  const IMG = D.img, R = D.root;
  const pic = (f) => (/^https?:/.test(f) ? f : f.startsWith('people/') ? R + f : IMG + f);
  const P = D.platforms.rotate, PF = D.platforms.files, TABS = D.platforms.tabs;
  const star = '<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z"/></svg>';
  const set = (sel, html) => { const el = $(sel); if (el) el.innerHTML = html; return el; };

  set('#stars5', star.repeat(5));
  set('#heroAv', D.avatars.map((f) => `<img src="${pic(f)}" alt="" loading="lazy">`).join('') + (D.words.you === '' ? '' : `<span class="du">${D.words.you || 'DU?'}</span>`));

  /* wechselndes Wort im Hero */
  const rot = $('#rot');
  if (rot) { let i = 0;
    setInterval(() => { const cur = rot.firstElementChild; cur.classList.add('out'); i = (i + 1) % P.length;
      setTimeout(() => { const s = document.createElement('span'); s.textContent = P[i]; s.className = 'pre'; rot.innerHTML = ''; rot.appendChild(s);
        requestAnimationFrame(() => requestAnimationFrame(() => (s.className = ''))); }, 350); }, 2600); }

  /* Plattform-Tabs */
  const btnTx = (p) => D.btnTpl.replace('{p}', p);
  const plats = set('#plats', TABS.map((p, k) => `<button type="button" role="tab" class="tab${k === 0 ? ' on' : ''}" data-p="${p}"><img src="https://dein-push.de/img/adhero/tab-${PF[p]}.svg" alt="" width="36" height="36"><span>${p}</span></button>`).join(''));
  if (plats) {
    $('#platBtnTx').textContent = btnTx(TABS[0]);
    plats.addEventListener('click', (e) => { const b = e.target.closest('.tab'); if (!b) return;
      document.querySelectorAll('.tab').forEach((x) => x.classList.toggle('on', x === b));
      $('#platBtnTx').textContent = btnTx(b.dataset.p); $('#platBtnIc').src = R + PF[b.dataset.p] + '.svg'; });
  }

  /* Globus */
  const g = $('#globe');
  if (g) { const css = getComputedStyle(document.body);
    const c1 = css.getPropertyValue('--globe-1').trim() || '#3D8BFF', c2 = css.getPropertyValue('--globe-2').trim() || '#0050C8';
    let h = `<defs><radialGradient id="gg" cx="40%" cy="30%"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></radialGradient></defs><circle cx="170" cy="170" r="168" fill="url(#gg)"/>`;
    for (let la = -80; la <= 80; la += 10) { const r = Math.cos(la * Math.PI / 180) * 160, y = 170 - Math.sin(la * Math.PI / 180) * 160, n = Math.max(4, Math.round(r / 7));
      for (let k = 0; k < n; k++) { const a = (k / n) * Math.PI * 2, x = 170 + Math.cos(a) * r, z = Math.sin(a); if (z < 0) continue;
        h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(1 + z * 1.2).toFixed(2)}" fill="#fff" opacity="${(.25 + z * .6).toFixed(2)}"/>`; } }
    [[120, 120], [210, 100], [240, 170], [150, 200], [90, 170]].forEach(([x, y], k) => h += `<circle cx="${x}" cy="${y}" r="5" fill="#fff"><animate attributeName="r" values="4;9;4" dur="2.4s" begin="${k * .5}s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;.3;1" dur="2.4s" begin="${k * .5}s" repeatCount="indefinite"/></circle>`);
    g.innerHTML = h; }

  /* Logos */
  const lh = D.logos.map((l) => `<img src="${IMG}logo_${l}.png" alt="${l}" loading="lazy">`).join(''); set('#logoTrack', lh + lh);

  /* Text, der sich beim Scrollen füllt */
  const ICO = { scan: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"><path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2"/><circle cx="11" cy="11" r="3"/><path d="m15 15-1.8-1.8"/></svg>',
    spark: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M10 4c.6 3.6 2.1 5.1 5.7 5.7-3.6.6-5.1 2.1-5.7 5.7-.6-3.6-2.1-5.1-5.7-5.7C7.9 9.1 9.4 7.6 10 4z"/><path d="M18 3v4M16 5h4"/><circle cx="5.5" cy="19" r="1.5"/></svg>',
    chart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"><path d="M4 4v16h16"/><path d="M9 16v-3M13 16V9M17 16v-5"/></svg>' };
  const box = $('#txBox');
  if (box) {
    box.querySelectorAll('p').forEach((p) => { const [a, i, b] = p.dataset.t.split('|');
      const w = (t) => t.split(' ').map((x) => `<span class="w">${x}</span>`).join(' ');
      p.innerHTML = w(a) + ` <span class="tile">${ICO[i]}</span> ` + w(b); });
    const W = [...box.querySelectorAll('.w, .tile')];
    const tx = () => { const r = box.getBoundingClientRect(); const prog = Math.min(1, Math.max(0, (innerHeight * .78 - r.top) / (r.height * .95)));
      const n = Math.round(prog * W.length); W.forEach((e, k) => e.classList.toggle('on', k < n)); };
    addEventListener('scroll', tx, { passive: true }); tx();
  }

  /* Creator-Chips */
  const ch = D.chips.concat(D.chips).map((c) => `<div class="chip"><img src="${pic(c[3])}" alt="" loading="lazy"><div><b>${c[0]}</b><span>${c[1]}</span><em>↗ ${c[2]}</em></div></div>`).join('');
  set('#chipTrack', ch + ch);

  /* Schritt 4 + 5 */
  const tr = $('#targetRows');
  if (tr) tr.innerHTML = D.targets.map(([h, f]) => `<div class="row"><img src="${pic(f)}" alt="" loading="lazy"><div class="f"><b>${/\s/.test(h) ? h : '@' + h}</b><span>${tr.dataset.sub}</span></div><span class="badge">${tr.dataset.badge}</span></div>`).join('');
  const ir = $('#interRows');
  if (ir) ir.innerHTML = D.inter.map(([h, f]) => `<div class="row"><img src="${pic(f)}" alt="" loading="lazy"><div class="f"><b>${/\s/.test(h) ? h : "@" + h}</b><span>${ir.dataset.sub}</span></div><span class="when">${ir.dataset.when}</span></div>`).join('');
  if ($('#zaraImg')) { $('#zaraImg').src = pic(D.postPics[0]); $('#marcusImg').src = pic(D.postPics[1]); }

  /* Warum-Karten */
  set('#whyGrid', D.why.map(([t, e, d], k) => `<article class="card reveal">${D.whyHtml && D.whyHtml[k] ? `<div class="art wa">${D.whyHtml[k]}</div>` : `<div class="art"><img src="${D.whyArt ? R + D.whyArt.replace('{n}', k + 1) : R + 'why-' + (k + 1) + '.svg'}" alt="" loading="lazy"></div>`}<div class="tx2"><h3>${t}<span class="emo">${e}</span></h3><p>${d}</p></div></article>`).join(''));

  /* Bewertungen */
  set('#wall', D.wall.map(([t, q, n, r, f, d], k) => `<article class="rv">${D.revTags ? `<span class="rtag">${D.revTags[k] || ''}</span>` : ''}<div class="tp"><img class="st" src="${R}stars-5.svg" width="136" height="24" alt="5/5">${d ? `<span class="dt">${d}</span>` : ''}</div><h3>${t}</h3><p>${D.words.qo || '„'}${q}${D.words.qc || '“'}</p><div class="ft"><img src="${pic(f)}" alt="" loading="lazy"><div class="who"><b>${n}</b><span>${r}</span></div>${D.reviewSource ? `<span class="ver">${D.words.verified || 'Verifiziert von'} <img src="${R}trustshop-icon.svg" width="18" height="18" alt=""><b>${D.reviewSource}</b></span>` : ''}</div></article>`).join(''));

  /* FAQ */
  const qa = ([q, a], k) => `<div class="qa${k === 0 && !D.faqClosed ? ' open' : ''}"><button>${q}<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></button><div class="a"><div><p>${a}</p></div></div></div>`;
  const FS = D.faqSplit ? Math.ceil(D.faq.length / 2) : 3;
  const fc = set('#faqCols', $('#faqCols')?.dataset.one ? `<div class="col">${D.faq.map(qa).join('')}</div>` : `<div class="col">${D.faq.slice(0, FS).map(qa).join('')}</div><div class="col">${D.faq.slice(FS).map((x, k) => qa(x, k + FS)).join('')}</div>`);
  if (fc) fc.addEventListener('click', (e) => { const b = e.target.closest('.qa button'); if (b) b.parentElement.classList.toggle('open'); });

  /* Footer-Plattformen */
  set('#footPl', TABS.map((p) => `<span><img src="${R}${PF[p]}-a.svg" alt="">${p}</span>`).join(''));

  /* Einblenden */
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .15 });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

  /* Footer-Auswahl (nur Vorschau): ?footer=f1 oder Schalter unten rechts */
  const sw = $('#ftsw');
  if (sw) {
    const show = (k) => { document.querySelectorAll('[data-ft]').forEach((f) => (f.style.display = f.dataset.ft === k ? '' : 'none'));
      sw.querySelectorAll('button').forEach((b) => b.classList.toggle('on', b.dataset.f === k)); try { localStorage.setItem('dpFooter', k); } catch (e) {} };
    let k = new URLSearchParams(location.search).get('footer'); try { k = k || localStorage.getItem('dpFooter'); } catch (e) {}
    show(document.querySelector('[data-ft="' + k + '"]') ? k : 'f6');
    sw.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) show(b.dataset.f); });
  }

  /* Countdown in der Aktionsleiste */
  if (D.countdownEnd) { const end = new Date(D.countdownEnd).getTime(), el = $('#xcd');
    if (el) { const up = () => { const t = Math.max(0, end - Date.now()) / 1000;
      el.querySelector('.d').textContent = Math.floor(t / 86400); el.querySelector('.h').textContent = Math.floor(t % 86400 / 3600); el.querySelector('.mi').textContent = Math.floor(t % 3600 / 60); };
      up(); setInterval(up, 30000); } }

  /* Sprache/Währung-Dropdowns */
  const OPT = { lang: [['🇩🇪 Deutsch', ''], ['🇬🇧 English', ''], ['🇫🇷 Français', ''], ['🇪🇸 Español', ''], ['🇮🇹 Italiano', '']], cur: [['€ EUR', 'Euro'], ['$ USD', 'US-Dollar'], ['£ GBP', 'Pfund'], ['CHF', 'Franken']] };
  document.querySelectorAll('.dd').forEach((d) => {
    const b = d.querySelector('.ddb'); const k = b.dataset.k; if (!OPT[k]) return;
    const m = document.createElement('div'); m.className = 'ddm';
    const draw = () => { m.innerHTML = OPT[k].map(([t, s]) => `<a class="${b.querySelector('span').textContent === t ? 'on' : ''}" data-v="${t}">${t}${s ? `<small>${s}</small>` : ''}</a>`).join(''); };
    draw(); d.appendChild(m);
    b.addEventListener('click', (e) => { e.stopPropagation(); const o = d.classList.contains('open'); document.querySelectorAll('.dd.open').forEach((x) => x.classList.remove('open')); if (!o) d.classList.add('open'); });
    m.addEventListener('click', (e) => { const a = e.target.closest('a'); if (!a) return; b.querySelector('span').textContent = a.dataset.v; draw(); d.classList.remove('open'); });
  });
  document.addEventListener('click', () => document.querySelectorAll('.dd.open').forEach((x) => x.classList.remove('open')));
})();
/* Schritte S1: Liste links, Bild rechts – Klick wechselt, sonst automatisch alle 6 s */
(() => {
  const r = document.querySelector('[data-s1]'); if (!r) return;
  const its = [...r.querySelectorAll('.it')], pis = [...r.querySelectorAll('.pi')];
  let cur = 1, t = null, vis = false;
  const go = (i) => { cur = i; its.forEach((e) => e.classList.toggle('on', +e.dataset.i === i)); pis.forEach((e) => e.classList.toggle('on', +e.dataset.i === i)); };
  const run = () => { clearTimeout(t); if (!vis || r.classList.contains('hold')) return; t = setTimeout(() => { go(cur % its.length + 1); run(); }, 6000); };
  its.forEach((e) => e.addEventListener('click', () => { r.classList.add('hold'); clearTimeout(t); go(+e.dataset.i); }));
  new IntersectionObserver(([en]) => { vis = en.isIntersecting; if (vis) { its.forEach((e) => { const p = e.querySelector('.pg'); if (p) { p.style.display = 'none'; p.offsetHeight; p.style.display = ''; } }); run(); } else clearTimeout(t); }, { threshold: .35 }).observe(r);
})();
/* Schritte: Linie zwischen den Spalten, Fortschritt beim Scrollen */
(() => {
  const w = document.querySelector('#fl-ablauf .steps'); if (!w) return;
  const st = [...w.querySelectorAll('.step')]; if (st.length < 2) return;
  const upd = () => {
    const wr = w.getBoundingClientRect();
    const c = st.map((s) => { const r = s.getBoundingClientRect(); return r.top + r.height / 2 - wr.top; });
    const t = c[0], b = c[c.length - 1];
    w.style.setProperty('--lt', t + 'px'); w.style.setProperty('--lb', (wr.height - b) + 'px');
    const y = innerHeight * 0.55 - wr.top;
    w.style.setProperty('--lp', Math.max(0, Math.min(100, (y - t) / (b - t) * 100)) + '%');
    st.forEach((s, i) => s.classList.toggle('on', y >= c[i]));
  };
  addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd(); setTimeout(upd, 800);
})();
