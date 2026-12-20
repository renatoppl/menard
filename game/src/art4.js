/* ==========================================================================
   CASE 4 SCENES — Les Treize Desserts (a Provençal mas near Aubagne, Christmas 1934)
   Loaded after game/src/art.js (shared helpers in window.ART_LIB) and replaces window.ART.
   Same contract as cases 1–2:
     data-w="<word key>"   → tap names the word
     data-c="<char id>"    → tap names the character
     data-o="<object id>"  → in investigation mode, opens the close-up
   Clue-critical things are drawn here from state, never baked into the art:
     the Christmas tree's gold baubles, candles, star, thimble and KEY (R.baubles, R.candles, R.treeLit, R.star, R.thimble, R.key),
     the desserts on the table (R.dessertsZoom), the programme card (R.card), the shawl on the church bench (R.shawl),
     the baby Jesus in the manger (R.jesus), the bell strokes (R.bells: true = twelve, or a number; at the church and,
     heard across the hills, at the mas), the station name (R.sign), clock hands (R.time),
     and every close-up (the money in the strongbox, the burnt page of the account book, the drops bottle, Toto's drawing).
   Positions come from art/layers.json (backgrounds.mas.tree etc.) so they can be re-fitted to the real art.
   ========================================================================== */
(function () {
  const L = window.ART_LIB;
  const { INK, SKIN, S, g, rect, circ, ell, path, txt, img, has, hotRect, hands, eyes, brows, mouth, LAY } = L;
  const B = place => (LAY.backgrounds || {})[place] || {};
  const GOLD = '#e8b923', RIB = '#c8322a';
  const HAND = `font-family="'Comic Sans MS', 'Chalkboard SE', 'Segoe Print', cursive"`;

  // ---------- placeholder figures for the new cast ----------
  const head = (hy, r, o, extra = '') => circ(0, hy, r, SKIN) + eyes(hy, r, o.pose === 'asleep', extra.includes('glasses')) + brows(hy, r) + mouth(hy, r, o.speaking ? 'o' : '');
  const CHAR4 = Object.assign({}, L.CHAR, {
    PEP(o) {  // small bent old man: black waistcoat, red sash, wide black hat, white moustache, cane, key on a red ribbon
      const hy = -126, r = 23;
      const key = o.pose === 'nokey' ? path(`M-4 ${hy + r} l4 16`, 'none', `stroke="${RIB}" stroke-width="3"`)
        : `<path d="M-8 ${hy + r} L0 -78 L8 ${hy + r}" fill="none" stroke="${RIB}" stroke-width="3"/>` + rect(-4, -80, 8, 14, GOLD, 'stroke-width="1.5"');
      return rect(-28, -104, 56, 104, '#2b2b2b', 'rx="10"') + rect(-28, -52, 56, 14, RIB, 'stroke-width="2"') + key +
        `<line x1="36" y1="-70" x2="42" y2="0" stroke="#7a5232" stroke-width="5"/>` + head(hy, r, o) +
        path(`M-20 ${hy + 9} q10 -8 20 0 q10 -8 20 0 q-10 9 -20 3 q-10 6 -20 -3 Z`, '#f4f4f4') +
        ell(0, hy - r + 3, 44, 7, '#1e1e1e') + rect(-18, hy - r - 14, 36, 16, '#1e1e1e', 'rx="3"');
    },
    CLA(o) {  // tall, black dress, white lace fichu, small black headdress, keys/scissors at the waist
      const hy = -168, r = 23;
      return rect(-28, -144, 56, 144, '#1f1f1f', 'rx="10"') + path('M-28 -144 L0 -104 L28 -144 Z', '#f6f2e6') +
        `<line x1="18" y1="-70" x2="22" y2="-40" stroke="#b9b9b9" stroke-width="3"/>` + circ(22, -38, 5, '#9a9a9a') + circ(10, -40, 4, GOLD) +
        circ(0, hy, r, '#f3dcc6') + eyes(hy, r) + brows(hy, r) + path(`M-7 ${hy + 11} l14 0`) + ell(0, hy - r + 2, 20, 8, '#111') + rect(-10, hy - r - 10, 20, 8, '#111', 'rx="3"');
    },
    GTN(o) {  // stout, brown striped suit, loud tie, slick hair, thin moustache
      const hy = -150, r = 26;
      let st = ''; for (let x = -38; x < 40; x += 10) st += `<line x1="${x}" y1="-124" x2="${x}" y2="0" stroke="#5a3a22" stroke-width="1.5"/>`;
      return ell(0, -62, 44, 64, '#8a5a32') + st + path('M-6 -124 L6 -124 L4 -84 L0 -78 L-4 -84 Z', '#e87a2a') +
        circ(0, hy, r, '#f0b8a0') + eyes(hy, r) + brows(hy, r) + path(`M-12 ${hy + 9} q12 -5 24 0`, 'none', 'stroke-width="3"') + mouth(hy, r, o.speaking ? 'o' : '') +
        path(`M-24 ${hy - 6} Q-18 ${hy - 34} 4 ${hy - 30} Q22 ${hy - 28} 24 ${hy - 6} Q4 ${hy - 20} -24 ${hy - 6} Z`, '#1e1e1e');
    },
    MIR(o) {  // slim girl, blue dress, long braid; as Mary: white veil + sky-blue cloak
      const hy = -142, r = 22;
      if (o.pose === 'marie' || o.pose === 'marie2') {
        const baby = o.pose === 'marie' ? ell(0, -84, 12, 7, '#f6f2e6') + circ(10, -86, 5, SKIN) : '';
        return path('M-34 0 L-22 -118 L22 -118 L34 0 Z', '#8cc4ec') + rect(-16, -118, 32, 118, '#f6f2e6') + baby + head(hy, r, o) +
          path(`M-26 ${hy + 16} Q-28 ${hy - 34} 0 ${hy - 32} Q28 ${hy - 34} 26 ${hy + 16}`, '#f6f2e6');
      }
      return rect(-24, -116, 48, 116, '#4a7ac4', 'rx="10"') + path('M-10 -116 L0 -106 L10 -116', '#f6f2e6') + head(hy, r, o) +
        path(`M-22 ${hy - 4} Q-20 ${hy - 30} 0 ${hy - 28} Q20 ${hy - 30} 22 ${hy - 4} Q0 ${hy - 16} -22 ${hy - 4} Z`, '#4a2e1a') + path(`M18 ${hy} q10 30 4 62`, 'none', 'stroke="#4a2e1a" stroke-width="7"');
    },
    TIT(o) {  // shepherd: sheepskin cape (white fleece), brown hat, crook, lamb under the arm
      const hy = -150, r = 24;
      const lamb = o.pose === 'lamb' ? ell(-30, -72, 22, 15, '#fbfbf6') + circ(-48, -78, 8, '#fbfbf6') : '';
      return path('M-40 0 L-30 -124 L30 -124 L40 0 Z', '#f2efe2') + rect(-20, -124, 40, 124, '#8a6a42') + lamb +
        `<line x1="48" y1="0" x2="48" y2="-190" stroke="#7a5232" stroke-width="5"/>` + path('M48 -190 q14 -2 12 14', 'none', 'stroke="#7a5232" stroke-width="5"') +
        head(hy, r, o) + path(`M-14 ${hy + 9} q14 -8 28 0`, 'none', 'stroke="#888" stroke-width="5"') + ell(0, hy - r + 4, 34, 7, '#6a4a2a') + rect(-17, hy - r - 14, 34, 18, '#6a4a2a', 'rx="4"');
    },
  });
  const LEGS = { ISI: 96, TOT: 44, PEP: 50, CLA: 0, GTN: 60, MIR: 0, TIT: 0 };
  const TROUSER = { ISI: '#3b3f44', TOT: '#2b3a55', PEP: '#7a5a3a', GTN: '#8a5a32' };
  function figure(id, x, y, opts = {}) {
    const fn = CHAR4[id]; if (!fn) return '';
    let body = fn(opts);
    const Lg = LEGS[id];
    if (opts.standing && Lg && opts.pose !== 'asleep') {
      body = rect(-22, -Lg, 18, Lg, TROUSER[id] || '#444', 'rx="4"') + rect(4, -Lg, 18, Lg, TROUSER[id] || '#444', 'rx="4"') +
        ell(-13, -4, 15, 7, INK) + ell(13, -4, 15, 7, INK) + `<g transform="translate(0 ${-Lg})">${body}</g>`;
    }
    return `<g class="char${opts.speaking ? ' speaking' : ''}" data-c="${id}" transform="translate(${x} ${y}) scale(${opts.scale || 1})">${body}</g>`;
  }

  // ---------- poses ----------
  // Indoors Toto wears his usual shirt; outdoors (station, church, road) his winter coat. R.pose = { PEP: 'asleep', MIR: 'marie' … } from set-steps.
  function basePose(id, R) {
    if (id === 'TOT' && ['gare_aubagne', 'eglise_village', 'oliviers'].includes(R.place)) return 'winter';
    if (id === 'TIT') return 'lamb';
    // Mireille's 'standing' pose holds out her santon: only in the workshop. Elsewhere empty-handed (a shawl on the night road).
    if (id === 'MIR') return R.place === 'atelier4' ? 'standing' : R.place === 'oliviers' ? 'shawl' : 'calm';
    // Clarisse's 'standing' pose holds the programme card: only while she reads it at supper (R.card). Otherwise her hands are empty.
    if (id === 'CLA') return R.card ? 'standing' : 'calm';
    return 'standing';
  }
  function person(id, R, xDefault, y, scale) {
    const base = basePose(id, R), want = (R.pose || {})[id] || base;
    const pose = [want, base, 'standing'].find(k => has(`POSE-${id}-${k}`));
    const pl = (LAY.characters || {})[R.place] || {};
    const cls = 'char' + (R.speaking === id ? ' speaking' : '');
    const x = ((pl.xPose || {})[`${id}-${want}`]) ?? ((pl.x || {})[id]) ?? xDefault;
    const yy = ((pl.yPose || {})[`${id}-${want}`]) ?? ((pl.y ?? y) + (((pl.dy || {})[id]) || 0));
    if (pose && pl.h && pl.h[id]) {
      const h = ((pl.hPose || {})[`${id}-${pose}`]) || pl.h[id];
      const flip = (pl.flip || []).includes(id) ? ` transform="translate(${2 * x} 0) scale(-1 1)"` : '';
      return `<g class="${cls}" data-c="${id}"${flip}>${img(`POSE-${id}-${pose}`, x, yy, h)}</g>`;
    }
    return figure(id, x, yy, { standing: true, speaking: R.speaking === id, scale: scale || 1, pose: want });
  }
  function people(R, order, y, scale) {
    let s = '';
    const dy = ((LAY.characters || {})[R.place] || {}).dy || {};
    (R.who || []).map((id, i) => [id, i]).sort((a, b) => (dy[a[0]] || 0) - (dy[b[0]] || 0) || a[1] - b[1])
      .forEach(([id, i]) => { s += person(id, R, order[id] != null ? order[id] : 120 + i * 110, y, scale); });
    return s;
  }

  // ---------- backgrounds ----------
  const BG_ID = { gare_aubagne: 'BG-gare4', atelier4: 'BG-atelier4', eglise_village: 'BG-eglise4', oliviers: 'BG-oliviers', fin4: 'KEY-FIN-4', fin4b: 'KEY-FIN-4b' };
  function bgId(R) {
    if (R.place === 'mas') return { jour: 'BG-mas', soir: 'BG-mas-soir', nuit: 'BG-mas-nuit' }[R.light || 'jour'];
    return BG_ID[R.place];
  }
  function artBg(R) {
    const a = has(bgId(R)); if (!a) return null;
    const BB = B(R.place);
    const s = Math.max(1000 / a.w, 560 / a.h), w = a.w * s, h = a.h * s;
    let out = `<image href="${a.src}" x="${((1000 - w) / 2).toFixed(1)}" y="${((560 - h) / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;
    (BB.hotspots || []).forEach(hs => { out += hotRect(hs.r, (hs.c ? `data-c="${hs.c}"` : `data-w="${hs.w}"`) + (hs.o ? ` data-o="${hs.o}"` : '')); });
    return out;
  }
  function wind(on) {  // a few leaves flying in the mistral (decoration only)
    if (!on) return '';
    let s = '<g pointer-events="none">';
    [[120, 90], [260, 160], [420, 70], [560, 130], [700, 60], [820, 150], [930, 100], [340, 230]].forEach(([x, y], i) => {
      s += `<ellipse cx="${x}" cy="${y}" rx="7" ry="3" fill="${i % 2 ? '#b8a24a' : '#8a9a5a'}" stroke="${INK}" stroke-width="1.2" transform="rotate(${-20 + i * 9} ${x} ${y})"><animateTransform attributeName="transform" type="translate" values="0 0; 60 12; 120 0" dur="${2 + (i % 3)}s" repeatCount="indefinite" additive="sum"/></ellipse>`;
      s += `<path d="M${x - 40} ${y + 20} q30 -6 70 0" fill="none" stroke="#ffffff" stroke-width="2" opacity=".6"/>`;
    });
    return s + '</g>';
  }

  // ---------- the Christmas tree (clue-critical: every ornament is drawn here) ----------
  // tree = [cx, tipY, baseY, halfWidth]: a cone. Slots are fractions (u across from -1..1 of the local width, v down 0..1).
  const TREE = () => B('mas').tree || [870, 24, 414, 104];
  const BAUBLE_SLOTS = [[0, .16], [-.45, .3], [.4, .33], [-.1, .44], [.55, .5], [-.6, .56], [.15, .6], [-.3, .7], [.62, .72], [-.72, .82], [.05, .84], [.4, .9]];
  const CANDLE_SLOTS = [[-.3, .22], [.3, .24], [.0, .34], [-.62, .44], [.65, .42], [-.25, .52], [.35, .56], [.85, .66], [-.85, .68], [-.5, .76], [.2, .76], [.78, .86]];
  const KEY_SLOT = [-.38, .6], THIMBLE_SLOT = [.3, .46];
  function treePos([u, v]) { const [cx, ty, by, hw] = TREE(); return [cx + u * hw * v, ty + (by - ty) * v]; }
  function bauble(x, y, r) {
    return `<line x1="${x}" y1="${y - r - 7}" x2="${x}" y2="${y - r}" stroke="${RIB}" stroke-width="2.5"/>` + path(`M${x - 4} ${y - r - 9} q4 4 8 0`, 'none', `stroke="${RIB}" stroke-width="2.5"`) +
      `<circle cx="${x}" cy="${y}" r="${r}" fill="${GOLD}" stroke="${INK}" stroke-width="2"/><circle cx="${x - r * .35}" cy="${y - r * .35}" r="${r * .28}" fill="#fff6c8"/>`;
  }
  function keyShape(x, y, s) {  // Pépé's small iron strongbox key (grey, as in his art) hanging on a cut red ribbon, bit down
    const IRON = '#9aa0a6';
    return `<g class="key">` + `<line x1="${x}" y1="${y - 14 * s}" x2="${x}" y2="${y - 6 * s}" stroke="${RIB}" stroke-width="${2.5 * s}"/>` +
      `<circle cx="${x}" cy="${y}" r="${6 * s}" fill="none" stroke="${INK}" stroke-width="${4.5 * s}"/><circle cx="${x}" cy="${y}" r="${6 * s}" fill="none" stroke="${IRON}" stroke-width="${2.6 * s}"/>` +
      `<rect x="${x - 2 * s}" y="${y + 5 * s}" width="${4 * s}" height="${18 * s}" fill="${IRON}" stroke="${INK}" stroke-width="${1.4 * s}"/>` +
      `<rect x="${x + 2 * s}" y="${y + 15 * s}" width="${6 * s}" height="${3 * s}" fill="${IRON}" stroke="${INK}" stroke-width="${1.2 * s}"/><rect x="${x + 2 * s}" y="${y + 20 * s}" width="${5 * s}" height="${3 * s}" fill="${IRON}" stroke="${INK}" stroke-width="${1.2 * s}"/></g>`;
  }
  function treeOverlay(R, k = 1) {
    let s = '';
    const r = (B('mas').baubleR || 9) * k;
    if (R.candles) CANDLE_SLOTS.slice(0, R.candles).forEach(sl => {
      const [x, y] = treePos(sl);
      s += `<rect x="${x - 2.5 * k}" y="${y - 13 * k}" width="${5 * k}" height="${13 * k}" fill="#fbf7ea" stroke="${INK}" stroke-width="${1.2 * k}"/>`;
      if (R.treeLit) s += `<path d="M${x} ${y - 22 * k} q${4 * k} ${5 * k} 0 ${8 * k} q${-4 * k} ${-3 * k} 0 ${-8 * k} Z" fill="#ffcf3a" stroke="#d9761a" stroke-width="${k}"><animate attributeName="opacity" values="1;.7;1" dur="1.3s" repeatCount="indefinite"/></path>`;
    });
    BAUBLE_SLOTS.slice(0, R.baubles || 0).forEach(sl => { const [x, y] = treePos(sl); s += bauble(x, y, r); });
    if (R.key) { const [x, y] = treePos(KEY_SLOT); s += keyShape(x, y - 10 * k, 0.75 * k); }
    if (R.thimble) { const [x, y] = treePos(THIMBLE_SLOT); s += `<path d="M${x - 6 * k} ${y + 6 * k} L${x - 5 * k} ${y - 6 * k} Q${x} ${y - 11 * k} ${x + 5 * k} ${y - 6 * k} L${x + 6 * k} ${y + 6 * k} Z" fill="${GOLD}" stroke="${INK}" stroke-width="${1.6 * k}"/>`; }
    if (R.star) { const [cx, ty] = TREE(); s += starPath(cx, ty + 4 * k, 16 * k); }
    return s;
  }
  function starPath(cx, cy, r) {
    let d = '';
    for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; d += (i ? 'L' : 'M') + (cx + Math.cos(a) * rr).toFixed(1) + ' ' + (cy + Math.sin(a) * rr).toFixed(1); }
    return `<path d="${d}Z" fill="${GOLD}" stroke="${INK}" stroke-width="2"/>`;
  }
  function treePlaceholder() {
    const [cx, ty, by, hw] = TREE();
    let s = '';
    for (let i = 0; i < 4; i++) { const t = ty + (by - ty) * i / 4, b = ty + (by - ty) * (i + 1.25) / 4; s += path(`M${cx} ${t} L${cx + hw * (i + 1.25) / 4} ${Math.min(b, by)} L${cx - hw * (i + 1.25) / 4} ${Math.min(b, by)} Z`, '#2f6b3a'); }
    return s + rect(cx - 10, by, 20, 26, '#6b4b2e');
  }

  // ---------- the desserts (counted: 13 at supper, 12 after mass) ----------
  const DESSERTS = [['#7a4a2a', 'figues'], ['#d8b48a', 'amandes'], ['#a0744a', 'noix'], ['#5a3a5a', 'raisins'], ['#8a4a1a', 'dattes'], ['#f4efe2', 'nougat blanc'],
    ['#3a2418', 'nougat noir'], ['#e8c06a', 'pompe'], ['#f08a1a', 'oranges'], ['#f0a03a', 'mandarines'], ['#c8d87a', 'melon'], ['#f6e6a8', 'calissons'], ['#c0601a', 'pâte de coing']];
  function dessertsTable(n, x0, y0, w) {  // 13 plates in two rows; if n === 12 the black nougat plate is empty
    let s = `<rect x="${x0 - 20}" y="${y0 - 30}" width="${w + 40}" height="190" rx="10" fill="#fbf7ea" stroke="${INK}" stroke-width="4"/>`;
    DESSERTS.forEach(([col], i) => {
      const row = i < 7 ? 0 : 1, k = row ? i - 7 : i, per = row ? 6 : 7;
      const x = x0 + (k + 0.5 + (row ? 0.5 : 0)) * w / 7, y = y0 + 30 + row * 80;
      s += `<ellipse cx="${x}" cy="${y + 14}" rx="34" ry="12" fill="#e6ddc8" stroke="${INK}" stroke-width="2.5"/>`;
      if (n >= 13 || i !== 6) {
        if (i === 6 || i === 5) s += `<rect x="${x - 18}" y="${y - 6}" width="36" height="16" rx="3" fill="${col}" stroke="${INK}" stroke-width="2"/>`;
        else for (let j = 0; j < 5; j++) s += `<circle cx="${x - 14 + j * 7}" cy="${y + 6 - (j % 2) * 6}" r="7" fill="${col}" stroke="${INK}" stroke-width="1.8"/>`;
      }
    });
    return s;
  }
  // real art: the empty table (BG-table4, -nuit) + one cut-out per plate (PROP-dessert-*, cut from two generated sheets).
  // The engine still decides how many plates are full: when n === 12 the black nougat's place holds the empty plate.
  const DESSERT_ART = ['figues', 'amandes', 'noix', 'raisins', 'dattes', 'nougat-blanc', 'nougat-noir', 'pompe', 'oranges', 'mandarines', 'melon', 'calissons', 'coing'];
  const TABLE_VIEW = '0 40 1000 380';  // the part of the table picture shown: candles at the back, the table top, its front edge
  function dessertsArt(n, night) {  // in the table picture's own units (1000 x 562); null if any piece of art is missing
    const tb = has(night && has('BG-table4-nuit') ? 'BG-table4-nuit' : 'BG-table4');
    if (!tb || !has('PROP-dessert-vide') || DESSERT_ART.some(d => !has('PROP-dessert-' + d))) return null;
    const dim = night && has('BG-table4-nuit');  // the plates are drawn in daylight: dim them to the night table's blue dark
    let s = (dim ? `<filter id="dz-night"><feColorMatrix type="matrix" values=".42 0 0 0 0  0 .44 0 0 0  0 0 .62 0 0  0 0 0 1 0"/></filter>` : '') +
      `<image href="${tb.src}" x="0" y="0" width="1000" height="562" preserveAspectRatio="xMidYMid slice"/>`;
    DESSERT_ART.forEach((d, i) => {  // back row: 7 plates, a little smaller (further away); front row: 6, between them, on the table's front edge
      const row = i < 7 ? 0 : 1, c = row ? i - 7 : i;
      const pw = row ? 118 : 104, cx = row ? 150 + c * 140 : 110 + c * 130, by = row ? 372 : 292;
      const a = has('PROP-dessert-' + (n < 13 && d === 'nougat-noir' ? 'vide' : d)), ph = pw * 0.83;  // one viewing angle for every plate
      s += `<image href="${a.src}" x="${cx - pw / 2}" y="${(by - ph).toFixed(1)}" width="${pw}" height="${ph.toFixed(1)}" preserveAspectRatio="none"${dim ? ' filter="url(#dz-night)"' : ''}/>`;
    });
    return s;
  }
  function dessertsOverlay(n, night) {
    const art = dessertsArt(n, night), shade = `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.45)"/>`;
    // the table view (TABLE_VIEW: 1000 x 380 from y 40) scaled into an 880-wide frame at (60, 110), clipped to it
    if (art) return shade + g(`<clipPath id="dz-clip"><rect x="60" y="110" width="880" height="334"/></clipPath>` +
      `<g clip-path="url(#dz-clip)"><g transform="translate(60 ${110 - 40 * 0.88}) scale(.88)">${art}</g></g>` +
      `<rect x="60" y="110" width="880" height="334" fill="none" stroke="${INK}" stroke-width="5" rx="4"/>`, 'class="hot" data-w="desserts"');
    return shade + g(dessertsTable(n, 230, 190, 540), 'class="hot" data-w="desserts"');
  }

  // ---------- the programme card (engine text) ----------
  const PROG = [['19 h', 'Pépé et Toto vont porter la bûche.'], ['19 h 30', 'Nous allons manger le gros souper.'], ['23 h', 'Nous allons partir à la messe.'],
    ['Minuit', 'Toto va mettre le petit Jésus dans la crèche.'], ['Minuit et demi', 'Nous allons chanter « Il est né le divin enfant ».']];
  function cardSVG(x, y, w, h) {
    let s = `<g transform="rotate(-2 ${x + w / 2} ${y + h / 2})"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="#fbf6e4" stroke="${INK}" stroke-width="4"/>`;  // the whole card is tilted, text included
    s += txt(x + w / 2, y + h * 0.13, 'Programme de la veillée', Math.round(h * 0.075), '#5a2a1a', `${HAND} font-weight="bold"`);
    s += `<line x1="${x + w * 0.2}" y1="${y + h * 0.17}" x2="${x + w * 0.8}" y2="${y + h * 0.17}" stroke="#5a2a1a" stroke-width="2"/>`;
    PROG.forEach(([t, line], i) => {
      const yy = y + h * (0.29 + i * 0.15);
      s += `<text x="${x + w * 0.05}" y="${yy}" font-size="${Math.round(h * 0.05)}" fill="#1d3d6b" ${HAND} font-weight="bold">${t}</text>`;
      const fit = line.length > 40 ? ` textLength="${(w * 0.6).toFixed(0)}" lengthAdjust="spacingAndGlyphs"` : '';  // only squeeze the longest line
      s += `<text x="${x + w * 0.36}" y="${yy}" font-size="${Math.round(h * 0.048)}" fill="#1d3d6b" ${HAND}${fit}>${line}</text>`;
    });
    return s + '</g>';
  }
  const cardOverlay = () => `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.45)"/>` + g(cardSVG(170, 70, 660, 400), 'class="hot" data-w="programme"');

  // ---------- places ----------
  function gare(R) {
    const bg = artBg(R), BG = B('gare_aubagne');
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 300, '#3f7fd0', 'stroke="none"') + path('M520 300 L640 120 L700 170 L760 110 L860 300 Z', '#d9d2c0');
      s += rect(0, 120, 380, 300, '#e9c98a') + [40, 140, 240, 320].map(x => rect(x, 220, 40, 70, '#4f7a4a')).join('');
      s += rect(-5, 420, 1010, 150, '#c9c0ae', 'stroke="none"');
      [880, 940].forEach(x => { s += path(`M${x} 420 q-30 -120 20 -260 q10 100 -20 260 Z`, '#1e2a1e'); });
    }
    const SG = BG.sign || [80, 101, 260, 45];
    if (!bg) s += rect(SG[0], SG[1], SG[2], SG[3], '#f6f6f2', 'stroke="#1d3d6b" stroke-width="5"');
    if (R.sign && BG.signQuad && bg) {  // the enamel board is seen at an angle: lay the name on its four corners (affine fit: mean of opposite edges)
      const [TL, TR, BR, BL] = BG.signQuad, W = 200, H = 100;
      const ex = [((TR[0] - TL[0]) + (BR[0] - BL[0])) / 2 / W, ((TR[1] - TL[1]) + (BR[1] - BL[1])) / 2 / W];
      const ey = [((BL[0] - TL[0]) + (BR[0] - TR[0])) / 2 / H, ((BL[1] - TL[1]) + (BR[1] - TR[1])) / 2 / H];
      const ox = (TL[0] + BL[0]) / 2 - ey[0] * H / 2, oy = (TL[1] + BL[1]) / 2 - ey[1] * H / 2;
      const m = `matrix(${ex[0].toFixed(4)} ${ex[1].toFixed(4)} ${ey[0].toFixed(4)} ${ey[1].toFixed(4)} ${ox.toFixed(1)} ${oy.toFixed(1)})`;
      s += g(`<path d="M${TL} L${TR} L${BR} L${BL} Z" fill="transparent"/>` + `<g transform="${m}">` + txt(W / 2, H * 0.7, R.sign, 58, '#1d3d6b', `font-family="Georgia, serif" font-weight="bold" letter-spacing="3" textLength="${W * 0.84}" lengthAdjust="spacingAndGlyphs"`) + '</g>', 'class="hot" data-w="panneau"');
    } else if (R.sign) s += g(`<rect x="${SG[0]}" y="${SG[1]}" width="${SG[2]}" height="${SG[3]}" fill="transparent"/>` + txt(SG[0] + SG[2] / 2, SG[1] + SG[3] * 0.72, R.sign, Math.round(SG[3] * 0.62), '#1d3d6b', `font-family="Georgia, serif" font-weight="bold" letter-spacing="3" textLength="${(SG[2] * 0.82).toFixed(0)}" lengthAdjust="spacingAndGlyphs"`), 'class="hot" data-w="panneau"');
    s += people(R, { ISI: 300, TOT: 470, TIT: 650 }, 548);
    return s + wind(R.wind);
  }

  function bellsOverlay(n) {  // the strokes of the bell, counted by the engine (true = midnight, twelve)
    n = n === true ? 12 : n;
    let r = `<g pointer-events="none"><rect x="400" y="20" width="200" height="70" rx="12" fill="rgba(251,247,234,.92)" stroke="${INK}" stroke-width="3"/>` + path('M430 70 Q430 34 450 30 Q470 34 470 70 Z', GOLD) + circ(450, 74, 5, GOLD);
    for (let i = 0; i < n; i++) r += `<circle cx="${492 + (i % 6) * 17}" cy="${42 + Math.floor(i / 6) * 22}" r="6" fill="${GOLD}" stroke="${INK}" stroke-width="1.5"/>`;
    return r + '</g>';
  }

  function mas(R) {
    const bg = artBg(R), BM = B('mas');
    let s = bg || '';
    if (!bg) {
      const night = R.light === 'nuit', eve = R.light === 'soir';
      s += rect(-5, -5, 1010, 460, night ? '#5a4632' : eve ? '#c99a62' : '#e2b878', 'stroke="none"');
      for (let x = 0; x < 1000; x += 110) s += rect(x, 0, 24, 30, '#5a3a22');
      s += g(rect(0, 200, 200, 240, '#b8ab96') + rect(20, 235, 160, 190, night ? '#3a1a0a' : '#2a1a10') + path('M60 420 q40 -60 80 0', night ? '#c8401a' : '#e8701a'), 'class="hot" data-w="cheminee"');
      s += g(rect(180, 280, 100, 157, '#a8823a'), 'class="hot" data-w="fauteuil"');
      s += g(rect(330, 280, 300, 22, '#fbf7ea') + rect(345, 302, 14, 70, '#6b4b2e') + rect(600, 302, 14, 70, '#6b4b2e'), 'class="hot" data-w="table"');
      s += g(rect(500, 67, 80, 134, night ? '#10142a' : eve ? '#2a3a7a' : '#5a9ae0') + path('M540 200 q-14 -60 6 -120 q8 60 -6 120 Z', '#1e2a1e'), 'class="hot" data-w="fenetre"');
      s += g(rect(630, 190, 130, 213, '#7a4a2a') + rect(645, 205, 100, 60, '#c9a46a'), 'class="hot" data-w="creche"');
      s += rect(-5, 448, 1010, 120, '#b8583a', 'stroke="none"');
      s += treePlaceholder();
      const SB = BM.box || [800, 370, 130, 78];
      s += rect(SB[0], SB[1], SB[2], SB[3], '#7a5232') + rect(SB[0] + SB[2] / 2 - 6, SB[1] + 20, 12, 16, '#222');
    }
    const CK = BM.clock || [440, 90, 35];
    if (!bg) s += circ(CK[0], CK[1], CK[2], '#fbf7ea');
    s += g(`<circle cx="${CK[0]}" cy="${CK[1]}" r="${CK[2]}" fill="transparent"/>` + hands(CK[0], CK[1], CK[2], R.time), 'class="hot" data-w="horloge" data-time="1"');
    const [tcx, tty, tby, thw] = TREE();
    s += g(`<path d="M${tcx} ${tty} L${tcx + thw} ${tby} L${tcx - thw} ${tby} Z" fill="transparent"/>` + treeOverlay(R), 'class="hot" data-w="sapin" data-o="sapin"');
    const SB = BM.box || [800, 370, 130, 78];
    s += hotRect(SB, 'data-w="coffre" data-o="coffre"');
    s += people(R, { TOT: 120, PEP: 230, CLA: 330, GTN: 430, MIR: 525, TIT: 615, ISI: 40 }, 548);
    if (R.card) s += cardOverlay();
    if (R.dessertsZoom) s += dessertsOverlay(R.dessertsZoom, R.light === 'nuit');
    if (R.bells) s += bellsOverlay(R.bells);
    return s;
  }

  function atelier(R) {
    const bg = artBg(R);
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 460, '#ece6da', 'stroke="none"');
      s += g(rect(0, 45, 380, 360, '#8a6a42') + [80, 170, 260, 350].map(y => rect(10, y, 360, 10, '#6b4b2e')).join('') +
        [30, 80, 130, 180, 230, 280, 330].map((x, i) => rect(x, 60 + (i % 3) * 90, 14, 28, ['#c84a2a', '#3a6bb0', '#e8c040', '#7a9a4a'][i % 4])).join(''), 'class="hot" data-w="santon"');
      s += g(rect(360, 325, 360, 30, '#7a5232') + rect(380, 355, 16, 90, '#6b4b2e') + rect(690, 355, 16, 90, '#6b4b2e') + ell(450, 318, 30, 12, '#9a9a8e'), 'class="hot" data-w="argile"');
      s += g(rect(760, 230, 140, 12, '#6b4b2e') + path('M800 230 Q795 140 830 110 Q865 140 860 230 Z', '#f8f6ee'), 'class="hot" data-w="drap"');
      s += rect(-5, 448, 1010, 120, '#b8a48a', 'stroke="none"');
    }
    s += people(R, { ISI: 120, TOT: 260, PEP: 420, MIR: 540, CLA: 650, GTN: 760 }, 548);
    return s;
  }

  function eglise(R) {
    const bg = artBg(R), BE = B('eglise_village');
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 460, '#efe4c8', 'stroke="none"');
      for (let i = 0; i < 40; i++) s += `<circle cx="${(i * 97) % 1000}" cy="${60 + (i * 53) % 220}" r="3" fill="#ffd25a"/>`;
      s += g(rect(0, 123, 140, 325, '#5a3a22') + rect(20, 140, 100, 300, '#10142a'), 'class="hot" data-w="porte"');
      s += rect(-5, 448, 1010, 120, '#b8ab96', 'stroke="none"');
      s += g(rect(580, 250, 420, 200, '#c9a46a') + path('M600 250 L790 150 L980 250 Z', '#8a6a42'), 'class="hot" data-w="creche"');
    }
    const BN = BE.bench || [140, 370, 220, 18];
    if (!bg) s += g(rect(BN[0], BN[1], BN[2], BN[3], '#7a5232') + rect(BN[0] + 6, BN[1] + BN[3], 12, 60, '#6b4b2e') + rect(BN[0] + BN[2] - 18, BN[1] + BN[3], 12, 60, '#6b4b2e'), 'class="hot" data-w="banc"');
    else s += hotRect([BN[0], BN[1] - 20, BN[2], BN[3] + 40], 'data-w="banc"');
    if (R.shawl) {  // Clarisse's thick white wool shawl, folded on the empty back pew
      // a folded white wool shawl lying flat on the seat, one end hanging over the front edge with a fringe
      const x = BN[0] + BN[2] * 0.5, y = BN[1], k = 1.35;
      s += g(`<g transform="translate(${x} ${y}) scale(${k}) translate(${-x} ${-y})">` + path(`M${x - 40} ${y - 4} L${x + 34} ${y - 9} Q${x + 42} ${y - 6} ${x + 38} ${y + 1} L${x - 38} ${y + 5} Q${x - 46} ${y + 1} ${x - 40} ${y - 4} Z`, '#fbfbf4', 'stroke-width="2.2"') +
        path(`M${x - 6} ${y + 2} L${x + 22} ${y} L${x + 24} ${y + 26} L${x - 4} ${y + 28} Z`, '#f2f0e6', 'stroke-width="2.2"') +
        [-2, 4, 10, 16, 22].map(d => `<line x1="${x + d}" y1="${y + 28}" x2="${x + d}" y2="${y + 36}" stroke="${INK}" stroke-width="1.3"/>`).join('') + '</g>', 'class="hot" data-w="chale"');
    }
    const MG = BE.manger || [820, 340, 120, 50];
    s += hotRect(MG, 'data-w="creche"');
    if (R.jesus === 'creche' && has('PROP-jesus4')) {
      const a = has('PROP-jesus4'), [jx, jb, jw] = BE.jesus || [MG[0] + MG[2] / 2, MG[1] + MG[3] * 0.62, MG[2] * 0.7];
      s += g(img('PROP-jesus4', jx, jb, jw * a.h / a.w), 'class="hot" data-w="creche"');
    } else if (R.jesus === 'creche') {
      const x = MG[0] + MG[2] / 2, y = MG[1] + MG[3] * 0.45;
      s += g(ell(x, y, 22, 11, '#f6f2e6') + circ(x + 16, y - 4, 8, SKIN) + path(`M${x - 18} ${y - 2} q18 -8 34 0`, 'none', 'stroke-width="1.5"'), 'class="hot" data-w="creche"');
    }
    if (R.bells) s += bellsOverlay(R.bells);
    s += people(R, { CLA: 230, GTN: 90, TIT: 430, ISI: 560, TOT: 340, MIR: 700 }, 548);
    if (R.lamb === 'run') {
      const ax = (B('eglise_village').lamb || [300, 540, 110]);
      s += has('POSE-AGN-run') ? g(img('POSE-AGN-run', ax[0], ax[1], ax[2]), 'class="hot" data-w="agneau"')
        : g(ell(ax[0], ax[1] - 40, 40, 26, '#fbfbf6') + circ(ax[0] - 40, ax[1] - 56, 14, '#fbfbf6') + [-24, -8, 10, 26].map(d => rect(ax[0] + d, ax[1] - 20, 6, 20, INK)).join(''), 'class="hot" data-w="agneau"');
    }
    return s;
  }

  function oliviers(R) {
    const bg = artBg(R);
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 330, '#0e1a3a', 'stroke="none"');
      for (let i = 0; i < 60; i++) s += `<circle cx="${(i * 89) % 1000}" cy="${(i * 37) % 300}" r="${1 + (i % 3)}" fill="#f6efc4"/>`;
      s += rect(-5, 320, 1010, 250, '#2a3a2e', 'stroke="none"') + path('M300 560 Q480 420 520 330 L560 330 Q600 430 760 560 Z', '#8a8a78');
      s += g(rect(650, 258, 140, 56, '#3a3326') + rect(680, 274, 14, 14, '#ffd25a') + rect(740, 274, 14, 14, '#ffd25a'), 'class="hot" data-w="mas"');
      [80, 200, 860, 950].forEach((x, i) => { s += g(ell(x, 330 - (i % 2) * 20, 50, 34, '#6a7a6a'), 'class="hot" data-w="oliviers"'); });
    }
    s += people(R, { ISI: 140, CLA: 280, GTN: 420, MIR: 560, TIT: 720, TOT: 860 }, 548);
    return s + wind(R.wind);
  }

  function fin4(R) {
    const bg = artBg(R); if (bg) return bg;
    let s = rect(-5, -5, 1010, 570, '#e2b878', 'stroke="none"') + rect(80, 220, 520, 260, '#7a4a2a') + rect(100, 240, 480, 140, '#c9a46a');
    s += figure('ISI', 760, 540, {}) + figure('TOT', 880, 540, { standing: true });
    s += `<g transform="translate(300 380) scale(.32)">${CHAR4.ISI({})}</g>`;
    return s;
  }

  function render(R) {
    const inner = { gare_aubagne: gare, mas, atelier4: atelier, eglise_village: eglise, oliviers, fin4, fin4b: fin4 }[R.place] || mas;
    return `<svg viewBox="0 0 1000 560" xmlns="http://www.w3.org/2000/svg" class="scene-svg" role="img">${inner(R)}<rect x="2" y="2" width="996" height="556" fill="none" stroke="${INK}" stroke-width="6"/></svg>`;
  }

  // ---------- close-ups (investigation) ----------
  const HUB_R = () => (window.CASE && window.CASE.investigation && window.CASE.investigation.render) || { place: 'mas', light: 'nuit', baubles: 12, candles: 12, star: true, key: true };
  function crop(R, box, extra = '') {  // the scene's own background + overlays, zoomed on one region (so the close-up always matches the scene)
    let [x, y, w, h] = box;
    x = Math.max(0, Math.min(1000 - w, x)); y = Math.max(0, Math.min(560 - h, y));  // stay inside the picture
    const bg = artBg(R) || (R.place === 'mas' ? mas(Object.assign({}, R, { who: [] })) : '');
    return `<svg viewBox="${x} ${y} ${w} ${h}" xmlns="http://www.w3.org/2000/svg">${bg}${extra}</svg>`;
  }
  function paperHTML(title, lines, foot) {
    return `<div class="paper" style="font-family: 'Comic Sans MS', 'Chalkboard SE', cursive"><div class="pp-head" style="font-size:24px">${title}</div>` +
      `<div style="font-size:20px; line-height:1.7; margin-top:10px">${lines.join('<br>')}</div>${foot ? `<div style="text-align:right; margin-top:12px; font-size:17px">${foot}</div>` : ''}</div>`;
  }
  function closeup(id, side) {
    const W = 'viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg"';
    const R = Object.assign({}, HUB_R());
    if (id === 'sapin') {
      const [cx, ty, by, hw] = TREE();
      const h = (by - ty) + 40, w = h * 600 / 380;
      return crop(R, [cx - w / 2, ty - 20, w, h], treeOverlay(R));
    }
    if (id === 'coffre' && side === 'locked') {
      const SB = B('mas').box || [800, 370, 130, 78];
      const w = SB[2] * 2.2, h = w * 380 / 600;
      return crop(R, [SB[0] + SB[2] / 2 - w / 2, SB[1] + SB[3] / 2 - h / 2 - 10, w, h], '');
    }
    if (id === 'coffre') {  // the open strongbox: three bundles of notes (counted here, never in art) and the empty place of the account book
      let s = `<svg ${W}><rect width="600" height="380" fill="#3a2a1a"/>` +
        `<rect x="40" y="40" width="520" height="300" rx="8" fill="#5a4632" stroke="${INK}" stroke-width="5"/>` +
        `<rect x="62" y="62" width="476" height="256" fill="#2a1e14" stroke="${INK}" stroke-width="3"/>`;
      for (let i = 0; i < 3; i++) {
        const x = 84 + i * 104, y = 150;
        for (let k = 3; k >= 0; k--) s += `<rect x="${x + k * 2}" y="${y - k * 4}" width="88" height="130" rx="3" fill="#cfd8b8" stroke="#55603a" stroke-width="1.5"/>`;
        s += `<rect x="${x}" y="${y}" width="88" height="130" rx="3" fill="#dfe6c6" stroke="${INK}" stroke-width="2"/><text x="${x + 44}" y="${y + 40}" font-size="26" text-anchor="middle" fill="#55603a" font-weight="bold">100</text>` +
          `<rect x="${x - 4}" y="${y + 66}" width="96" height="26" fill="#fbf7ea" stroke="${INK}" stroke-width="2"/><text x="${x + 44}" y="${y + 85}" font-size="17" text-anchor="middle" fill="#8a2a22" font-weight="bold">1 000 F</text>`;
      }
      s += `<rect x="408" y="96" width="112" height="170" rx="4" fill="#3a2c1e" stroke="#c9a46a" stroke-width="3" stroke-dasharray="10 7"/>` +
        `<text x="464" y="196" font-size="64" text-anchor="middle" fill="#c9a46a" ${HAND}>?</text></svg>`;
      return s;
    }
    if (id === 'cheminee') return `<svg ${W}><rect width="600" height="380" fill="#2a1a12"/><ellipse cx="300" cy="330" rx="260" ry="40" fill="#5a2a12"/>` +
      `<path d="M150 120 L230 92 L310 110 L380 86 L450 118 L470 200 L430 262 L360 250 L300 282 L220 258 L160 270 L130 200 Z" fill="#efe4c8" stroke="${INK}" stroke-width="3"/>` +
      `<path d="M150 120 L230 92 L310 110 L380 86 L450 118 L470 200 L430 262 L360 250 L300 282 L220 258 L160 270 L130 200 Z" fill="none" stroke="#3a1a0a" stroke-width="16" opacity=".55"/>` +
      [130, 168, 206, 244].map(y => `<line x1="150" y1="${y}" x2="455" y2="${y}" stroke="#9db4c8" stroke-width="1.5"/>`).join('') +
      `<line x1="196" y1="104" x2="196" y2="266" stroke="#d07070" stroke-width="2"/>` +
      `<text x="210" y="160" font-size="22" fill="#1d3d6b" ${HAND}>… décembre 1934</text>` +
      `<text x="304" y="214" font-size="27" fill="#1d3d6b" text-anchor="middle" ${HAND} font-weight="bold">Total : 8 000 francs</text></svg>`;
    if (id === 'desserts') { const art = dessertsArt(12, R.light === 'nuit'); if (art) return `<svg viewBox="${TABLE_VIEW}" xmlns="http://www.w3.org/2000/svg">${art}</svg>`; }
    if (id === 'desserts') return `<svg viewBox="200 150 600 260" xmlns="http://www.w3.org/2000/svg"><rect x="200" y="150" width="600" height="260" fill="#c9a46a"/>${dessertsTable(12, 230, 190, 540)}</svg>`;
    if (id === 'programme') return `<svg ${W}><rect width="600" height="380" fill="#c9a46a"/>${cardSVG(30, 25, 540, 330)}</svg>`;
    if (id === 'bouteille') return `<svg ${W}><rect width="600" height="380" fill="#efe4c8"/>` +
      `<rect x="255" y="40" width="90" height="40" rx="6" fill="#5a3a22" stroke="${INK}" stroke-width="3"/><path d="M240 90 Q240 80 260 80 L340 80 Q360 80 360 90 L370 330 Q370 345 355 345 L245 345 Q230 345 230 330 Z" fill="#cfe2e8" stroke="${INK}" stroke-width="3" opacity=".9"/>` +
      `<path d="M236 112 L364 112 L369 330 Q369 342 355 342 L245 342 Q231 342 231 330 Z" fill="#7aa0b0" opacity=".7"/>` +
      `<line x1="352" y1="100" x2="392" y2="100" stroke="${INK}" stroke-width="3" stroke-dasharray="6 4"/><text x="398" y="106" font-size="18" fill="${INK}" ${HAND}>neuve</text>` +
      [100, 112, 124, 136].map(y => `<line x1="216" y1="${y}" x2="232" y2="${y}" stroke="${INK}" stroke-width="2"/>`).join('') +
      `<text x="210" y="96" font-size="15" fill="${INK}" text-anchor="end" ${HAND}>1 trait = 5 gouttes</text>` +
      `<line x1="364" y1="112" x2="392" y2="124" stroke="#1d3d6b" stroke-width="2"/><text x="398" y="132" font-size="18" fill="#1d3d6b" ${HAND}>− 5 gouttes</text>` +
      `<rect x="200" y="150" width="200" height="84" fill="#fbf7ea" stroke="${INK}" stroke-width="2.5" rx="4"/><text x="300" y="182" font-size="22" text-anchor="middle" fill="${INK}" ${HAND}>Gouttes</text><text x="300" y="215" font-size="19" text-anchor="middle" fill="#8a2a22" ${HAND} font-weight="bold">5 gouttes, le soir</text></svg>`;
    if (id === 'dessin' && has('PROP-dessin-toto')) {
      const a = has('PROP-dessin-toto'), D = (LAY.props || {}).dessin4 || { apex: [0.5, 0.12], baseY: 0.82, halfW: 0.22 };
      const [ax, ay] = [D.apex[0] * a.w, D.apex[1] * a.h], H = (D.baseY - D.apex[1]) * a.h, hw = D.halfW * a.w, r = a.w * 0.019;
      let s = `<svg viewBox="0 0 ${a.w} ${a.h}" xmlns="http://www.w3.org/2000/svg"><image href="${a.src}" width="${a.w}" height="${a.h}"/>`;
      BAUBLE_SLOTS.forEach(([u, v], i) => {  // wax-crayon baubles: a yellow disc, a wobbly orange ring
        const x = ax + u * hw * v, y = ay + H * v, w = (i % 3 - 1) * r * 0.12;
        s += `<circle cx="${x}" cy="${y}" r="${r}" fill="#f6cc22" opacity=".92"/><ellipse cx="${x + w}" cy="${y - w}" rx="${r * 1.04}" ry="${r * 0.97}" fill="none" stroke="#d9861a" stroke-width="${r * 0.32}" stroke-linecap="round" opacity=".9"/>`;
      });
      return s + `<text x="${a.w * 0.13}" y="${a.h * 0.9}" font-size="${a.h * 0.07}" fill="#3e7cc2" text-anchor="middle" ${HAND}>Toto</text></svg>`;
    }
    if (id === 'dessin') {  // Toto's crayon drawing: the tree with twelve baubles
      let s = `<svg ${W}><rect width="600" height="380" fill="#fbf7ea"/><rect x="20" y="20" width="560" height="340" fill="#fffdf6" stroke="#c8c0aa" stroke-width="2"/>`;
      s += `<path d="M300 40 L420 320 L180 320 Z" fill="#3f9a4a" stroke="#2a6a2a" stroke-width="5" stroke-linejoin="round" opacity=".9"/><rect x="285" y="320" width="30" height="30" fill="#7a4a2a"/>`;
      BAUBLE_SLOTS.forEach(([u, v]) => { const x = 300 + u * 120 * v, y = 40 + 280 * v; s += `<circle cx="${x}" cy="${y}" r="11" fill="#f2c41a" stroke="#c89a10" stroke-width="3"/>`; });
      s += starPath(300, 40, 22) + `<text x="470" y="350" font-size="22" fill="#3e7cc2" ${HAND}>Toto</text></svg>`;
      return s;
    }
    if (id === 'ruban') return `<svg ${W}><rect width="600" height="380" fill="#efe4c8"/><path d="M120 60 Q300 200 300 300 L308 310 L296 316 Q260 200 100 80 Z" fill="${RIB}" stroke="${INK}" stroke-width="3"/>` +
      `<path d="M480 60 Q330 180 320 300 L330 312 L318 318 Q330 190 500 80 Z" fill="${RIB}" stroke="${INK}" stroke-width="3"/><path d="M300 300 l16 -6" stroke="${INK}" stroke-width="3"/></svg>`;
    if (id === 'santon') {  // under the cloth in the workshop: the clay santon of the inspector (cut from the last picture, PROP-santon-isi)
      const a = has('PROP-santon-isi');
      if (a) return `<img class="closeup-img" src="${a.src}" alt="">`;
      return `<svg ${W}><rect width="600" height="380" fill="#3a2a1a"/><g transform="translate(300 330) scale(.95)">${CHAR4.ISI({})}</g></svg>`;
    }
    if (id === 'horloge') return `<svg ${W}><rect width="600" height="380" fill="#efe4c8"/>${L.clock(300, 190, 140, R.time || '1h00').replace('class="hot"', '')}</svg>`;
    return '';
  }

  function portrait(id) {
    const pa = has('PORTRAIT-' + id);
    if (pa) return `<img class="portrait" src="${pa.src}" alt="">`;
    const fn = CHAR4[id]; if (!fn) return '';
    const top = { ISI: -252, TOT: -126, PEP: -176, CLA: -216, GTN: -206, MIR: -190, TIT: -206 }[id] || -190;
    return `<svg viewBox="-60 ${top} 120 120" xmlns="http://www.w3.org/2000/svg" class="portrait">${fn({})}</svg>`;
  }

  window.ART = { render, closeup, portrait, figure, has };
})();
