/* ==========================================================================
   CASE 3 SCENES — Le Bruit dans la cave (Paris, 1 November 1934)
   Loaded after game/src/art.js (shared helpers in window.ART_LIB) and replaces window.ART.
   Same contract as cases 1-2:
     data-w="<word key>" tap names the word · data-c="<char id>" tap names the character · data-o="<object id>" opens the close-up (hub)
   Clue-critical facts are drawn by the engine from state, never baked into art:
     the telegram, the printer's sign (opening hours), the plaque, the clock hands (R.time),
     the wine racks (R.racks = {full, total}), the candles and stubs with their ruler (R.candles, R.stubs, in cm),
     the green wax drops (R.wax) and the iron pipe (R.pipe), the pencil in the cellar bricks (R.pencil), the cards on the salon rug (R.cards),
     the cart (R.cart), the green flame (R.greenFlame), the darkness (R.dark).
   Madame Lagarde has lost her pencil before the story starts: she is always drawn without it (POSE-LAG-nopencil, PORTRAIT-LAG-nopencil);
   the older art with the pencil in her bun is only a fallback.
   Real art is used whenever the file exists (art/layers.json + art/final); otherwise a flat SVG placeholder is drawn.
   ========================================================================== */
(function () {
  const L = window.ART_LIB;
  const { INK, SKIN, S, g, rect, circ, ell, path, txt, img, has, hotRect, hands, LAY } = L;
  const CASE = window.CASE || { characters: {} };
  const W = 1000, H = 560;
  const BGL = place => (LAY.backgrounds || {})[place] || {};

  const BG = { gare: 'BG-gare', rue: 'BG-rue', salon: 'BG-salon', cuisine: 'BG-cuisine', cave: 'BG-cave', galerie: 'BG-galerie', ossuaire: 'BG-ossuaire', niche: 'BG-niche-shut', fin3: 'KEY-FIN-3' };  // fin3: the dinner, the last picture (one full scene)
  const FLAT = { gare: '#5b6a7a', rue: '#3c4656', salon: '#6b4a3a', cuisine: '#8a6a46', cave: '#3d3a45', galerie: '#3a3a44', ossuaire: '#2b2b34', niche: '#34323c', noir: '#04060b', fin3: '#6b3a2a' };
  function bgId(R) {
    if (R.place === 'rue') return R.morning && has('BG-rue-matin') ? 'BG-rue-matin' : 'BG-rue';
    if (R.place === 'galerie') return R.grille && has('BG-galerie-grille') ? 'BG-galerie-grille' : 'BG-galerie';
    if (R.place === 'niche') return R.door === 'open' ? (['BG-niche-vin', 'BG-niche-open'].find(k => has(k)) || 'BG-niche-shut') : 'BG-niche-shut';
    return BG[R.place];
  }
  function artBg(R) {
    const id = bgId(R), a = id && has(id); if (!a) return null;
    const B = BGL(R.place);
    const s = Math.max(W / a.w, H / a.h), w = a.w * s, h = a.h * s;
    let out = `<image href="${a.src}" x="${((W - w) / 2).toFixed(1)}" y="${((H - h) / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;
    (B.hotspots || []).forEach(hs => { out += hotRect(hs.r, (hs.c ? `data-c="${hs.c}"` : `data-w="${hs.w}"`) + (hs.o ? ` data-o="${hs.o}"` : '')); });
    return out;
  }
  // placeholder sets: a flat colour block plus a few shapes, so every scene is playable before the art arrives
  function flatBg(R) {
    let s = rect(-5, -5, W + 10, H + 10, FLAT[R.dark ? 'noir' : R.place] || '#444', 'stroke="none"');
    if (R.dark) return s;
    s += rect(-5, 450, W + 10, 120, '#2a2a30', 'stroke="none"');
    const label = { gare: 'Gare Montparnasse', rue: 'Rue de la Tombe-Issoire', salon: 'Le salon', cuisine: 'La cuisine', cave: 'La cave', galerie: 'La galerie', ossuaire: 'Les os', niche: 'La porte de fer', fin3: 'Le grand dîner' }[R.place] || '';
    return s + txt(500, 60, label, 28, '#d8d0bc');
  }

  // ---------- people ----------
  function placeholder(id, x, y, o = {}) {
    const c = (CASE.characters || {})[id] || {};
    const col = c.color || '#777';
    const body = rect(-30, -150, 60, 150, col, 'rx="14"') + circ(0, -178, 26, SKIN) + txt(0, -170, c.emoji || '?', 26, INK);
    return `<g class="char${o.speaking ? ' speaking' : ''}" data-c="${id}" transform="translate(${x} ${y})">${body}</g>`;
  }
  function basePose(id, R) {
    if (id === 'ISI' && R.umbrella) return 'umbrella';
    if (id === 'KER' && R.lamp) return 'lantern';
    if (id === 'KER' && has('POSE-KER-paris')) return 'paris';
    if (id === 'TOT' && (R.scared || ['noir', 'ossuaire', 'niche'].includes(R.place))) return 'scared';
    if (id === 'LAG' && R.greenFlame) return 'candle';  // she comes up the gallery with Hubert's green candle
    if (id === 'LAG') return 'nopencil';
    return 'standing';
  }
  function person(id, R, x, i, n) {
    const base = basePose(id, R), want = (R.pose || {})[id] || base;
    const pose = [want, base, 'standing'].find(k => has(`POSE-${id}-${k}`));
    const pl = (LAY.characters || {})[R.place] || {};
    const y = pl.y || 548, speaking = R.speaking === id;
    const cls = 'char' + (speaking ? ' speaking' : '');
    const px = pl.x && pl.x[id] != null ? pl.x[id] : x;
    const dim = R.dark ? ' style="filter:brightness(.16) saturate(.5)"' : '';
    if (pose) {
      const dy = ((pl.dy || {})[id]) || 0, h = ((pl.hPose || {})[`${id}-${pose}`]) || (pl.h || {})[id] || 360;
      const flip = (pl.flip || []).includes(id) ? ` transform="translate(${2 * px} 0) scale(-1 1)"` : '';
      return `<g class="${cls}" data-c="${id}"${flip}${dim}>${img(`POSE-${id}-${pose}`, px, y + dy, h)}</g>`;
    }
    return placeholder(id, px, y, { speaking });
  }
  function people(R) {
    const who = R.who || [], n = who.length, pl = (LAY.characters || {})[R.place] || {}, dy = pl.dy || {};
    const dflt = who.map((id, i) => 120 + i * (760 / Math.max(1, n - 1 || 1)));
    return who.map((id, i) => [id, i]).sort((a, b) => (dy[a[0]] || 0) - (dy[b[0]] || 0) || a[1] - b[1])
      .map(([id, i]) => person(id, R, dflt[i], i, n)).join('');
  }

  // ---------- engine-drawn clue objects ----------
  function telegram() {
    const x = 250, y = 120, w = 500, h = 300;
    return `<g class="overlay" pointer-events="none"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="#f3e9a8" ${S}/>` +
      `<rect x="${x + 12}" y="${y + 12}" width="${w - 24}" height="${h - 24}" fill="none" stroke="#a89a4a" stroke-width="2"/>` +
      txt(500, y + 62, 'TÉLÉGRAMME', 26, '#3a3320', 'letter-spacing="6" font-family="Courier New, monospace"') +
      txt(500, y + 130, 'VENEZ À PARIS.', 32, INK, 'font-family="Courier New, monospace" font-weight="bold"') +
      txt(500, y + 180, 'UN BRUIT DANS MA CAVE.', 32, INK, 'font-family="Courier New, monospace" font-weight="bold"') +
      txt(500, y + 240, 'KERBRIAND', 30, INK, 'font-family="Courier New, monospace" font-weight="bold"') + `</g>`;
  }
  // text in a chosen font (txt() always sets Georgia, and a second font-family attribute is ignored).
  // maxW: squeeze the line to that width when its estimated width (k em per character) would overflow its box.
  const SERIF = 'font-family="Georgia, serif" font-weight="bold"', MONO = 'font-family="Courier New, Courier, monospace" font-weight="bold"';
  function tx(x, y, s, size, fill, font, maxW, k = 0.62, extra = '') {
    const fit = maxW && s.length * size * k > maxW ? ` textLength="${maxW}" lengthAdjust="spacingAndGlyphs"` : '';
    return `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="middle" ${font}${fit} ${extra}>${s}</text>`;
  }
  function shopSign(R) {
    const r = BGL('rue').sign || [620, 108, 322, 62], cx = r[0] + r[2] / 2;  // r = the inside of the blank green board
    return `<g pointer-events="none">` + tx(cx, r[1] + r[3] * 0.46, 'IMPRIMERIE ROUSSEL', Math.round(r[3] * 0.36), '#f1e6b8', SERIF, r[2] - 26, 0.78, 'letter-spacing="1"') +
      tx(cx, r[1] + r[3] * 0.83, 'OUVERT JUSQU\'À 22 H', Math.round(r[3] * 0.26), '#f1e6b8', 'font-family="Georgia, serif"', r[2] - 70, 0.66) + `</g>` +
      hotRect(r, 'data-w="imprimerie"');
  }
  function cart(R) {
    const c = BGL('rue').cart || [330, 520, 190];
    if (has('PROP-charrette')) return `<g class="hot" data-w="charrette">${img('PROP-charrette', c[0], c[1], c[2])}</g>`;
    return g(rect(c[0] - 70, c[1] - 70, 140, 40, '#8a6a3a') + circ(c[0] - 40, c[1] - 24, 24, '#5a4a2a') + circ(c[0] + 40, c[1] - 24, 24, '#5a4a2a') + rect(c[0] - 50, c[1] - 120, 100, 50, '#f2eee0'), 'class="hot" data-w="charrette"');
  }
  const CANDLE = { white: '#f4f0e0', blue: '#4f7fc8', green: '#4aa05a' };
  // a candle of `cm` centimetres standing on y=bottom; one cm = u px. The ruler stands beside the group.
  // With art: the candle picture (PROP-bougie-<colour>) is cut to the exact length, keeping its melted top and wick,
  // so the length is always the engine's number. CA.w = width in cm, CA.top = share of the picture above the rim (the wick).
  const CA = (LAY.props || {}).bougie || { w: 2.2, top: 0.065 };
  // last night's stubs: one source of truth, the kitchen scene's render state in the case JSON (cm)
  const STUBS = (CASE.scenes || []).map(s => (s.render || {}).stubs).find(Boolean) || { white: 9, blue: 7, green: 6 };
  let clipN = 0;
  function candle(x, bottom, cm, col, u) {
    const h = Math.max(3, cm * u), a = has('PROP-bougie-' + col);
    if (a) {
      const w = CA.w * u, full = w * a.h / a.w, top = full * CA.top, H = Math.max(full, h + top), y0 = bottom - h - top, id = 'bg3c' + (++clipN);
      return `<clipPath id="${id}"><rect x="${(x - w).toFixed(1)}" y="${(y0 - 2).toFixed(1)}" width="${(2 * w).toFixed(1)}" height="${(bottom - y0 + 2).toFixed(1)}"/></clipPath>` +
        `<image href="${a.src}" x="${(x - w / 2).toFixed(1)}" y="${y0.toFixed(1)}" width="${w.toFixed(1)}" height="${H.toFixed(1)}" preserveAspectRatio="none" clip-path="url(#${id})"/>` +
        `<line x1="${(x - w * 0.46).toFixed(1)}" y1="${bottom}" x2="${(x + w * 0.46).toFixed(1)}" y2="${bottom}" stroke="${INK}" stroke-width="${Math.max(1.2, u / 9).toFixed(1)}" stroke-linecap="round"/>`;
    }
    return `<rect x="${x - 9}" y="${bottom - h}" width="18" height="${h}" fill="${CANDLE[col]}" ${S} stroke-width="2.5"/>` +
      `<line x1="${x}" y1="${bottom - h}" x2="${x}" y2="${bottom - h - 6}" stroke="${INK}" stroke-width="2"/>`;
  }
  function ruler(x, bottom, maxCm, u) {
    let s = `<rect x="${x}" y="${bottom - maxCm * u}" width="22" height="${maxCm * u}" fill="#e8d9a8" ${S} stroke-width="2"/>`;
    for (let i = 0; i <= maxCm; i++) {
      s += `<line x1="${x}" y1="${bottom - i * u}" x2="${x + (i % 5 === 0 ? 16 : 9)}" y2="${bottom - i * u}" stroke="${INK}" stroke-width="1.6"/>`;
      const fs = Math.round(Math.max(10, Math.min(19, u * 0.85)));
      if (i % 5 === 0) s += tx(x + 24 + fs * 0.75, bottom - i * u + fs * 0.35, String(i), fs, INK, MONO, 0, 0.62, 'stroke="#f3ecd4" stroke-width="3" paint-order="stroke"');  // a pale halo: readable on any wall
    }
    return s;
  }
  function candleGroup(cs, x0, bottom, u, spacing, rulerX) {
    let s = '';
    Object.keys(cs).forEach((col, i) => { s += candle(x0 + i * spacing, bottom, cs[col], col, u); });
    return s + (rulerX == null ? '' : ruler(rulerX, bottom, 10, u));
  }
  // the wine rack: R.racks = {full, total} shelves. With art it is built from one post, one plank and one bottle picture,
  // so the number of shelves and of bottles (six on a full shelf) is always the engine's.
  function racks(R) {
    const rk = R.racks || { full: 2, total: 4 }, B = BGL('cave').racks || [40, 130, 430, 330];
    const [x, y, w, h] = B, rows = rk.total, rh = h / rows;
    const P = has('PROP-planche'), M = has('PROP-montant'), BT = has('PROP-bouteille');
    if (P && M && BT) {
      const pt = 15, pw = 24, bh = rh - pt - 3, bw = bh * BT.w / BT.h;
      let s = `<rect x="${x}" y="${y - 4}" width="${w}" height="${h + 4}" fill="#160f0a" opacity=".6"/>`;  // the dark back boards
      s += `<image href="${P.src}" x="${x - 10}" y="${y - pt}" width="${w + 20}" height="${pt}" preserveAspectRatio="none"/>`;  // top board
      for (let r = 0; r < rows; r++) {
        const top = y + (r + 1) * rh - pt;  // this shelf's plank
        s += `<image href="${P.src}" x="${x - 10}" y="${top.toFixed(1)}" width="${w + 20}" height="${pt}" preserveAspectRatio="none"/>`;
        if (r < rk.full) for (let b = 0; b < 6; b++) {  // a full shelf: six bottles
          const bx = x + pw + (b + 0.5) * ((w - 2 * pw) / 6);
          s += `<image href="${BT.src}" x="${(bx - bw / 2).toFixed(1)}" y="${(top + pt * 0.35 - bh).toFixed(1)}" width="${bw.toFixed(1)}" height="${bh.toFixed(1)}"/>`;
        }
      }
      [x - 6, x + w - pw + 6].forEach(px => { s += `<image href="${M.src}" x="${px}" y="${y - pt - 8}" width="${pw}" height="${h + pt + 12}" preserveAspectRatio="none"/>`; });
      return g(s, 'class="hot" data-w="etagere"');
    }
    let s = rect(x - 8, y - 8, w + 16, h + 16, '#6b4a2a', 'rx="4"');
    for (let r = 0; r < rows; r++) {
      const yy = y + r * rh;
      s += rect(x, yy + rh - 12, w, 12, '#8a6234');
      if (r < rk.full) for (let b = 0; b < 6; b++) {  // a full shelf: six bottles
        const bx = x + 40 + b * ((w - 60) / 6);
        s += rect(bx - 14, yy + rh - 12 - 46, 28, 46, '#274a35', 'rx="8"') + rect(bx - 5, yy + rh - 12 - 66, 10, 22, '#274a35', 'rx="3"') + rect(bx - 10, yy + rh - 12 - 30, 20, 12, '#e8dcb4', 'stroke-width="1.5"');
      }
    }
    return g(s, 'class="hot" data-w="etagere"');
  }
  // the old iron pipe: layers <place>.pipe = [top x, top y, foot x, foot y]; the art stands in its floor plate at the foot,
  // cut by the top edge (props.tuyau.axis = where the pipe's axis lies across the picture: its wall bracket sticks out on one side)
  function pipe(R) {
    const p = BGL(R.place).pipe;
    if (!p) return '';
    const a = has('PROP-tuyau'), len = Math.hypot(p[2] - p[0], p[3] - p[1]);
    const body = a ? (() => {
      const w = len * a.w / a.h, ax = ((LAY.props || {}).tuyau || {}).axis || 0.44, rot = Math.atan2(p[0] - p[2], p[3] - p[1]) * 180 / Math.PI;
      return `<image href="${a.src}" x="${(p[2] - w * ax).toFixed(1)}" y="${(p[3] - len).toFixed(1)}" width="${w.toFixed(1)}" height="${len.toFixed(1)}"` + (rot ? ` transform="rotate(${rot.toFixed(2)} ${p[2]} ${p[3]})"` : '') + '/>';
    })() : `<line x1="${p[0]}" y1="${p[1]}" x2="${p[2]}" y2="${p[3]}" stroke="${INK}" stroke-width="20" stroke-linecap="round"/><line x1="${p[0]}" y1="${p[1]}" x2="${p[2]}" y2="${p[3]}" stroke="#7a7e86" stroke-width="13" stroke-linecap="round"/>`;
    return `<g pointer-events="none">${body}</g>` +
      hotRect([Math.min(p[0], p[2]) - 12, Math.min(p[1], p[3]) - 12, Math.abs(p[2] - p[0]) + 24, Math.abs(p[3] - p[1]) + 24], 'data-w="tuyau"');
  }
  function wax(R) {
    const w = BGL('galerie').wax || [[470, 470], [500, 490], [545, 476]];
    return `<g pointer-events="none">` + w.map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="9" ry="4" fill="#4aa05a" stroke="${INK}" stroke-width="1.5"/>`).join('') + `</g>` + hotRect([440, 450, 140, 60], 'data-w="cire"');
  }
  // the carved street name on the stone panel of the left wall. The panel recedes to the right (its right edge is shorter),
  // so each line follows its own slope across the panel (verticals stay vertical, as on the wall) and fits inside it.
  function plaque() {
    const G = BGL('galerie'), r = G.plaque || [90, 190, 150, 90];
    const q = G.plaqueQuad || [[167, 195], [279, 214], [281, 298], [167, 308]];  // the recessed panel: top-left, top-right, bottom-right, bottom-left
    const at = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
    const line = (s, t, share) => {
      const L0 = at(q[0], q[3], t), R0 = at(q[1], q[2], t), mx = (L0[0] + R0[0]) / 2, my = (L0[1] + R0[1]) / 2;
      const slope = Math.atan2(R0[1] - L0[1], R0[0] - L0[0]) * 180 / Math.PI, span = R0[0] - L0[0];
      const hgt = ((q[3][1] - q[0][1]) + (q[2][1] - q[1][1])) / 2, size = Math.round(hgt * 0.15);
      const fit = `textLength="${(span * share).toFixed(1)}" lengthAdjust="spacingAndGlyphs"`;
      return `<g transform="translate(${mx.toFixed(1)} ${my.toFixed(1)}) skewY(${slope.toFixed(2)})">` +
        `<text x="0.9" y="0.9" font-size="${size}" fill="#f3dfb4" opacity=".7" text-anchor="middle" ${SERIF} ${fit}>${s}</text>` +  // the lit lower edge of the cut
        `<text x="0" y="0" font-size="${size}" fill="#3b342a" text-anchor="middle" ${SERIF} ${fit}>${s}</text></g>`;
    };
    return `<g pointer-events="none">${line('RUE DE LA', 0.43, 0.56)}${line('TOMBE-ISSOIRE', 0.66, 0.84)}</g>` + hotRect(r, 'data-w="plaque"');
  }
  // a small yellow pencil lying flat at (x, y), length len px, turned by rot degrees (art when it exists, else drawn)
  function pencilAt(x, y, len, rot) {
    const a = has('PROP-crayon');
    if (a) { const h = len * a.h / a.w; return `<image href="${a.src}" x="${(x - len / 2).toFixed(1)}" y="${(y - h / 2).toFixed(1)}" width="${len.toFixed(1)}" height="${h.toFixed(1)}" transform="rotate(${rot} ${x} ${y})"/>`; }
    const t = len * 0.11, L0 = x - len / 2;
    return `<g transform="rotate(${rot} ${x} ${y})"><rect x="${L0 + len * 0.12}" y="${y - t / 2}" width="${len * 0.74}" height="${t}" fill="#f2c230" ${S} stroke-width="1.5"/>` +
      `<rect x="${L0}" y="${y - t / 2}" width="${len * 0.12}" height="${t}" fill="#e89aa0" ${S} stroke-width="1.5"/>` +
      `<path d="M${L0 + len * 0.86} ${y - t / 2} L${L0 + len} ${y} L${L0 + len * 0.86} ${y + t / 2} Z" fill="#e8c99a" ${S} stroke-width="1.5"/></g>`;
  }
  function cellarPencil(R) {  // the pencil among the fallen bricks (until Isidore picks it up)
    const p = BGL('cave').pencil || [735, 500, 46, -14];
    return g(pencilAt(p[0], p[1], p[2], p[3]) + hotRect([p[0] - 40, p[1] - 26, 80, 52], ''), 'class="hot" data-w="crayon"');
  }
  // the playing cards fallen from Hubert's pocket onto the salon rug
  function rugCards(R) {
    const c = BGL('salon').cards || [300, 530, 70];
    const a = has('PROP-cartes');
    const body = a ? img('PROP-cartes', c[0], c[1], c[2] * a.h / a.w) :
      [[-22, -6, -14], [0, 0, 6], [20, -4, 22]].map(([dx, dy, r]) => `<rect x="${c[0] + dx - 12}" y="${c[1] + dy - 26}" width="24" height="34" rx="3" fill="#f3ecd4" ${S} stroke-width="1.5" transform="rotate(${r} ${c[0] + dx} ${c[1] + dy})"/>`).join('');
    return g(body + hotRect([c[0] - 45, c[1] - 40, 90, 46], ''), 'class="hot" data-w="cartes"');
  }
  function greenFlame() {
    const f = BGL('galerie').flame || [500, 262];
    return `<g pointer-events="none"><circle cx="${f[0]}" cy="${f[1]}" r="26" fill="#6fe07a" opacity=".35"><animate attributeName="opacity" values=".15;.5;.2;.45;.15" dur="1.3s" repeatCount="indefinite"/></circle>` +
      `<ellipse cx="${f[0]}" cy="${f[1]}" rx="5" ry="9" fill="#c8ffb0" stroke="${INK}" stroke-width="1.5"/></g>`;
  }
  function darkness(R) {
    // near-black picture, a faint breathing glow where a voice is: the player must LISTEN
    return `<g pointer-events="none"><radialGradient id="dk"><stop offset="0" stop-color="#1a2230" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>` +
      `<circle cx="500" cy="300" r="380" fill="url(#dk)"><animate attributeName="r" values="360;400;360" dur="5s" repeatCount="indefinite"/></circle></g>`;
  }
  // the salon table in the hub: five clickable things (livre, bougies, carte, cartes, crayon) standing ON the cloth.
  // The table top is a flat ellipse seen nearly edge-on; spots[k] = [x, y] is where each thing touches it (layers salon.tableSpots),
  // staggered in depth and drawn back to front, each with a soft contact shadow so it sits on the cloth.
  function salonTable(R) {
    const SP = Object.assign({ livre: [497, 340], bougies: [552, 333], carte: [530, 347], cartes: [606, 345], crayon: [640, 337] }, BGL('salon').tableSpots || {});
    const on = k => (R.table || []).includes(k);
    const shade = (x, y, rx) => `<ellipse cx="${x}" cy="${(y + 0.5).toFixed(1)}" rx="${rx}" ry="${(rx * 0.2).toFixed(1)}" fill="#0b2012" opacity=".42"/>`;
    const hot = (k, o, body, box) => g(body + hotRect(box, ''), `class="hot" data-w="${k}" data-o="${o}"`);  // a padded tap zone round small things
    const draw = {
      livre: ([x, y]) => hot('livre', 'livre', shade(x, y, 19) + (has('PROP-livre') ? img('PROP-livre', x, y + 1, 26) : rect(x - 18, y - 12, 36, 12, '#6b3a2a', 'rx="2"') + rect(x - 14, y - 10, 28, 3, '#e8dcb4', 'stroke-width="1"')), [x - 26, y - 34, 52, 42]),
      bougies: ([x, y]) => hot('bougie', 'bougies',  // last night's stubs, at their exact lengths (STUBS, cm)
        [[-12, 'white'], [0, 'blue'], [12, 'green']].map(([dx]) => shade(x + dx, y, 5)).join('') +
        candle(x - 12, y, STUBS.white, 'white', 3.2) + candle(x, y, STUBS.blue, 'blue', 3.2) + candle(x + 12, y, STUBS.green, 'green', 3.2), [x - 24, y - 44, 48, 52]),
      carte: ([x, y]) => { const a = has('PROP-carte');  // lying flat on the cloth: the card picture is foreshortened
        return hot('carte', 'carte', shade(x, y - 3, 18) + (a ? `<image href="${a.src}" x="${x - 17}" y="${y - 8}" width="34" height="8" preserveAspectRatio="none"/>` : rect(x - 17, y - 8, 34, 8, '#f1ead2', 'stroke-width="1.5"')), [x - 24, y - 30, 48, 38]); },
      cartes: ([x, y]) => hot('cartes', 'cartes', shade(x, y - 2, 13) + (has('PROP-cartes') ? img('PROP-cartes', x, y + 1, 16) : rect(x - 12, y - 8, 24, 8, '#f3ecd4', 'stroke-width="1.5"')), [x - 22, y - 30, 44, 38]),
      crayon: ([x, y]) => hot('crayon', 'crayon', shade(x, y, 16) + pencilAt(x, y - 2, 32, -4), [x - 22, y - 28, 44, 36]),  // the yellow pencil from the cellar, lying on the cloth
    };
    return Object.keys(draw).filter(on).sort((a, b) => SP[a][1] - SP[b][1]).map(k => draw[k](SP[k])).join('');
  }

  // ---------- places ----------
  function scene(R) {
    const bg = artBg(R);
    let s = bg || flatBg(R);
    const B = BGL(R.place);
    if (R.dark) s += darkness(R);
    if (R.place === 'gare') {
      const CK = B.clock || [760, 112, 36];
      s += circ(CK[0], CK[1], CK[2] + 2, '#fbf7ea') + L.clock(CK[0], CK[1], CK[2], R.time);  // the engine always draws the face (the art's own hands would show the wrong time)
    }
    if (R.place === 'rue') { s += shopSign(R); if (R.cart) s += cart(R); }
    if (R.place === 'salon') { s += salonTable(R); if (R.cards) s += rugCards(R); }
    if (R.place === 'cuisine') {
      const T = B.table || [250, 372], Sl = B.sill || [440, 262];
      // last night's stubs on the sill, with the ruler; tonight's new candles on the table (no second ruler: it crowded the sill)
      if (R.stubs) s += g(candleGroup(R.stubs, Sl[0], Sl[1], 6, 38, Sl[0] + 118), 'class="hot" data-w="bougie"');
      if (R.candles) s += g(candleGroup(R.candles, T[0], T[1], 6, 44, null), 'class="hot" data-w="bougie"');
    }
    if (R.place === 'cave') { s += racks(R); if (R.pencil) s += cellarPencil(R); if (R.pipe) s += pipe(R); }
    if (R.place === 'galerie') {
      s += plaque();  // the panel is in every picture of the gallery, so its name is too
      if (R.pipe) s += pipe(R);
      if (R.wax) s += wax(R);
      if (R.grille && !has('BG-galerie-grille')) s += g([...Array(9)].map((_, i) => `<line x1="${380 + i * 30}" y1="200" x2="${380 + i * 30}" y2="470" stroke="#111" stroke-width="7"/>`).join('') + rect(480, 330, 40, 36, '#777'), 'class="hot" data-w="grille"');
      if (R.greenFlame && !(R.who || []).includes('LAG')) s += greenFlame();  // once Lagarde is in the picture, the flame is the candle in her hand
    }
    s += people(R);
    if (R.telegram) s += telegram();
    if (R.rain || ['gare', 'rue'].includes(R.place)) s += L.rain(0, 0, W, 330, 'rp' + R.place);
    return s;
  }

  function render(R) {
    return `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" class="scene-svg" role="img">${scene(R)}<rect x="2" y="2" width="${W - 4}" height="${H - 4}" fill="none" stroke="${INK}" stroke-width="6"/></svg>`;
  }

  // ---------- close-ups (investigation) ----------
  // the close-up backdrops (the salon table's green cloth from above, or at eye level); flat colour until the art exists
  function cuBack(id, flat) {
    const a = has(id);
    return a ? `<image href="${a.src}" x="0" y="0" width="600" height="380" preserveAspectRatio="xMidYMid slice"/>` : `<rect width="600" height="380" fill="${flat}"/>`;
  }
  // a picture fitted into the box (cx, cy, bw, bh); returns where it landed, so text can be placed on it
  function fitIn(a, cx, cy, bw, bh) {
    const k = Math.min(bw / a.w, bh / a.h), w = a.w * k, h = a.h * k, x = cx - w / 2, y = cy - h / 2;
    return { x, y, w, h, tag: `<image href="${a.src}" x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>` };
  }
  // where the text goes on each picture, as shares of its width and height (measured on the approved art)
  const CUF = Object.assign({ livre: [0.07, 0.08, 0.45, 0.9], carte: [0.09, 0.13, 0.91, 0.87], tableFace: 251 }, (LAY.props || {}).closeup3 || {});
  function closeup(id) {
    const V = 'viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg"';
    if (id === 'livre') {  // the cellar book, open: the text sits inside the left page
      const a = has('PROP-livre-ouvert');
      let s = `<svg ${V}>${cuBack('CU-table-dessus', '#6b4a32')}`, P;
      if (a) { const p = fitIn(a, 300, 190, 560, 350), f = CUF.livre; s += p.tag; P = [p.x + f[0] * p.w, p.y + f[1] * p.h, p.x + f[2] * p.w, p.y + f[3] * p.h]; }
      else { s += `<rect x="70" y="40" width="460" height="300" rx="8" fill="#efe6cc" ${S}/><line x1="300" y1="40" x2="300" y2="340" ${S} stroke-width="2"/>`; P = [80, 50, 290, 330]; }
      const cx = (P[0] + P[2]) / 2, pw = P[2] - P[0] - 16, ph = P[3] - P[1];
      return s + tx(cx, P[1] + ph * 0.25, 'LA CAVE', Math.round(ph * 0.09), '#2b2620', 'font-family="Georgia, serif"', pw * 0.7, 0.75, 'letter-spacing="3"') +
        `<line x1="${cx - pw * 0.3}" y1="${P[1] + ph * 0.32}" x2="${cx + pw * 0.3}" y2="${P[1] + ph * 0.32}" stroke="#2b2620" stroke-width="1.5"/>` +
        tx(cx, P[1] + ph * 0.53, '4 ÉTAGÈRES', Math.round(ph * 0.1), '#2b2620', MONO, pw, 0.62) +
        tx(cx, P[1] + ph * 0.7, '24 GRANDS VINS', Math.round(ph * 0.1), '#2b2620', MONO, pw, 0.62) + `</svg>`;
    }
    if (id === 'bougies') {  // last night's three stubs at their exact lengths, with the ruler (1 cm = u px)
      const u = 22, b = has('CU-table-face') ? CUF.tableFace : 304;  // the candles stand on the cloth, just behind its front edge
      const tag = (x, n) => `<rect x="${x - 17}" y="${b + 18}" width="34" height="30" rx="5" fill="#f3ecd4" ${S} stroke-width="2"/>` + tx(x, b + 41, n, 22, INK, SERIF);
      return `<svg ${V}>${cuBack('CU-table-face', '#e9dcc2')}` + (has('CU-table-face') ? '' : `<rect x="40" y="${b}" width="520" height="12" fill="#b9a46c" ${S}/>`) +
        candle(130, b, STUBS.white, 'white', u) + candle(250, b, STUBS.blue, 'blue', u) + candle(370, b, STUBS.green, 'green', u) + ruler(480, b, 10, u) +
        tag(130, String(STUBS.white)) + tag(250, String(STUBS.blue)) + tag(370, String(STUBS.green)) + `</svg>`;
    }
    if (id === 'carte') {  // Roussel's card: the text sits inside its printed border
      const a = has('PROP-carte');
      let s = `<svg ${V}>${cuBack('CU-table-dessus', '#6b4a32')}`, P;
      if (a) { const p = fitIn(a, 300, 190, 470, 300), f = CUF.carte; s += p.tag; P = [p.x + f[0] * p.w, p.y + f[1] * p.h, p.x + f[2] * p.w, p.y + f[3] * p.h]; }
      else { s += `<rect x="90" y="80" width="420" height="220" rx="6" fill="#f3ecd4" ${S}/>`; P = [110, 90, 490, 290]; }
      const cx = (P[0] + P[2]) / 2, pw = P[2] - P[0] - 20, ph = P[3] - P[1];
      return s + tx(cx, P[1] + ph * 0.36, 'IMPRIMERIE ROUSSEL', Math.round(ph * 0.15), INK, SERIF, pw, 0.78, 'letter-spacing="1"') +
        `<line x1="${cx - pw * 0.42}" y1="${P[1] + ph * 0.48}" x2="${cx + pw * 0.42}" y2="${P[1] + ph * 0.48}" stroke="${INK}" stroke-width="2"/>` +
        tx(cx, P[1] + ph * 0.72, 'OUVERT DE 7 H À 22 H', Math.round(ph * 0.13), INK, MONO, pw, 0.62) + `</svg>`;
    }
    if (id === 'cartes') {  // Hubert's playing cards and the café's score slip (its text is the engine's)
      const a = has('PROP-cartes');
      let s = `<svg ${V}>${cuBack('CU-table-dessus', '#3f6a4a')}`;
      if (a) s += fitIn(a, 190, 190, 300, 300).tag;
      else s += [[120, 150, -12], [180, 170, 4], [240, 160, 16]].map(([x, y, r]) => `<rect x="${x - 45}" y="${y - 65}" width="90" height="130" rx="8" fill="#f3ecd4" ${S} transform="rotate(${r} ${x} ${y})"/><rect x="${x - 35}" y="${y - 55}" width="70" height="110" rx="5" fill="#a8473c" transform="rotate(${r} ${x} ${y})"/>`).join('');
      const px = 445, py = 190;  // the slip of paper, a little tilted
      return s + `<g transform="rotate(4 ${px} ${py})"><path d="M${px - 115} ${py - 85} H${px + 115} V${py + 70} l-14 10 l-16 -8 l-18 9 l-15 -7 l-17 9 l-16 -8 l-18 8 l-15 -7 l-17 9 l-16 -8 l-18 8 l-15 -7 l-15 8 Z" fill="#f6f0dc" ${S} stroke-width="2.5"/>` +
        tx(px, py - 45, 'CAFÉ DU LION', 26, INK, SERIF, 200, 0.75, 'letter-spacing="1"') +
        `<line x1="${px - 90}" y1="${py - 30}" x2="${px + 90}" y2="${py - 30}" stroke="${INK}" stroke-width="2"/>` +
        tx(px, py + 10, 'M. HUBERT :', 24, '#2a2a5a', 'font-family="Georgia, serif" font-style="italic" font-weight="bold"', 190, 0.62) +
        tx(px, py + 52, '− 300 F', 34, '#8a2020', 'font-family="Georgia, serif" font-style="italic" font-weight="bold"', 190, 0.62) + `</g></svg>`;
    }
    if (id === 'crayon') {  // the little yellow pencil from the cellar bricks
      return `<svg ${V}>${cuBack('CU-table-dessus', '#3f6a4a')}${pencilAt(300, 190, 360, -12)}</svg>`;
    }
    return '';
  }

  function portrait(id) {
    // Lagarde: the picture without her pencil (she lost it), whenever it exists
    if (id === 'LAG' && has('PORTRAIT-LAG-nopencil')) return `<img class="portrait" src="${has('PORTRAIT-LAG-nopencil').src}" alt="">`;
    const pa = has('PORTRAIT-' + id);
    if (pa) return `<img class="portrait" src="${pa.src}" alt="">`;
    const c = (CASE.characters || {})[id] || {};
    return `<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" class="portrait"><circle cx="60" cy="60" r="54" fill="${c.color || '#777'}" ${S}/><text x="60" y="78" font-size="52" text-anchor="middle">${c.emoji || '?'}</text></svg>`;
  }

  window.ART = { render, closeup, portrait, figure: (id, x, y) => placeholder(id, x, y), has };
})();
