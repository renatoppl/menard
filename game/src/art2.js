/* ==========================================================================
   CASE 2 SCENES — Les Perles de Madame (Saint-Malo, August 1934)
   Loaded after game/src/art.js (shared helpers in window.ART_LIB) and replaces window.ART.
   Same contract as case 1:
     data-w="<word key>"   → tap names the word
     data-c="<char id>"    → tap names the character
     data-o="<object id>"  → in investigation mode, opens the close-up
   Clue-critical facts are drawn by the engine from state, never baked into art:
     the frame and placement of Lucien's painting (the oil paintings PAINT-jour / PAINT-nuit were checked by eye: sand all
     round the fort, lamp unlit), the lighthouse light on the terrace (R.phare),
     the jewel box shut or empty (R.box: two drawings of the same box, chosen by state), the tide-board times (R.board, R.beachBoard), clock hands (R.time).
   ========================================================================== */
(function () {
  const L = window.ART_LIB;
  const { INK, SKIN, S, g, rect, circ, ell, path, txt, img, has, hotRect, hands, rain, eyes, brows, mouth, LAY } = L;
  const P = LAY.props || {};

  // ---------- placeholder figures for the new cast (real art replaces them as it arrives) ----------
  const head = (hy, r, o, extra = '') => circ(0, hy, r, SKIN) + eyes(hy, r, o.asleep, extra.includes('glasses')) + brows(hy, r) + mouth(hy, r, o.speaking ? 'o' : '');
  const CHAR2 = Object.assign({}, L.CHAR, {
    KER(o) { // old lady: striped dress + huge straw hat by day, navy dressing gown at night; cane
      const hy = -136, r = 24;
      if (o.pose === 'night') return rect(-30, -110, 60, 110, '#24365e', 'rx="14"') + `<line x1="40" y1="-60" x2="46" y2="0" ${S} stroke-width="5"/>` + head(hy, r, o, 'glasses') + path(`M-22 ${hy - 8} Q0 ${hy - 34} 22 ${hy - 8}`, '#f4f4f4');
      let st = ''; for (let y = -100; y < 0; y += 14) st += `<line x1="-30" y1="${y}" x2="30" y2="${y}" stroke="#2f4f7a" stroke-width="5"/>`;
      return rect(-30, -110, 60, 110, '#f4f0e6', 'rx="14"') + st + rect(-30, -110, 60, 110, 'none', 'rx="14"') +
        `<line x1="40" y1="-60" x2="46" y2="0" ${S} stroke-width="5"/>` + head(hy, r, o, 'glasses') +
        ell(0, hy - r + 4, 56, 10, '#e8d08a') + path(`M-26 ${hy - r + 4} Q-22 ${hy - r - 22} 0 ${hy - r - 22} Q22 ${hy - r - 22} 26 ${hy - r + 4} Z`, '#e8d08a') + rect(-26, hy - r - 2, 52, 6, '#2f4f7a', 'stroke-width="2"');
    },
    LUC(o) { // painter: blue smock with paint dots, red neckerchief, black beret, thin moustache
      const hy = -150, r = 23;
      const dots = [[-14, -96, '#d94a3a'], [10, -80, '#e8c83a'], [-6, -60, '#3f9a4a'], [16, -40, '#d94a3a'], [-18, -30, '#7a4ab0']].map(([x, y, c]) => `<circle cx="${x}" cy="${y}" r="3" fill="${c}"/>`).join('');
      return rect(-32, -124, 64, 124, '#5b86c2', 'rx="12"') + dots + path('M-12 -124 L0 -108 L12 -124 Z', '#d33a2c') +
        circ(0, hy, r, SKIN) + eyes(hy, r) + brows(hy, r) + path(`M-12 ${hy + 9} q12 -6 24 0`, 'none', 'stroke-width="3"') +
        ell(-4, hy - r + 2, 28, 9, '#1e1e1e') + circ(-4, hy - r - 6, 3, '#1e1e1e');
    },
    BRU(o) { // navy blazer, white trousers, straw boater, goatee
      const hy = -156, r = 24;
      const hat = ell(0, hy - r + 2, 36, 7, '#e8d08a') + rect(-20, hy - r - 16, 40, 18, '#e8d08a', 'rx="2"') + rect(-20, hy - r - 6, 40, 5, '#28344a', 'stroke-width="1.5"');
      return rect(-32, -128, 64, 128, '#28344a', 'rx="10"') + path('M-10 -128 L0 -112 L10 -128', '#f4f0e6') +
        rect(-40, -106, 12, 80, '#28344a', 'rx="6"') + rect(28, -106, 12, 80, '#28344a', 'rx="6"') +
        head(hy, r, o) + path(`M-6 ${hy + 14} L0 ${hy + 30} L6 ${hy + 14} Z`, '#2a2a2a') + hat;
    },
    MAI(o) { // black dress, white apron, white lace coiffe
      const hy = -132, r = 25;
      return rect(-34, -106, 68, 106, '#2b2b2b', 'rx="16"') + rect(-22, -84, 44, 80, '#fbf7ea', 'rx="6"') +
        circ(0, hy, r, '#f2c4a8') + eyes(hy, r) + brows(hy, r) + mouth(hy, r) + rect(-16, hy - r - 26, 32, 30, '#fbf7ea', 'rx="8"');
    },
    LOI(o) { // lifeguard: striped vest, white trousers, whistle
      const hy = -150, r = 24;
      let st = ''; for (let y = -116; y < -60; y += 12) st += `<line x1="-30" y1="${y}" x2="30" y2="${y}" stroke="#1d3d6b" stroke-width="5"/>`;
      return rect(-30, -124, 60, 124, '#f6f3ea', 'rx="10"') + st + rect(-30, -124, 60, 124, 'none', 'rx="10"') +
        circ(0, hy, r, '#d9a47c') + eyes(hy, r) + brows(hy, r) + mouth(hy, r) + path(`M-24 ${hy - 6} Q-20 ${hy - 32} 0 ${hy - 30} Q20 ${hy - 32} 24 ${hy - 6} Q0 ${hy - 16} -24 ${hy - 6} Z`, '#3a2a1a') +
        `<line x1="0" y1="${hy + r}" x2="10" y2="-100" stroke="#c79a3a" stroke-width="2"/>` + circ(10, -96, 5, '#c79a3a');
    },
    LEB(o) { // gendarme: dark tunic, kepi, big moustache, round belly
      const hy = -150, r = 26;
      return ell(0, -64, 46, 64, '#1d2a44') + circ(0, hy, r, SKIN) + eyes(hy, r) + brows(hy, r) + path(`M-22 ${hy + 10} q11 -10 22 0 q11 -10 22 0 q-11 8 -22 2 q-11 6 -22 -2 Z`, '#2a2a2a') +
        rect(-20, hy - r - 22, 40, 26, '#1d2a44', 'rx="3"') + rect(-20, hy - r - 6, 40, 4, '#d9b44a', 'stroke-width="1"') + path(`M-24 ${hy - r + 2} l48 0 l-4 6 l-40 0 Z`, INK);
    },
    PER(o) { // parrot on a perch
      return `<line x1="0" y1="0" x2="0" y2="-120" stroke="#7a5232" stroke-width="7"/><line x1="-30" y1="-120" x2="30" y2="-120" stroke="#7a5232" stroke-width="7"/>` +
        ell(0, -150, 20, 30, '#3f9a4a') + circ(0, -186, 15, '#e8c83a') + `<circle cx="5" cy="-189" r="3" fill="${INK}"/>` + path('M12 -186 q10 2 6 12 q-6 -2 -8 -6 Z', '#333') + path('M-6 -124 l-6 30 l12 -6 Z', '#2f6f9a');
    }
  });
  const LEGS = { ISI: 96, TOT: 44, KER: 56, LUC: 80, BRU: 82, MAI: 58, LOI: 80, LEB: 76 };
  const TROUSER = { ISI: '#3b3f44', TOT: '#2b3a55', KER: '#f4f0e6', LUC: '#6f86a8', BRU: '#f6f3ea', MAI: '#2b2b2b', LOI: '#f6f3ea', LEB: '#1d2a44' };
  function figure(id, x, y, opts = {}) {
    const fn = CHAR2[id]; if (!fn) return '';
    let body = fn(opts);
    if (opts.standing && id !== 'PER') {
      const Lg = LEGS[id] || 70;
      body = rect(-22, -Lg, 18, Lg, TROUSER[id] || '#444', 'rx="4"') + rect(4, -Lg, 18, Lg, TROUSER[id] || '#444', 'rx="4"') +
        ell(-13, -4, 15, 7, INK) + ell(13, -4, 15, 7, INK) + `<g transform="translate(0 ${-Lg})">${body}</g>`;
    }
    return `<g class="char${opts.speaking ? ' speaking' : ''}" data-c="${id}" transform="translate(${x} ${y}) scale(${opts.scale || 1})">${body}</g>`;
  }

  // ---------- poses ----------
  // Everyone stands in case 2. Isidore holds his open umbrella (as a parasol!) when R.umbrella; Toto has his bucket
  // on the beach and at the fort; the parrot sits on its perch. R.pose = { KER: 'night', LUC: 'paint' } etc. from set-steps.
  function basePose(id, R) {
    if (id === 'PER') return 'perch';
    if (id === 'ISI' && R.umbrella) return 'umbrella';
    if (id === 'TOT' && (R.place === 'plage' || R.place === 'fort')) return 'beach';
    if (id === 'LOI' && (R.place === 'terrasse' || R.place === 'villa')) return 'soir';  // off duty at the villa: no whistle
    return 'standing';
  }
  function person(id, R, x, y, scale) {
    const base = basePose(id, R), want = (R.pose || {})[id] || base;
    const pose = [want, base, 'standing'].find(k => has(`POSE-${id}-${k}`));
    const pl = (LAY.characters || {})[R.place];
    const cls = 'char' + (R.speaking === id ? ' speaking' : '');
    if (pose && pl && pl.x[id] != null) {
      const dy = ((pl.dy || {})[id]) || 0, h = ((pl.hPose || {})[`${id}-${pose}`]) || pl.h[id];
      const x = ((pl.xPose || {})[`${id}-${pose}`]) ?? pl.x[id];  // a pose may stand elsewhere (e.g. Loïc facing Le Bihan)
      const flip = (pl.flip || []).includes(id) ? ` transform="translate(${2 * x} 0) scale(-1 1)"` : '';  // mirrored: faces the other way
      return `<g class="${cls}" data-c="${id}"${flip}>${img(`POSE-${id}-${pose}`, x, pl.y + dy, h)}</g>`;
    }
    const px = pl && pl.x[id] != null ? pl.x[id] : x;
    return figure(id, px, pl ? pl.y : y, { standing: true, speaking: R.speaking === id, scale: scale || 1, pose: want });
  }
  function people(R, order, y, scale) {
    let s = '';
    const dy = ((LAY.characters || {})[R.place] || {}).dy || {};  // people further back (negative dy) are drawn first
    (R.who || []).map((id, i) => [id, i]).sort((a, b) => (dy[a[0]] || 0) - (dy[b[0]] || 0) || a[1] - b[1])
      .forEach(([id, i]) => { s += person(id, R, order[id] != null ? order[id] : 120 + i * 110, y, scale); });
    return s;
  }

  // ---------- engine-drawn text: tide boards ----------
  // A tide board shows either one time (a string) or the day's four times: { haute: '8 h 35 · 21 h 00', basse: '2 h 25 · 14 h 45' }.
  function fourLines(x, y, w, h, T, col, font) {
    const rows = [['MARÉE HAUTE', true], [T.haute, false], ['MARÉE BASSE', true], [T.basse, false]];
    return rows.map(([t, head], i) => txt(x + w / 2, y + h * (0.24 + i * 0.22), t, Math.round(h * (head ? 0.13 : 0.16)), col,
      `${font} ${head ? '' : 'font-weight="bold"'} textLength="${(w * (head ? 0.7 : 0.86)).toFixed(0)}" lengthAdjust="spacingAndGlyphs"`)).join('');
  }
  const CHALK = `font-family="'Comic Sans MS', 'Chalkboard SE', cursive"`;
  function chalkBoard(r, time, word, obj) {  // Madame's chalk tide board
    const [x, y, w, h] = r;
    let s = `<g class="hot" data-w="${word}"${obj ? ` data-o="${obj}"` : ''}>` + `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="transparent"/>`;
    if (time && typeof time === 'object') return s + fourLines(x, y, w, h, time, '#f4f1e6', CHALK) + '</g>';
    if (time) {
      s += txt(x + w / 2, y + h * 0.38, 'MARÉE HAUTE', Math.round(h * 0.2), '#f4f1e6', `font-family="'Comic Sans MS', 'Chalkboard SE', cursive" letter-spacing="1" textLength="${(w * 0.8).toFixed(0)}" lengthAdjust="spacingAndGlyphs"`);
      s += txt(x + w / 2, y + h * 0.82, time, Math.round(Math.min(h * 0.36, w * 0.9 / (time.length * 0.56))), '#f4f1e6', `font-family="'Comic Sans MS', 'Chalkboard SE', cursive" font-weight="bold"`);
    }
    return s + '</g>';
  }
  function paintedBoard(r, time) {  // the lifeguard's white wooden board, dark-blue painted letters
    const [x, y, w, h] = r;
    let s = `<g class="hot" data-w="tableau"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="transparent"/>`;
    const Q = ((LAY.backgrounds || {}).plage || {}).boardQuad, blue = '#1d3d6b', bold = 'font-weight="bold"';
    if (Q && has('BG-plage')) {  // the tower turns its board slightly away from us: every line follows the board's edges
      const L4 = time && typeof time === 'object' ? [['MARÉE HAUTE', 0.24, 0.13, 0.7, ''], [time.haute, 0.46, 0.16, 0.86, bold], ['MARÉE BASSE', 0.68, 0.13, 0.7, ''], [time.basse, 0.9, 0.16, 0.86, bold]]
        : time ? [['MARÉE HAUTE', 0.4, 0.22, 0.84, bold], [time, 0.84, Math.min(0.34, w * 0.86 / (time.length * 0.56) / h), 0, bold]] : [];
      return s + L4.map(([t, v, size, share, extra]) => window.ART_LIB.quadText(Q, v, t, { size, share, fill: blue, extra })).join('') + '</g>';
    }
    if (time && typeof time === 'object') return s + fourLines(x, y, w, h, time, '#1d3d6b', '') + '</g>';
    if (time) {
      s += txt(x + w / 2, y + h * 0.4, 'MARÉE HAUTE', Math.round(h * 0.22), '#1d3d6b', `font-weight="bold" textLength="${(w * 0.84).toFixed(0)}" lengthAdjust="spacingAndGlyphs"`);
      s += txt(x + w / 2, y + h * 0.84, time, Math.round(Math.min(h * 0.34, w * 0.86 / (time.length * 0.56))), '#1d3d6b', 'font-weight="bold"');  // fits the panel
    }
    return s + '</g>';
  }

  // ---------- Lucien's painting (clue-critical: drawn by the engine, the same in every view) ----------
  // 'jour' = as painted at 15h00 on the beach; 'nuit' = the same canvas with a night sky and a moon painted over it.
  // Both keep the sand round the fort and the dark (unlit) lighthouse.
  function paintingSVG(kind, x, y, w, h, frame = true) {
    const night = kind === 'nuit';
    const X = f => (x + f * w).toFixed(1), Y = f => (y + f * h).toFixed(1), W = f => (f * w).toFixed(1), H = f => (f * h).toFixed(1);
    const sk = night ? '#1f2d5c' : '#9fd3ef', sea = night ? '#2a4a7c' : '#3f9fc4';
    let s = `<g class="painting">`;
    if (frame) s += `<rect x="${(x - w * 0.05).toFixed(1)}" y="${(y - h * 0.07).toFixed(1)}" width="${(w * 1.1).toFixed(1)}" height="${(h * 1.14).toFixed(1)}" fill="#b8893a" stroke="${INK}" stroke-width="3" rx="3"/>`;
    s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${sk}" stroke="${INK}" stroke-width="2"/>`;
    if (night) {
      s += `<circle cx="${X(0.78)}" cy="${Y(0.18)}" r="${H(0.09)}" fill="#f6efc4" stroke="${INK}" stroke-width="1.5"/>`;
      [[0.2, 0.12], [0.36, 0.2], [0.55, 0.08], [0.64, 0.24], [0.9, 0.3], [0.08, 0.28]].forEach(([a, b]) => { s += `<circle cx="${X(a)}" cy="${Y(b)}" r="${(w * 0.006).toFixed(1)}" fill="#f6efc4"/>`; });
    } else {
      s += `<circle cx="${X(0.82)}" cy="${Y(0.16)}" r="${H(0.08)}" fill="#ffd84a" stroke="${INK}" stroke-width="1.5"/>`;
    }
    s += `<rect x="${x}" y="${Y(0.42)}" width="${w}" height="${H(0.1)}" fill="${sea}"/>`;                 // far sea, behind the fort only
    s += `<path d="M${X(0)} ${Y(0.5)} Q${X(0.5)} ${Y(0.46)} ${X(1)} ${Y(0.5)} L${X(1)} ${Y(1)} L${X(0)} ${Y(1)} Z" fill="#e9c766"/>`;  // yellow sand everywhere in front
    [[0.12, 0.7], [0.4, 0.82], [0.7, 0.68], [0.85, 0.88]].forEach(([a, b]) => { s += `<path d="M${X(a)} ${Y(b)} q${W(0.05)} -${H(0.02)} ${W(0.1)} 0" fill="none" stroke="#c9a14a" stroke-width="2"/>`; });
    // walled town on the far left
    s += `<rect x="${X(0)}" y="${Y(0.34)}" width="${W(0.2)}" height="${H(0.13)}" fill="#b9a68a" stroke="${INK}" stroke-width="1.2"/>`;
    // the little lighthouse: white tower, red top, DARK lamp (no light)
    s += `<rect x="${X(0.24)}" y="${Y(0.2)}" width="${W(0.035)}" height="${H(0.27)}" fill="#f4f1e8" stroke="${INK}" stroke-width="1.2"/>`;
    s += `<rect x="${X(0.236)}" y="${Y(0.13)}" width="${W(0.043)}" height="${H(0.07)}" fill="#c9322a" stroke="${INK}" stroke-width="1.2"/>`;
    s += `<rect x="${X(0.247)}" y="${Y(0.145)}" width="${W(0.021)}" height="${H(0.04)}" fill="#2a2a2a"/>`;
    // Fort National on its rocks, standing on the sand
    s += `<path d="M${X(0.5)} ${Y(0.58)} q${W(0.12)} -${H(0.06)} ${W(0.3)} 0 Z" fill="#8a7a64" stroke="${INK}" stroke-width="1.2"/>`;
    s += `<rect x="${X(0.55)}" y="${Y(0.36)}" width="${W(0.2)}" height="${H(0.2)}" fill="#a8977c" stroke="${INK}" stroke-width="1.2"/>`;
    s += `<rect x="${X(0.6)}" y="${Y(0.29)}" width="${W(0.08)}" height="${H(0.08)}" fill="#a8977c" stroke="${INK}" stroke-width="1.2"/>`;
    // a painter's signature squiggle (no letters)
    s += `<path d="M${X(0.84)} ${Y(0.94)} q${W(0.02)} -${H(0.04)} ${W(0.04)} 0 t${W(0.04)} 0" fill="none" stroke="#7a3a2a" stroke-width="2"/>`;
    return s + '</g>';
  }
  function boardOverlay(time) {
    if (!time || typeof time !== 'object') return '';
    return `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.45)"/>` +
      `<rect x="290" y="110" width="420" height="300" rx="6" fill="#fbf7ea" stroke="#1d3d6b" stroke-width="10"/>` + fourLines(300, 120, 400, 280, time, '#1d3d6b', '');
  }
  function paintingArt(kind, x, y, w, h) {  // the approved oil painting in a gilt frame, or the SVG drawing
    const a = has('PAINT-' + kind);
    if (!a) return paintingSVG(kind, x, y, w, h);
    const f = Math.max(4, w * 0.045);
    return `<g class="painting"><rect x="${(x - f).toFixed(1)}" y="${(y - f).toFixed(1)}" width="${(w + 2 * f).toFixed(1)}" height="${(h + 2 * f).toFixed(1)}" fill="#b8893a" stroke="${INK}" stroke-width="3" rx="2"/>` +
      `<rect x="${(x - f * 0.35).toFixed(1)}" y="${(y - f * 0.35).toFixed(1)}" width="${(w + f * 0.7).toFixed(1)}" height="${(h + f * 0.7).toFixed(1)}" fill="none" stroke="#e2c070" stroke-width="${(f * 0.3).toFixed(1)}"/>` +
      `<image href="${a.src}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice"/>` +
      `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="${INK}" stroke-width="1.5"/></g>`;
  }
  function paintingOverlay(kind) {  // the "look" moment: the canvas held up big in front of the scene
    return `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.45)"/>` + paintingArt(kind, 230, 85, 540, 360);
  }

  // ---------- the jewel box ----------
  function jewelBox(state) {
    const [x, y, w] = P.box || [860, 330, 46], h = w * 0.45;
    let s = `<g class="hot" data-w="boite"${state === 'empty' ? ' data-o="boite"' : ''}>`;
    const art = state === 'empty' ? 'PROP-box-empty' : 'PROP-box-shut';
    if (has(art)) return s + img(art, x, y, (P.boxH || {})[state] || w * 0.9) + '</g>';
    if (state === 'empty') {
      s += rect(x - w / 2, y - h, w, h, '#24365e', 'rx="3"') + rect(x - w / 2 + 4, y - h + 4, w - 8, h - 8, '#f6f0e2', 'rx="2" stroke-width="1"');
      s += path(`M${x - w / 2} ${y - h} L${x - w / 2 + 6} ${y - h - h * 1.05} L${x + w / 2 + 6} ${y - h - h * 1.05} L${x + w / 2} ${y - h} Z`, '#2c4272');  // open lid
    } else {
      s += rect(x - w / 2, y - h, w, h, '#24365e', 'rx="3"') + rect(x - w / 2 - 2, y - h - 8, w + 4, 10, '#2c4272', 'rx="3"') + rect(x - 4, y - h + 2, 8, 6, '#d9b44a', 'stroke-width="1"');
    }
    return s + '</g>';
  }

  // ---------- backgrounds: real art (exact variant only) or placeholder ----------
  const TIDE_BG = { jour: 'BG-plage', soir: 'BG-plage-soir', matin: 'BG-plage-matin', basse: 'BG-plage-basse', montante: 'BG-plage-montante', coucher: 'BG-plage-coucher' };
  function bgId(R) {
    if (R.place === 'plage') return TIDE_BG[R.tide || 'jour'];
    // the villa window shows the tide: island by default (high water), a sand strip to the fort when R.tide === 'mi'
    if (R.place === 'villa') return R.night ? 'BG-villa-nuit' : (R.tide === 'mi' && has('BG-villa-mi') ? 'BG-villa-mi' : 'BG-villa');
    return { terrasse: 'BG-terrasse', fort: 'BG-fort', fin2: 'KEY-FIN-2', cartes: 'KEY-CARTES' }[R.place];  // fin2: sunset on day 2, high tide
  }
  function artBg(R) {
    const a = has(bgId(R)); if (!a) return null;
    const B = (LAY.backgrounds || {})[R.place] || {};
    const s = Math.max(1000 / a.w, 560 / a.h), w = a.w * s, h = a.h * s;
    let out = `<image href="${a.src}" x="${((1000 - w) / 2).toFixed(1)}" y="${((560 - h) / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;
    (B.hotspots || []).forEach(hs => { if (!hs.tide || hs.tide === R.tide) out += hotRect(hs.r, (hs.c ? `data-c="${hs.c}"` : `data-w="${hs.w}"`) + (hs.o ? ` data-o="${hs.o}"` : '')); });
    return out;
  }
  const B = place => (LAY.backgrounds || {})[place] || {};

  // the lighthouse is lit: a warm glow and a slow beam, flashing (clue-critical: drawn here, never in the art)
  function phareLight([lx, ly, lr]) {
    return `<g class="phare-light" pointer-events="none">` +
      `<path d="M${lx} ${ly} L${lx + 260} ${ly - 40} L${lx + 260} ${ly + 30} Z" fill="#fff2b0" opacity=".28"><animate attributeName="opacity" values=".05;.35;.05;.35;.05;.35;.05;.05" dur="4s" repeatCount="indefinite"/></path>` +
      `<path d="M${lx} ${ly} L${lx - 200} ${ly - 30} L${lx - 200} ${ly + 25} Z" fill="#fff2b0" opacity=".2"><animate attributeName="opacity" values=".05;.3;.05;.3;.05;.3;.05;.05" dur="4s" repeatCount="indefinite"/></path>` +
      `<circle cx="${lx}" cy="${ly}" r="${lr * 3.2}" fill="#ffe98a" opacity=".55"><animate attributeName="opacity" values=".25;.8;.25;.8;.25;.8;.25;.25" dur="4s" repeatCount="indefinite"/></circle>` +
      `<circle cx="${lx}" cy="${ly}" r="${lr * 1.2}" fill="#fff6c8"/></g>`;
  }

  function plage(R) {
    const bg = artBg(R), tide = R.tide || 'jour';
    let s = bg || '';
    if (!bg) {
      const sky = { jour: '#bfe3f2', soir: '#f2c48a', matin: '#d8ecf2', basse: '#bfe3f2', montante: '#d8ecf2', coucher: '#f0a070' }[tide] || '#bfe3f2', seaTop = { jour: 300, soir: 270, matin: 230, basse: 300, montante: 260, coucher: 240 }[tide] || 300;
      s += rect(-5, -5, 1010, 400, sky, 'stroke="none"');
      s += g(rect(20, 150, 230, 140, '#c9b89a') + [40, 90, 140, 190].map(x => rect(x, 120, 30, 30, '#c9b89a')).join('') + path('M120 120 L135 70 L150 120 Z', '#7a8a9a'), 'class="hot" data-w="remparts"');
      s += g(`<rect x="0" y="${seaTop}" width="1000" height="${430 - seaTop}" fill="#4f8fb8" stroke="none"/>`, 'class="hot" data-w="mer"');
      s += g(rect(640, seaTop - 70, 150, 70, '#b8a98c') + rect(690, seaTop - 100, 50, 30, '#b8a98c'), 'class="hot" data-w="fort"');
      if (tide === 'basse') s += g(path(`M0 ${seaTop + 20} Q500 ${seaTop - 10} 1000 ${seaTop + 20} L1000 430 L0 430 Z`, '#e3cf98', 'stroke="none"'), 'class="hot" data-w="sable"');
      else if (tide !== 'matin') s += path(`M560 430 Q640 ${seaTop + 60} 700 ${seaTop}`, 'none', 'stroke="#e8d7a8" stroke-width="22" opacity=".9"');
      if (tide === 'basse') s += g(rect(290, 200, 14, 70, '#f4f1e8') + rect(288, 186, 18, 16, '#c9322a'), 'class="hot" data-w="phare"');
      if (tide === 'matin') s += g(path(`M330 ${seaTop + 40} l80 0 l-12 18 l-56 0 Z`, '#8a5a3a') + `<line x1="368" y1="${seaTop + 40}" x2="368" y2="${seaTop - 10}" ${S}/>` + path(`M370 ${seaTop - 8} l28 40 l-28 0 Z`, '#e8e0c8'), 'class="hot" data-w="bateau"');
      s += g(rect(-5, 430, 1010, 140, '#e8d7a8', 'stroke="none"'), 'class="hot" data-w="sable"');
      [80, 160, 240].forEach(x => { s += rect(x, 400, 12, 60, '#6b4b2e'); });  // breakwater posts
      s += rect(860, 250, 110, 80, '#f4f0e6') + `<line x1="870" y1="330" x2="870" y2="470" ${S}/><line x1="960" y1="330" x2="960" y2="470" ${S}/>`;
    }
    const PH = (B('plage').phareAt || {})[tide];  // where the lighthouse lamp is in this tide's picture
    if (R.phare && PH) s += phareLight(PH);
    const BB = B('plage').board || [868, 258, 94, 62];
    if (!bg) s += rect(BB[0], BB[1], BB[2], BB[3], '#fbf7ea', 'stroke-width="2"');
    s += paintedBoard(BB, R.beachBoard);
    if (R.castle) {
      const c = P.castle || [420, 530, 70];
      s += has('PROP-sandcastle') ? g(img('PROP-sandcastle', c[0], c[1], c[2]), 'class="hot" data-w="chateau"')
        : g(path(`M${c[0] - 40} ${c[1]} L${c[0] - 34} ${c[1] - 40} L${c[0] + 34} ${c[1] - 40} L${c[0] + 40} ${c[1]} Z`, '#d9bf7a') + rect(c[0] - 14, c[1] - 66, 28, 26, '#d9bf7a'), 'class="hot" data-w="chateau"');
    }
    s += people(R, { ISI: 150, TOT: 300, KER: 470, LUC: 600, MAI: 620, LEB: 640, LOI: 800 }, 540);
    if (R.umbrella && (R.who || []).includes('ISI') && !has('POSE-ISI-umbrella')) s += L.umbrella(150, 200);
    if (R.boardZoom) s += boardOverlay(R.beachBoard);
    if (R.painting) s += paintingOverlay(R.painting);
    if (R.rain) s += rain(0, 0, 1000, 560, 'rp');
    return s;
  }

  function villa(R) {
    const bg = artBg(R);
    let s = bg || '';
    const BV = B('villa');
    if (!bg) {
      s += rect(-5, -5, 1010, 450, R.night ? '#5a5a72' : '#e9dcc2', 'stroke="none"');
      s += g(rect(330, 60, 360, 220, R.night ? '#1f2d5c' : '#9fd0e6', 'rx="6"') + `<rect x="330" y="200" width="360" height="80" fill="${R.night ? '#22406e' : '#4f8fb8'}" stroke="none"/>` + rect(330, 60, 360, 220, 'none', 'rx="6" stroke-width="6"') + `<line x1="510" y1="60" x2="510" y2="280" ${S} stroke-width="5"/>`, 'class="hot" data-w="fenetre"');
      s += rect(-5, 440, 1010, 130, '#a8794a', 'stroke="none"');
      s += g(ell(840, 330, 80, 14, '#7a5232') + rect(832, 330, 16, 110, '#7a5232'), 'class="hot" data-w="table"');
    }
    const BD = BV.board || [120, 90, 150, 110];
    if (!bg) s += rect(BD[0] - 8, BD[1] - 8, BD[2] + 16, BD[3] + 16, '#7a5232') + rect(BD[0], BD[1], BD[2], BD[3], '#2f3b33', 'stroke-width="2"');
    s += chalkBoard(BD, R.board, 'tableau');
    const CK = BV.clock || [770, 110, 34];
    if (!bg) s += circ(CK[0], CK[1], CK[2], '#fbf7ea');
    s += g(`<circle cx="${CK[0]}" cy="${CK[1]}" r="${CK[2]}" fill="transparent"/>` + hands(CK[0], CK[1], CK[2], R.time), 'class="hot" data-w="horloge" data-time="1" data-o="horloge"');
    if (R.box) s += jewelBox(R.box);
    if (R.journal) {  // yesterday's newspaper on the table (tap target; drawn before people so they stand in front)
      const j = P.journal || [770, 330, 46, 30];
      s += g(rect(j[0], j[1], j[2], j[3], '#efe9d9', `transform="rotate(-6 ${j[0] + j[2] / 2} ${j[1] + j[3] / 2})"`) + `<line x1="${j[0] + 6}" y1="${j[1] + 10}" x2="${j[0] + j[2] - 8}" y2="${j[1] + 10}" stroke="#888" stroke-width="2"/><line x1="${j[0] + 6}" y1="${j[1] + 18}" x2="${j[0] + j[2] - 12}" y2="${j[1] + 18}" stroke="#888" stroke-width="2"/>`, 'class="hot" data-w="journal" data-o="journal"');
    }
    if (R.canvas) {  // Lucien's canvas, propped up for everyone to see (the same engine-drawn painting as the close-up)
      const c = P.canvas || [712, 112, 96, 64];
      s += g(paintingArt('nuit', c[0], c[1], c[2], c[3]) + `<rect x="${c[0] - 6}" y="${c[1] - 6}" width="${c[2] + 12}" height="${c[3] + 12}" fill="transparent"/>`, 'class="hot" data-w="tableau" data-o="tableau"');
    }
    s += people(R, { PER: 70, TOT: 190, KER: 300, MAI: 410, LUC: 520, BRU: 630, LOI: 740, LEB: 820, ISI: 920 }, 540, 0.92);
    if (R.painting) s += paintingOverlay(R.painting);
    return s;
  }

  function terrasse(R) {
    const bg = artBg(R);
    let s = bg || '';
    const BT = B('terrasse');
    if (!bg) {
      s += rect(-5, -5, 1010, 240, '#2c3f7a', 'stroke="none"') + rect(-5, 200, 1010, 40, '#e89a5a', 'stroke="none"');
      s += g(rect(-5, 235, 1010, 70, '#22406e', 'stroke="none"'), 'class="hot" data-w="mer"');
      s += g(rect(480, 180, 200, 60, '#2a2a33'), 'class="hot" data-w="fort"');
      s += g(rect(248, 130, 14, 100, '#f4f1e8') + rect(246, 112, 18, 20, '#c9322a'), 'class="hot" data-w="phare"');
      s += rect(-5, 300, 1010, 30, '#d8d0bc') + rect(-5, 330, 1010, 240, '#9a958a', 'stroke="none"');
      s += g(rect(660, 360, 330, 20, '#fbf7ea') + rect(680, 380, 12, 90, '#7a5232') + rect(960, 380, 12, 90, '#7a5232'), 'class="hot" data-w="table"');
    }
    const [lx, ly, lr] = BT.phare || [255, 160, 5];
    if (R.phare) s += phareLight(BT.phare || [255, 160, 5]);
    s += people(R, { ISI: 90, TOT: 190, KER: 290, MAI: 380, LUC: 470, LOI: 560, LEB: 650, BRU: 740 }, 545, 0.92);
    return s;
  }

  function fort(R) {
    const bg = artBg(R);
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 300, '#bfe3f2', 'stroke="none"');
      s += g(rect(40, 170, 300, 90, '#c9b89a') + rect(500, 200, 420, 60, '#d8cdb0'), 'class="hot" data-w="remparts"');
      s += g(rect(-5, 260, 1010, 80, '#4f8fb8', 'stroke="none"'), 'class="hot" data-w="mer"');
      s += g(rect(-5, 330, 1010, 240, '#d9c79a', 'stroke="none"'), 'class="hot" data-w="sable"');
      s += g(rect(620, 60, 380, 300, '#a89a80') + [640, 700, 760, 820, 880, 940].map(x => rect(x, 36, 34, 26, '#a89a80')).join(''), 'class="hot" data-w="fort"');
    }
    s += people(R, { ISI: 120, TOT: 240, KER: 350, MAI: 460, LUC: 600 }, 540);
    if (R.rain) s += rain(0, 0, 1000, 560, 'rft');
    return s;
  }

  function fin2(R) {
    const bg = artBg(R); if (bg) return bg + rain(0, 0, 1000, 560, 'rf2', false);
    let s = rect(-5, -5, 1010, 570, '#9aa7ad', 'stroke="none"') + rect(-5, 460, 1010, 110, '#c9b89a', 'stroke="none"');
    s += rect(560, 230, 330, 230, '#f4f0e6') + rect(540, 190, 370, 50, '#1d3d6b');
    s += figure('ISI', 330, 470, {}) + L.umbrella(330, 140);
    return s + rain(0, 0, 1000, 560, 'rf2');
  }

  function cartes(R) {  // after dinner: Brunel and Le Bihan play cards, the inspector looks at the sea (one picture)
    const bg = artBg(R); if (bg) return bg;
    let s = rect(-5, -5, 1010, 330, '#1f2d5c', 'stroke="none"') + circ(780, 90, 34, '#f4efd2') + rect(-5, 300, 1010, 30, '#d8d0bc') + rect(-5, 330, 1010, 240, '#6a665e', 'stroke="none"');
    s += g(rect(560, 380, 420, 20, '#fbf7ea'), 'class="hot" data-w="cartes"');
    return s + figure('ISI', 200, 540, {}) + figure('BRU', 620, 540, {}) + figure('LEB', 900, 540, {});
  }

  function render(R) {
    const inner = { plage, villa, terrasse, fort, fin2, cartes }[R.place] || villa;
    return `<svg viewBox="0 0 1000 560" xmlns="http://www.w3.org/2000/svg" class="scene-svg" role="img">${inner(R)}<rect x="2" y="2" width="996" height="556" fill="none" stroke="${INK}" stroke-width="6"/></svg>`;
  }

  // ---------- close-ups (investigation) ----------
  function closeup(id) {
    const W = 'viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg"';
    if (id === 'tableau') return `<svg ${W}><rect width="600" height="380" fill="#e9dcc2"/>${paintingArt('nuit', 75, 40, 450, 300)}</svg>`;
    if (id === 'boite' && has('PROP-box-empty')) return `<svg ${W}><rect width="600" height="380" fill="#e9dcc2"/><ellipse cx="300" cy="340" rx="220" ry="22" fill="#d8c8a8"/>${img('PROP-box-empty', 300, 345, 320)}</svg>`;
    if (id === 'boite') return `<svg ${W}><rect width="600" height="380" fill="#6b4a32"/><ellipse cx="300" cy="330" rx="230" ry="26" fill="#5a3d28"/>` +
      `<path d="M150 170 L170 60 L450 60 L450 170 Z" fill="#2c4272" stroke="${INK}" stroke-width="3"/><rect x="150" y="170" width="300" height="140" rx="8" fill="#24365e" stroke="${INK}" stroke-width="3"/>` +
      `<rect x="168" y="186" width="264" height="108" rx="6" fill="#f6f0e2" stroke="${INK}" stroke-width="2"/><path d="M200 240 q100 -40 200 0" fill="none" stroke="#e6dcc8" stroke-width="10"/></svg>`;
    if (id === 'journal') return `<div class="paper"><div class="pp-head">LE PETIT MALOUIN</div><div class="pp-date">LUNDI 13 AOÛT 1934 · 20 CENTIMES</div><div class="pp-cols"><div class="pp-col"><b>LES MARÉES</b><br>Saint-Malo<br>Haute mer : <b>8 h 35</b> · <b>21 h 00</b><br>Basse mer : 2 h 25 · 14 h 45</div><div class="pp-col"><b>LE TEMPS</b><br>Soleil. Très chaud.<br>Pleine lune.</div></div></div>`;
    if (id === 'horloge') return `<svg ${W}><rect width="600" height="380" fill="#e9dcc2"/>${L.clock(300, 190, 140, '7h00').replace('class="hot"', '')}</svg>`;
    return '';
  }

  function portrait(id) {
    const pa = has('PORTRAIT-' + id);
    if (pa) return `<img class="portrait" src="${pa.src}" alt="">`;
    const fn = CHAR2[id]; if (!fn) return '';
    const top = { ISI: -252, TOT: -126, KER: -186, LUC: -196, BRU: -206, MAI: -190, LOI: -196, LEB: -204, PER: -214 }[id] || -190;
    return `<svg viewBox="-60 ${top} 120 120" xmlns="http://www.w3.org/2000/svg" class="portrait">${fn({})}</svg>`;
  }

  window.ART = { render, closeup, portrait, figure, has };
})();
