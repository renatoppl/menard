/* ==========================================================================
   CASE 5 SCENES — L'Affaire du Diable rouge (Fort-de-France, Martinique, carnival, March 1935)
   Loaded after game/src/art.js (shared helpers in window.ART_LIB) and replaces window.ART.
   Same contract as cases 1–4:
     data-w="<word key>"   → tap names the word
     data-c="<char id>"    → tap names the character
     data-o="<object id>"  → in investigation mode, opens the close-up
   Clue-critical things are drawn here from state, never baked into the art:
     the MIRRORS on every devil mask (counted: Siméon's mask has seven, no other mask has seven), the harbour chalkboard
     of arrivals (text), the warehouse sign, the strongbox open/closed (two cut-outs), the wedding dress and the
     stitches that sew its pocket shut, the golden purse and its "1 000 F" tag, the carnival programme, the clock times.
   The devil with black-and-white shoes (R.dancer) is drawn as part of the crowd (data-w="diable"), never as a
   character: tapping him must not name him.
   Positions come from art/layers.json (backgrounds.<place>, characters.<place>, props.*) so they can be re-fitted to the art.
   ========================================================================== */
(function () {
  const L = window.ART_LIB;
  const { INK, S, g, rect, circ, ell, path, txt, img, has, hotRect, eyes, brows, mouth, LAY } = L;
  const B = place => (LAY.backgrounds || {})[place] || {};
  const P = () => LAY.props || {};
  const HAND = `font-family="'Comic Sans MS', 'Chalkboard SE', 'Segoe Print', cursive"`;
  const RED = '#c8261e', GOLD = '#e0b020', WHITE = '#fbfaf4';

  // ---------- mirrors (clue-critical: the engine decides how many) ----------
  // n mirrors evenly spaced along a U round the mask face inside box [x, y, w, h], leaving the eyes free.
  function mirrors(n, x, y, w, h, scale = 1) {
    if (!n) return '';
    const r = Math.max(2.2, Math.min(w, h) * (n > 8 ? 0.07 : 0.085)) * scale;
    let s = '<g class="mirrors" pointer-events="none">';
    for (let i = 0; i < n; i++) {
      const t = n === 1 ? Math.PI / 2 : Math.PI * (1.08 - 1.16 * i / (n - 1));  // from upper left, round the chin, to upper right
      const cx = x + w * (0.5 + 0.42 * Math.cos(t)), cy = y + h * (0.42 + 0.46 * Math.sin(t));
      s += `<circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${r.toFixed(1)}" fill="#d8e6ee" stroke="${INK}" stroke-width="${Math.max(1, r * 0.32).toFixed(1)}"/>` +
        `<circle cx="${(cx - r * 0.3).toFixed(1)}" cy="${(cy - r * 0.3).toFixed(1)}" r="${(r * 0.32).toFixed(1)}" fill="#fff"/>`;
    }
    return s + '</g>';
  }
  // the mask box of a placed cut-out: props.mirrorBox[assetId] = [u0, v0, u1, v1] in fractions of the image
  function boxOn(aid, cx, bottom, h, flip) {
    const a = has(aid), mb = (P().mirrorBox || {})[aid];
    if (!a || !mb) return null;
    const w = h * a.w / a.h, x0 = cx - w / 2, y0 = bottom - h;
    let u0 = mb[0], u1 = mb[2];
    if (flip) [u0, u1] = [1 - u1, 1 - u0];
    return [x0 + u0 * w, y0 + mb[1] * h, (u1 - u0) * w, (mb[3] - mb[1]) * h];
  }
  const flipAt = x => ` transform="translate(${2 * x} 0) scale(-1 1)"`;

  // ---------- placeholder figures for the new cast ----------
  const head = (hy, r, skin, o) => circ(0, hy, r, skin) + eyes(hy, r, false) + brows(hy, r) + mouth(hy, r, o.speaking ? 'o' : '');
  function madras(x, y, w, h, base, line) {  // checked cotton: a base colour and a few crossing lines
    let s = rect(x, y, w, h, base, 'rx="10"');
    for (let k = 1; k < 4; k++) s += `<line x1="${x + w * k / 4}" y1="${y + 4}" x2="${x + w * k / 4}" y2="${y + h - 4}" stroke="${line}" stroke-width="3" opacity=".8"/><line x1="${x + 4}" y1="${y + h * k / 4}" x2="${x + w - 4}" y2="${y + h * k / 4}" stroke="${line}" stroke-width="3" opacity=".8"/>`;
    return s;
  }
  function maskShape(cx, cy, w, n) {  // a red horned devil mask (placeholder), n mirrors
    const h = w * 1.05;
    return path(`M${cx - w * .42} ${cy - h * .32} L${cx - w * .6} ${cy - h * .8} L${cx - w * .2} ${cy - h * .45} Z`, '#f2ead0') +
      path(`M${cx + w * .42} ${cy - h * .32} L${cx + w * .6} ${cy - h * .8} L${cx + w * .2} ${cy - h * .45} Z`, '#f2ead0') +
      ell(cx, cy, w * .5, h * .5, RED) + ell(cx - w * .17, cy - h * .08, w * .09, h * .06, '#1b1b1b') + ell(cx + w * .17, cy - h * .08, w * .09, h * .06, '#1b1b1b') +
      path(`M${cx - w * .2} ${cy + h * .2} q${w * .2} ${h * .12} ${w * .4} 0`, 'none', 'stroke-width="3"') + mirrors(n, cx - w / 2, cy - h / 2, w, h);
  }
  const SK = { ROS: '#7a4a2e', SIM: '#5e3a24', MLU: '#6a3f28', LAR: '#a8754e', ALC: '#9a6a44' };
  const CHAR5 = Object.assign({}, L.CHAR, {
    ROS(o) {  // 9: yellow madras dress and head tie; 'masque': Siméon's big red mask on top of her head; 'noirblanc'
      const hy = -96, r = 20, nb = o.pose === 'noirblanc';
      let s = nb ? rect(-24, -74, 48, 74, '#1e1e1e', 'rx="10"') + rect(-24, -74, 24, 74, WHITE, 'rx="10"') : madras(-24, -74, 48, 74, '#f2c12e', '#d8641e');
      s += head(hy, r, SK.ROS, o) + path(`M-20 ${hy - 6} Q-18 ${hy - 30} 0 ${hy - 30} Q18 ${hy - 30} 20 ${hy - 6} Z`, nb ? WHITE : '#f2c12e');
      if (o.pose === 'masque') s += maskShape(0, hy - 46, 64, 7);
      return s;
    },
    SIM(o) {  // lean young clarinettist: straw hat, white shirt, black waistcoat; 'clarinette': red devil suit, no mask
      const hy = -150, r = 23, red = o.pose === 'clarinette';
      return rect(-28, -126, 56, 126, red ? RED : WHITE, 'rx="10"') + (red ? path('M-30 -126 L-44 -20 L-20 -40 Z', '#a01c16') : rect(-22, -118, 44, 60, '#1e1e1e', 'rx="6"')) +
        `<line x1="8" y1="-96" x2="30" y2="-40" stroke="#1e1e1e" stroke-width="7" stroke-linecap="round"/>` + circ(31, -38, 6, '#c9a040') +
        head(hy, r, SK.SIM, o) + ell(0, hy - r + 4, 34, 6, '#e8cf7a') + rect(-16, hy - r - 12, 32, 14, '#e8cf7a', 'rx="3"') + rect(-16, hy - r - 2, 32, 4, '#1e1e1e', 'stroke="none"');
    },
    MLU(o) {  // seamstress, about 60: orange madras dress and tied head-scarf with points; 'noirblanc'
      const hy = -140, r = 23, nb = o.pose === 'noirblanc';
      return (nb ? rect(-34, -116, 68, 116, '#1e1e1e', 'rx="14"') + rect(-34, -116, 68, 30, WHITE, 'rx="10"') : madras(-34, -116, 68, 116, '#e8792a', '#b8321e')) +
        head(hy, r, SK.MLU, o) + path(`M-24 ${hy - 4} Q-22 ${hy - 36} 0 ${hy - 36} Q22 ${hy - 36} 24 ${hy - 4} Z`, nb ? WHITE : '#f0b030') +
        path(`M10 ${hy - 34} l8 -16 l4 14 l8 -10 l-2 16 Z`, nb ? WHITE : '#f0b030') + `<line x1="26" y1="-80" x2="40" y2="-96" stroke="#9a9a9a" stroke-width="2"/>`;
    },
    LAR(o) {  // portly treasurer: white linen suit, gold watch chain; 'mariee': a white wedding dress and veil, chain still on; 'honte'
      const hy = o.pose === 'honte' ? -136 : -150, r = 27;
      const gold = `<path d="M-18 -92 q18 14 36 0" fill="none" stroke="${GOLD}" stroke-width="3"/>` + circ(18, -92, 4, GOLD);
      if (o.pose === 'mariee') return path('M-30 -120 L30 -120 L52 0 L-52 0 Z', WHITE) + gold + head(hy, r, SK.LAR, o) +
        path(`M-12 ${hy + 10} q12 -6 24 0`, 'none', 'stroke="#2a1a10" stroke-width="5"') + path(`M-30 ${hy - 10} Q0 ${hy - 50} 30 ${hy - 10} L40 ${hy + 60} L-40 ${hy + 60} Z`, 'rgba(255,255,255,.7)');
      return ell(0, -64, 42, 62, WHITE) + gold + path('M-4 -122 L4 -122 L2 -86 L-2 -86 Z', '#1e1e1e') + head(hy, r, SK.LAR, o) +
        path(`M-12 ${hy + 10} q12 -6 24 0`, 'none', 'stroke="#2a1a10" stroke-width="5"') + path(`M-24 ${hy - 6} Q-20 ${hy - 32} 0 ${hy - 30} Q20 ${hy - 32} 24 ${hy - 6} Z`, '#2a1a10');
    },
    ALC(o) {  // young dandy from Guadeloupe: white suit, boater, black-and-white shoes (drawn by the legs below)
      const hy = -146, r = 22;
      return rect(-26, -122, 52, 122, '#f4f0e2', 'rx="10"') + path('M-8 -122 L0 -104 L8 -122', '#1e1e1e') + head(hy, r, SK.ALC, o) +
        ell(0, hy - r + 3, 32, 6, '#f2e6b0') + rect(-16, hy - r - 12, 32, 13, '#f2e6b0', 'rx="2"') + rect(-16, hy - r - 4, 32, 4, '#1e1e1e', 'stroke="none"');
    },
  });
  const LEGS = { ISI: 96, ROS: 34, SIM: 52, MLU: 0, LAR: 56, ALC: 54 };
  const TROUSER = { ISI: '#3b3f44', ROS: '#7a4a2e', SIM: '#1e1e1e', LAR: WHITE, ALC: '#f4f0e2' };
  function figure(id, x, y, opts = {}) {
    let fn = CHAR5[id]; if (!fn) return '';
    if (id === 'ISI' && opts.pose === 'noirblanc') fn = () => rect(-30, -150, 60, 150, WHITE, 'rx="8"') + rect(-26, -140, 52, 90, '#1e1e1e', 'rx="6"') + L.CHAR.ISI({}).replace(/<rect[^>]*#8a949b[^>]*\/>/g, '');
    let body = fn(opts);
    const Lg = opts.pose === 'mariee' ? 0 : LEGS[id];
    if (opts.standing && Lg) {
      const shoe = id === 'ALC' ? (sx => ell(sx, -4, 15, 7, WHITE) + ell(sx + 6, -4, 8, 6, INK)) : (sx => ell(sx, -4, 15, 7, INK));
      const tr = id === 'SIM' && opts.pose === 'clarinette' ? RED : (TROUSER[id] || '#444');
      body = rect(-22, -Lg, 18, Lg, tr, 'rx="4"') + rect(4, -Lg, 18, Lg, tr, 'rx="4"') + shoe(-13) + shoe(13) + `<g transform="translate(0 ${-Lg})">${body}</g>`;
    }
    return `<g class="char${opts.speaking ? ' speaking' : ''}" data-c="${id}" transform="translate(${x} ${y}) scale(${opts.scale || 1})">${body}</g>`;
  }

  // ---------- people ----------
  // poses whose art carries a mask: the engine adds its mirrors (Siméon's mask on Rosette's head: seven)
  const POSE_MIRRORS = { 'ROS-masque': 7 };
  function person(id, R, xDefault, y) {
    const want = (R.pose || {})[id] || 'standing';
    const pose = [want, 'standing'].find(k => has(`POSE-${id}-${k}`));
    const pl = (LAY.characters || {})[R.place] || {};
    const cls = 'char' + (R.speaking === id ? ' speaking' : '');
    const x = ((pl.xPose || {})[`${id}-${want}`]) ?? ((pl.x || {})[id]) ?? xDefault;
    const yy = ((pl.yPose || {})[`${id}-${want}`]) ?? ((pl.y ?? y) + (((pl.dy || {})[id]) || 0));
    if (pose && pl.h && pl.h[id]) {
      const aid = `POSE-${id}-${pose}`, h = ((pl.hPose || {})[`${id}-${pose}`]) || pl.h[id], flip = (pl.flip || []).includes(id);
      const mb = POSE_MIRRORS[`${id}-${pose}`] ? boxOn(aid, x, yy, h, flip) : null;
      return `<g class="${cls}" data-c="${id}"><g${flip ? flipAt(x) : ''}>${img(aid, x, yy, h)}</g>${mb ? mirrors(POSE_MIRRORS[`${id}-${pose}`], ...mb) : ''}</g>`;
    }
    return figure(id, x, yy, { standing: true, speaking: R.speaking === id, pose: want });
  }
  function people(R, order, y) {
    let s = '';
    const dy = ((LAY.characters || {})[R.place] || {}).dy || {};
    (R.who || []).map((id, i) => [id, i]).sort((a, b) => (dy[a[0]] || 0) - (dy[b[0]] || 0) || a[1] - b[1])
      .forEach(([id, i]) => { s += person(id, R, order[id] != null ? order[id] : 120 + i * 120, y); });
    return s;
  }

  // ---------- the crowd (behind the cast) ----------
  // Every devil mask gets its own number of mirrors; seven is never used here (only Siméon's mask has seven).
  const DEVIL_MIRRORS = [3, 5, 9, 2, 11, 4, 6, 1, 8, 10, 12, 3, 5, 9];
  const CROWD = { diables: ['PROP-diable5', 'diable'], mariees: ['PROP-mariee5', 'mariee'], noirblanc: ['PROP-pleureuse5', 'pleureuse'] };
  function crowdFigure(kind, x, bottom, h, k, flip) {
    if (kind === 'diables') {
      if (has('PROP-diable5')) {
        const mb = boxOn('PROP-diable5', x, bottom, h, flip);
        return `<g class="hot" data-w="diable"><g${flip ? flipAt(x) : ''}>${img('PROP-diable5', x, bottom, h)}</g>${mb ? mirrors(DEVIL_MIRRORS[k % DEVIL_MIRRORS.length], ...mb) : ''}</g>`;
      }
      const s = h / 260;
      return g(`<g transform="translate(${x} ${bottom}) scale(${s})">` + rect(-24, -170, 48, 170, RED, 'rx="10"') + path('M-24 -170 L-52 -10 L-20 -30 Z', '#a01c16') +
        `<line x1="34" y1="-200" x2="40" y2="0" stroke="#7a5232" stroke-width="5"/>` + maskShape(0, -196, 58, DEVIL_MIRRORS[k % DEVIL_MIRRORS.length]) + '</g>', 'class="hot" data-w="diable"');
    }
    const [aid, word] = CROWD[kind];
    if (has(aid)) return `<g class="hot" data-w="${word}"><g${flip ? flipAt(x) : ''}>${img(aid, x, bottom, h)}</g></g>`;
    const s = h / 260;
    const body = kind === 'mariees'
      ? path('M-26 -150 L26 -150 L44 0 L-44 0 Z', WHITE) + circ(0, -172, 22, '#8a5a3c') + path('M-12 -164 q12 -6 24 0', 'none', 'stroke="#2a1a10" stroke-width="5"') + path('M-26 -186 Q0 -214 26 -186 L36 -110 L-36 -110 Z', 'rgba(255,255,255,.75)')
      : rect(-26, -150, 52, 150, '#1e1e1e', 'rx="12"') + rect(-26, -150, 52, 26, WHITE, 'rx="8"') + circ(0, -172, 22, '#6a3f28') + path('M-22 -176 Q0 -206 22 -176 Z', WHITE);
    return g(`<g transform="translate(${x} ${bottom}) scale(${s})">${body}</g>`, `class="hot" data-w="${word}"`);
  }
  // crowd slots: backgrounds.<place>.crowd = [[x, bottom, h, flip], …] (back row first)
  const CROWD_DEFAULT = [[70, 430, 190, 0], [190, 425, 180, 1], [330, 430, 185, 0], [470, 428, 180, 1], [610, 432, 190, 0], [760, 426, 182, 1], [900, 430, 188, 0],
    [130, 470, 220, 1], [400, 474, 225, 0], [690, 472, 222, 1], [950, 476, 228, 0]];
  function crowd(R) {
    if (!R.crowd || !CROWD[R.crowd]) return '';
    let s = '';
    // a crowd kind can have its own slots (backgrounds.<place>.crowd_<kind>): fewer, mirrored copies of one cut-out read less like a clone army
    (B(R.place)['crowd_' + R.crowd] || B(R.place).crowd || CROWD_DEFAULT).forEach(([x, b, h, f], k) => { s += crowdFigure(R.crowd, x, b, h, k, !!f); });
    return s;
  }
  // the devil in black-and-white shoes, dancing under Larcher's window (three mirrors); never a character tap
  function dancer(R) {
    if (!R.dancer) return '';
    const [x, b, h] = B('rue5').dancer || [560, 470, 250];
    if (has('POSE-ALC-diable')) {
      const mb = boxOn('POSE-ALC-diable', x, b, h, false);
      return `<g class="hot" data-w="diable">${img('POSE-ALC-diable', x, b, h)}${mb ? mirrors(3, ...mb) : ''}</g>` + hotRect([x - 30, b - 30, 60, 34], 'data-w="chaussures"');
    }
    const s = h / 260;
    return g(`<g transform="translate(${x} ${b}) scale(${s}) rotate(-6)">` + rect(-22, -60, 18, 60, RED, 'rx="4"') + rect(4, -60, 18, 60, RED, 'rx="4"') +
      ell(-13, -4, 15, 7, WHITE) + ell(-7, -4, 8, 6, INK) + ell(13, -4, 15, 7, WHITE) + ell(19, -4, 8, 6, INK) +
      `<g transform="translate(0 -60)">` + rect(-24, -120, 48, 120, RED, 'rx="10"') + path('M-24 -120 L-58 -20 L-20 -30 Z', '#a01c16') + maskShape(0, -146, 56, 3) + '</g></g>', 'class="hot" data-w="diable"') +
      hotRect([x - 30, b - 30, 60, 34], 'data-w="chaussures"');
  }

  // ---------- backgrounds ----------
  const BG_ID = { port5: 'BG-port5', marche5: 'BG-marche5', savane5: 'BG-savane5', fin5: 'KEY-FIN-5', fin5b: 'KEY-FIN-5b' };
  function bgId(R) {
    if (R.place === 'bureau5') return R.light === 'nuit' ? 'BG-bureau5-nuit' : 'BG-bureau5';
    if (R.place === 'rue5') return R.light === 'nuit' ? 'BG-rue5-nuit' : 'BG-rue5';
    return BG_ID[R.place];
  }
  function artBg(R) {
    const a = has(bgId(R)); if (!a) return null;
    const s = Math.max(1000 / a.w, 560 / a.h), w = a.w * s, h = a.h * s;
    let out = `<image href="${a.src}" x="${((1000 - w) / 2).toFixed(1)}" y="${((560 - h) / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;
    (B(R.place).hotspots || []).forEach(hs => { out += hotRect(hs.r, (hs.c ? `data-c="${hs.c}"` : `data-w="${hs.w}"`) + (hs.o ? ` data-o="${hs.o}"` : '')); });
    return out;
  }
  const shade = () => `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.5)"/>`;

  // ---------- the harbour chalkboard (engine text) ----------
  const BOARD = [['DIMANCHE', 'bateau du Havre'], ['LUNDI', 'goélette de la Guadeloupe'], ['MARDI', '—'], ['MERCREDI', '—'], ['JEUDI', 'départ : bateau pour Le Havre']];
  function boardSVG(x, y, w, h, frame) {
    let s = frame ? `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="4" fill="#26332c" stroke="#6b4b2e" stroke-width="${Math.max(3, w * 0.02)}"/>` : '';
    const fit = (t, max) => t.length * 0.55 > max ? ` textLength="${max.toFixed(0)}" lengthAdjust="spacingAndGlyphs"` : '';
    if (w / h >= 1.4) {  // a wide board (the close-up): one row per day, the day on the left, the boat on the right
      const fs = h * 0.095, fc = fs * 0.92, cx = x + w * 0.42, avail = w * 0.54;
      s += `<text x="${x + w / 2}" y="${y + h * 0.15}" font-size="${(fs * 1.2).toFixed(1)}" fill="#f2f2ea" text-anchor="middle" ${HAND} font-weight="bold" letter-spacing="2">ARRIVÉES</text>`;
      BOARD.forEach(([d, t], i) => {
        const yy = y + h * (0.33 + i * 0.15), long = t.length * fc * 0.5 > avail;
        s += `<text x="${x + w * 0.05}" y="${yy}" font-size="${fs.toFixed(1)}" fill="#f6e7a0" ${HAND} font-weight="bold">${d}</text>` +
          `<text x="${cx}" y="${yy}" font-size="${fc.toFixed(1)}" fill="#f2f2ea" ${HAND}${long ? ` textLength="${avail.toFixed(0)}" lengthAdjust="spacingAndGlyphs"` : ''}>${t}</text>`;
      });
      return s;
    }
    // a tall, narrow board (the harbour wall): the day on one line, the boat below it, indented; an empty day keeps its dash on its own line
    const rows = BOARD.reduce((n, [, t]) => n + (t === '—' ? 1 : 2), 0), lh = h / (rows + 1.5), fs = lh * 0.84;
    s += `<text x="${x + w / 2}" y="${(y + lh * 1.0).toFixed(1)}" font-size="${(fs * 1.05).toFixed(1)}" fill="#f2f2ea" text-anchor="middle" ${HAND} font-weight="bold" letter-spacing="1">ARRIVÉES</text>`;
    let r = 1.35;
    BOARD.forEach(([d, t]) => {
      const yy = y + lh * (r + 0.85);
      s += `<text x="${x + w * 0.05}" y="${yy.toFixed(1)}" font-size="${fs.toFixed(1)}" fill="#f6e7a0" ${HAND} font-weight="bold">${d}${t === '—' ? ' <tspan fill="#f2f2ea" font-weight="normal">—</tspan>' : ''}</text>`;
      if (t !== '—') { r += 1; s += `<text x="${x + w * 0.12}" y="${(y + lh * (r + 0.85)).toFixed(1)}" font-size="${(fs * 0.86).toFixed(1)}" fill="#f2f2ea" ${HAND}${t.length * fs * 0.86 * 0.5 > w * 0.84 ? ` textLength="${(w * 0.84).toFixed(0)}" lengthAdjust="spacingAndGlyphs"` : ''}>${t}</text>`; }
      r += 1;
    });
    return s;
  }

  // The board on the harbour wall is seen at an angle (backgrounds.port5.boardQuad = its black area's corners TL, TR, BR, BL).
  // SVG has no perspective transform, so every line of chalk gets its own affine matrix taken from the board's edges at that
  // line's height: the lines tilt with the board and shrink towards its far (right) side, like real chalk on a receding wall.
  function boardQuadSVG(Q) {
    const [TL, TR, BR, BL] = Q, lerp = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
    const Wb = 100, Hb = Wb * (((BL[1] - TL[1]) + (BR[1] - TR[1])) / 2) / (((TR[0] - TL[0]) + (BR[0] - BL[0])) / 2);
    const run = (txt, u0, yLocal, fs, uC, extra) => {  // one line of chalk: local x in [0, Wb], baseline at yLocal (local units)
      const v = yLocal / Hb, Lp = lerp(TL, BL, v), Rp = lerp(TR, BR, v);
      const E = [(BL[0] - TL[0]) * (1 - uC) + (BR[0] - TR[0]) * uC, (BL[1] - TL[1]) * (1 - uC) + (BR[1] - TR[1]) * uC];
      const m = [(Rp[0] - Lp[0]) / Wb, (Rp[1] - Lp[1]) / Wb, E[0] / Hb, E[1] / Hb, Lp[0], Lp[1]].map(n => n.toFixed(4)).join(' ');
      return `<text transform="matrix(${m})" x="${(u0 * Wb).toFixed(1)}" y="0" font-size="${fs.toFixed(2)}" ${HAND}${extra}>${txt}</text>`;
    };
    const rows = BOARD.reduce((n, [, t]) => n + (t === '—' ? 1 : 2), 0), lh = Hb / (rows + 1.5), fs = lh * 0.84;
    let s = run('ARRIVÉES', 0.5, lh * 1.0, fs * 1.05, 0.5, ' fill="#f2f2ea" text-anchor="middle" font-weight="bold" letter-spacing="1"');
    let r = 1.35;
    BOARD.forEach(([d, t]) => {
      s += run(d + (t === '—' ? ' <tspan fill="#f2f2ea" font-weight="normal">—</tspan>' : ''), 0.05, lh * (r + 0.85), fs, 0.25, ' fill="#f6e7a0" font-weight="bold"');
      if (t !== '—') {
        r += 1;
        const fc = fs * 0.86, long = t.length * fc * 0.5 > Wb * 0.84;
        s += run(t, 0.12, lh * (r + 0.85), fc, 0.5, ` fill="#f2f2ea"${long ? ` textLength="${(Wb * 0.84).toFixed(1)}" lengthAdjust="spacingAndGlyphs"` : ''}`);
      }
      r += 1;
    });
    return s;
  }

  // ---------- props ----------
  function prop(aid, spot, word, o, fallback) {  // spot = [cx, bottom, h]
    if (has(aid)) return g(img(aid, spot[0], spot[1], spot[2]), `class="hot" data-w="${word}"` + (o ? ` data-o="${o}"` : ''));
    return g(fallback, `class="hot" data-w="${word}"` + (o ? ` data-o="${o}"` : ''));
  }
  function strongbox(R) {
    const sp = (P().coffre5 || {}).bureau || [820, 470, 120], open = R.coffre === 'ouvert';
    const [cx, b, h] = sp, w = h * 1.3;
    const fb = rect(cx - w / 2, b - h * 0.7, w, h * 0.7, '#4a4f55', 'rx="6"') + rect(cx - 8, b - h * 0.5, 16, 20, '#1e1e1e') +
      (open ? path(`M${cx - w / 2} ${b - h * 0.7} L${cx - w / 2 + 10} ${b - h * 1.15} L${cx + w / 2 + 10} ${b - h * 1.15} L${cx + w / 2} ${b - h * 0.7} Z`, '#5a6068') + rect(cx - w / 2 + 8, b - h * 0.66, w - 16, 16, '#1e1e1e', 'stroke="none"') : '');
    return prop(open ? 'PROP-coffre5-ouvert' : 'PROP-coffre5', sp, 'coffre', 'coffre', fb);
  }
  function weddingDress(spot, o) {
    const [cx, b, h] = spot;
    const fb = `<line x1="${cx}" y1="${b - h}" x2="${cx}" y2="${b - h + 14}" stroke="${INK}" stroke-width="3"/>` + path(`M${cx - h * .14} ${b - h + 14} L${cx + h * .14} ${b - h + 14} L${cx + h * .32} ${b} L${cx - h * .32} ${b} Z`, WHITE) +
      rect(cx + h * .02, b - h * .5, h * .16, h * .14, '#f2efe4', 'stroke-width="2"');
    return prop('PROP-robe5', spot, 'robe_mariee', o, fb);
  }
  function pocketStitches(x, y, w, h) {  // the pocket mouth, sewn shut with clumsy black cross-stitches
    let s = `<g pointer-events="none"><line x1="${x}" y1="${y}" x2="${x + w}" y2="${y}" stroke="${INK}" stroke-width="${Math.max(1.5, w * 0.02)}"/>`;
    const n = 7;
    for (let i = 0; i < n; i++) {
      const xx = x + w * (i + 0.5) / n, d = w / n * 0.42, j = (i % 2 ? 1 : -1) * h * 0.08;
      s += `<path d="M${xx - d} ${y - h * 0.22 + j} L${xx + d} ${y + h * 0.22} M${xx + d} ${y - h * 0.22} L${xx - d} ${y + h * 0.22 - j}" stroke="#111" stroke-width="${Math.max(1.4, w * 0.018)}" stroke-linecap="round" fill="none"/>`;
    }
    return s + '</g>';
  }
  function purseOverlay() {  // the golden purse, shown big; the "1 000 F" tag is engine text
    const a = has('PROP-bourse5');
    const art = a ? img('PROP-bourse5', 500, 440, 300) : path('M410 220 Q500 170 590 220 L620 420 Q500 460 380 420 Z', GOLD) + path('M420 225 Q500 250 580 225', 'none', 'stroke-width="4"');
    return shade() + g(`<rect x="300" y="110" width="400" height="360" rx="14" fill="#efe4c8" stroke="${INK}" stroke-width="5"/>` + art +
      `<g transform="rotate(-8 640 170)"><rect x="590" y="150" width="120" height="44" rx="6" fill="${WHITE}" stroke="${INK}" stroke-width="3"/>` +
      `<text x="650" y="181" font-size="26" text-anchor="middle" fill="#8a2a22" ${HAND} font-weight="bold">1 000 F</text></g>`, 'class="hot" data-w="bourse"');
  }
  function maskArt(cx, bottom, h, n) {  // Siméon's mask, big, with its n mirrors
    if (has('PROP-masque5')) {
      const mb = boxOn('PROP-masque5', cx, bottom, h, false);
      return img('PROP-masque5', cx, bottom, h) + (mb ? mirrors(n, ...mb) : '');
    }
    return maskShape(cx, bottom - h * 0.42, h * 0.62, n);
  }
  const maskOverlay = n => shade() + g(`<rect x="290" y="70" width="420" height="420" rx="14" fill="#efe4c8" stroke="${INK}" stroke-width="5"/>` + maskArt(500, 470, 360, n), 'class="hot" data-w="masque"');

  // ---------- places ----------
  function port5(R) {
    const bg = artBg(R), BP = B('port5');
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 330, '#7fc8f0', 'stroke="none"') + rect(-5, 250, 1010, 120, '#2bb3c0', 'stroke="none"');
      s += g(path('M560 300 L900 300 L870 350 L590 350 Z', '#f4f0e6') + rect(640, 230, 160, 70, '#f4f0e6') + rect(700, 180, 30, 50, '#1e1e1e'), 'class="hot" data-w="bateau"');
      s += g(path('M120 320 L300 320 L280 350 L140 350 Z', WHITE) + `<line x1="210" y1="320" x2="210" y2="170" stroke="${INK}" stroke-width="4"/>` + path('M214 180 L290 300 L214 300 Z', '#f2efe4'), 'class="hot" data-w="goelette"');
      [40, 960].forEach(x => { s += g(`<line x1="${x}" y1="360" x2="${x + 10}" y2="120" stroke="#7a5232" stroke-width="10"/>` + ell(x + 10, 120, 60, 22, '#2f8a3a'), 'class="hot" data-w="palmier"'); });
      s += rect(-5, 360, 1010, 210, '#c9bda0', 'stroke="none"');
    }
    const BD = BP.board || [360, 120, 240, 170];
    if (!bg) s += rect(BD[0] - 10, BD[1] - 10, BD[2] + 20, BD[3] + 20, '#6b4b2e');
    if (bg && BP.boardQuad) s += g(boardQuadSVG(BP.boardQuad) + `<path d="M${BP.boardQuad.join(' L')} Z" fill="transparent"/>`, 'class="hot" data-w="tableau"');
    else s += g(boardSVG(BD[0], BD[1], BD[2], BD[3], !bg) + `<rect x="${BD[0]}" y="${BD[1]}" width="${BD[2]}" height="${BD[3]}" fill="transparent"/>`, 'class="hot" data-w="tableau"');
    if (R.rain) s += L.rain(0, 0, 1000, 560, 'rp5', false);
    s += people(R, { ISI: 170, ROS: 330, LAR: 520, ALC: 680 }, 548);
    return s;
  }

  function marche5(R) {
    const bg = artBg(R);
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 460, '#e8dcc0', 'stroke="none"') + path('M0 0 L500 -40 L1000 0 L1000 60 L0 60 Z', '#7a8a8a');
      for (let x = 60; x < 1000; x += 180) s += `<line x1="${x}" y1="40" x2="${x}" y2="450" stroke="#5a6a6a" stroke-width="8"/>`;
      s += g(rect(540, 300, 420, 30, '#8a5a32') + rect(560, 330, 14, 120, '#6b4b2e') + rect(930, 330, 14, 120, '#6b4b2e'), 'class="hot" data-w="tissu"');
      for (let i = 0; i < 5; i++) s += g(path(`M${580 + i * 70} 120 L${620 + i * 70} 120 L${640 + i * 70} 260 L${560 + i * 70} 260 Z`, RED), 'class="hot" data-w="cape"');
      s += rect(-5, 450, 1010, 120, '#b8a48a', 'stroke="none"');
    }
    if (R.robe === 'etal') s += weddingDress((P().robe5 || {}).etal || [470, 330, 230], null);
    s += people(R, { ISI: 120, ROS: 260, SIM: 400, MLU: 700 }, 548);
    if (R.masque) s += maskOverlay(R.masque);
    return s;
  }

  function bureau5(R) {
    const bg = artBg(R), BB = B('bureau5'), night = R.light === 'nuit';
    let s = bg || '';
    const WIN = BB.window || [560, 60, 220, 330];
    if (!bg) {
      s += rect(-5, -5, 1010, 460, night ? '#4a3a2a' : '#d8c49a', 'stroke="none"');
      s += g(rect(WIN[0], WIN[1], WIN[2], WIN[3], night ? '#10183a' : '#8fd0f0') + `<line x1="${WIN[0] + WIN[2] / 2}" y1="${WIN[1]}" x2="${WIN[0] + WIN[2] / 2}" y2="${WIN[1] + WIN[3]}" stroke="${INK}" stroke-width="5"/>` +
        (night ? Array.from({ length: 6 }, (_, i) => circ(WIN[0] + 30 + i * 32, WIN[1] + WIN[3] - 40, 8, '#ffb040')).join('') : ''), 'class="hot" data-w="fenetre" data-o="fenetre"');
      s += g(rect(60, 300, 300, 24, '#6b4b2e') + rect(80, 324, 16, 120, '#5a3a22') + rect(320, 324, 16, 120, '#5a3a22') + rect(120, 270, 80, 30, '#2a4a6a'), 'class="hot" data-w="registre"');
      s += rect(-5, 450, 1010, 120, night ? '#3a2a1a' : '#8a6a42', 'stroke="none"');
    }
    if (R.robe === 'mur') s += weddingDress((P().robe5 || {}).mur || [440, 380, 250], 'robe');  // data-o only opens in the investigation
    s += strongbox(R);
    s += people(R, { LAR: 120, ALC: 250, SIM: 380, MLU: 520, ROS: 650, ISI: 940 }, 548);
    if (R.bourse) s += purseOverlay();
    return s;
  }

  function rue5(R) {
    const bg = artBg(R), BR = B('rue5'), night = R.light === 'nuit';
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 460, night ? '#141a3a' : '#8fd0f0', 'stroke="none"');
      s += g(rect(380, 60, 340, 390, night ? '#6a5a4a' : '#e8c89a') + rect(500, 330, 100, 120, '#4a2e1a'), 'class="hot" data-w="porte"');
      s += g(rect(560, 110, 80, 110, night ? '#ffcc66' : '#5a8ab0') + rect(540, 220, 120, 12, '#2a2a2a'), 'class="hot" data-w="fenetre"');
      s += g(rect(0, 80, 360, 370, night ? '#5a6a7a' : '#f0b8c8') + rect(40, 180, 260, 14, '#3a3a3a'), 'class="hot" data-w="balcon"');
      s += g(rect(740, 90, 270, 360, night ? '#4a6a5a' : '#b8e0b0'), 'class="hot" data-w="balcon"');
      s += rect(-5, 450, 1010, 120, night ? '#3a3a40' : '#c9bda0', 'stroke="none"');
      if (night) [100, 300, 700, 900].forEach(x => { s += g(`<line x1="${x}" y1="450" x2="${x}" y2="300" stroke="#5a3a22" stroke-width="6"/>` + circ(x, 296, 12, '#ffb040'), 'class="hot" data-w="lanterne"'); });
    }
    const SG = BR.sign || [430, 260, 240, 44];
    if (!bg) s += rect(SG[0], SG[1], SG[2], SG[3], '#f4ecd8');
    s += g(`<rect x="${SG[0]}" y="${SG[1]}" width="${SG[2]}" height="${SG[3]}" fill="transparent"/>` +
      txt(SG[0] + SG[2] / 2, SG[1] + SG[3] * 0.72, 'LARCHER · RHUM', Math.round(SG[3] * 0.55), night ? '#f0d890' : '#5a2a1a', `font-weight="bold" letter-spacing="3" textLength="${(SG[2] * 0.86).toFixed(0)}" lengthAdjust="spacingAndGlyphs"`), 'class="hot" data-w="rhum"');
    s += crowd(R);
    if (night) s += prop('PROP-charrette5', (P().charrette5 || {}).rue || [300, 520, 170], 'char', null,
      rect(170, 420, 260, 60, '#a8823a') + circ(210, 490, 30, '#6b4b2e') + circ(390, 490, 30, '#6b4b2e'));
    s += dancer(R);
    s += people(R, { ISI: 90, ROS: 380, SIM: 280, MLU: 820, LAR: 600 }, 548);
    return s;
  }

  function savane5(R) {
    const bg = artBg(R);
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 330, '#f0905a', 'stroke="none"') + circ(840, 270, 60, '#ffd060') + rect(-5, 300, 1010, 40, '#3a6a8a', 'stroke="none"');
      s += g(path('M420 420 L460 140 L540 140 L580 420 Z', '#d8a040') + circ(500, 120, 40, '#e8c090') + path('M470 84 L480 60 L500 78 L520 60 L530 84 Z', GOLD) +
        path('M380 440 Q500 300 620 440 Z', '#ff7a20') + path('M420 440 Q500 340 580 440 Z', '#ffd040'), 'class="hot" data-w="vaval"');
      s += rect(-5, 430, 1010, 140, '#4a5a2a', 'stroke="none"');
    }
    s += crowd(R);
    s += people(R, { ISI: 120, ROS: 240, SIM: 680, MLU: 790, LAR: 890, ALC: 970 }, 548);
    return s;
  }

  // the very last picture (Thursday morning, the harbour): the inspector eats accras before the boat home (KEY-FIN-5b)
  function fin5b(R) {
    const bg = artBg(R); if (bg) return bg;
    let s = rect(-5, -5, 1010, 330, '#7fc8f0', 'stroke="none"') + rect(-5, 250, 1010, 120, '#2bb3c0', 'stroke="none"') + rect(-5, 360, 1010, 210, '#c9bda0', 'stroke="none"');
    s += rect(330, 440, 120, 70, '#a8823a') + figure('ISI', 390, 470, { standing: false, pose: 'noirblanc', scale: 0.9 }) + figure('ROS', 560, 540, { standing: true }) + figure('MLU', 700, 540, { standing: true });
    s += g(path('M300 330 L330 400 L270 400 Z', '#c9a46a') + [0, 1, 2].map(k => circ(290 + k * 12, 396, 7, '#d9922a')).join(''), 'class="hot" data-w="accras"');
    return s;
  }
  function fin5(R) {
    const bg = artBg(R); if (bg) return bg;
    let s = rect(-5, -5, 1010, 570, '#f0905a', 'stroke="none"') + path('M380 520 Q500 280 620 520 Z', '#ff7a20');
    s += figure('ISI', 300, 540, { standing: true, pose: 'noirblanc' }) + figure('ROS', 420, 540, { standing: true, pose: 'noirblanc' }) + figure('SIM', 700, 540, { standing: true }) + figure('MLU', 820, 540, { standing: true, pose: 'noirblanc' });
    return s;
  }

  function render(R) {
    const inner = { port5, marche5, bureau5, rue5, savane5, fin5, fin5b }[R.place] || bureau5;
    return `<svg viewBox="0 0 1000 560" xmlns="http://www.w3.org/2000/svg" class="scene-svg" role="img">${inner(R)}<rect x="2" y="2" width="996" height="556" fill="none" stroke="${INK}" stroke-width="6"/></svg>`;
  }

  // ---------- close-ups (investigation) ----------
  const HUB_R = () => (window.CASE && window.CASE.investigation && window.CASE.investigation.render) || { place: 'bureau5', light: 'jour', coffre: 'ouvert', robe: 'mur' };
  const W = 'viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg"';
  function crop(R, box, extra = '') {
    let [x, y, w, h] = box;
    x = Math.max(0, Math.min(1000 - w, x)); y = Math.max(0, Math.min(560 - h, y));
    const bg = artBg(R) || ({ rue5, bureau5 }[R.place] || bureau5)(Object.assign({}, R, { who: [] }));
    return `<svg viewBox="${x} ${y} ${w} ${h}" xmlns="http://www.w3.org/2000/svg">${bg}${extra}</svg>`;
  }
  function paperHTML(title, lines) {
    return `<div class="paper" style="font-family: 'Comic Sans MS', 'Chalkboard SE', cursive"><div class="pp-head" style="font-size:24px">${title}</div>` +
      `<div style="font-size:19px; line-height:1.7; margin-top:10px">${lines.join('<br>')}</div></div>`;
  }
  function closeup(id, side) {
    const R = Object.assign({}, HUB_R());
    if (id === 'coffre' && side === 'back') {  // the lock: whole, not forced
      return `<svg ${W}><rect width="600" height="380" fill="#3a3f45"/><rect x="150" y="60" width="300" height="260" rx="14" fill="#6a7078" stroke="${INK}" stroke-width="5"/>` +
        `<circle cx="300" cy="170" r="34" fill="#c9a040" stroke="${INK}" stroke-width="4"/><path d="M290 160 a10 10 0 1 1 20 0 l-4 40 l-12 0 Z" fill="#1e1e1e"/>` +
        [[170, 80], [430, 80], [170, 300], [430, 300]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="9" fill="#9aa0a6" stroke="${INK}" stroke-width="2"/>`).join('') + '</svg>';
    }
    if (id === 'coffre') {  // the open strongbox: empty
      if (has('PROP-coffre5-ouvert')) return `<svg ${W}><rect width="600" height="380" fill="#d8c49a"/>${img('PROP-coffre5-ouvert', 300, 360, 330)}</svg>`;
      return `<svg ${W}><rect width="600" height="380" fill="#d8c49a"/><rect x="120" y="170" width="360" height="180" rx="8" fill="#4a4f55" stroke="${INK}" stroke-width="5"/>` +
        `<rect x="140" y="186" width="320" height="140" fill="#1e1e1e"/><path d="M120 170 L140 40 L500 40 L480 170 Z" fill="#5a6068" stroke="${INK}" stroke-width="5"/></svg>`;
    }
    if (id === 'montre') {  // Larcher's gold watch; on its chain, the strongbox key
      return `<svg ${W}><rect width="600" height="380" fill="#f4efe2"/><path d="M60 80 Q240 40 300 150" fill="none" stroke="${GOLD}" stroke-width="7" stroke-dasharray="2 6" stroke-linecap="round"/>` +
        `<circle cx="300" cy="230" r="110" fill="${GOLD}" stroke="${INK}" stroke-width="5"/><circle cx="300" cy="230" r="90" fill="#fbf7ea" stroke="${INK}" stroke-width="3"/>${L.hands(300, 230, 90, '9h00')}` +
        `<rect x="290" y="108" width="20" height="18" rx="4" fill="${GOLD}" stroke="${INK}" stroke-width="3"/>` +
        `<g transform="translate(470 210) rotate(20)"><circle cx="0" cy="0" r="18" fill="none" stroke="${INK}" stroke-width="8"/><circle cx="0" cy="0" r="18" fill="none" stroke="#9aa0a6" stroke-width="5"/>` +
        `<rect x="-5" y="16" width="10" height="80" fill="#9aa0a6" stroke="${INK}" stroke-width="2.5"/><rect x="5" y="66" width="20" height="9" fill="#9aa0a6" stroke="${INK}" stroke-width="2"/><rect x="5" y="82" width="15" height="9" fill="#9aa0a6" stroke="${INK}" stroke-width="2"/></g>` +
        `<path d="M410 200 Q440 170 460 196" fill="none" stroke="${GOLD}" stroke-width="5" stroke-dasharray="2 6" stroke-linecap="round"/></svg>`;
    }
    if (id === 'fenetre') {  // the office window seen from the street (the day picture), with the drop to the street measured: engine text
      const RS = B('rue5'), D = RS.drop || [612, 205, 470];  // [x of the arrow, balcony floor y, street y]
      const h = 450, w = h * 600 / 380, box = [500 - w / 2, 30, w, h];
      const lab = `<rect x="${D[0] + 14}" y="${(D[1] + D[2]) / 2 - 20}" width="70" height="40" rx="6" fill="#fbf7ea" stroke="${INK}" stroke-width="2.5"/>` +
        `<text x="${D[0] + 49}" y="${(D[1] + D[2]) / 2 + 9}" font-size="26" text-anchor="middle" fill="#8a2a22" ${HAND} font-weight="bold">4 m</text>`;
      return crop({ place: 'rue5', light: 'jour' }, box, `<defs><marker id="ar5" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto-start-reverse"><path d="M0 0 L8 4 L0 8 Z" fill="#8a2a22"/></marker></defs>` +
        `<line x1="${D[0]}" y1="${D[1] + 6}" x2="${D[0]}" y2="${D[2] - 6}" stroke="#8a2a22" stroke-width="5" marker-end="url(#ar5)" marker-start="url(#ar5)"/>` + lab);
    }
    if (id === 'robe') {  // the wedding dress; the pocket's stitches are engine-drawn
      const pk = (P().robe5 || {}).pocket || [0.56, 0.52, 0.8, 0.6];
      if (has('PROP-robe5')) {
        const a = has('PROP-robe5'), h = 360, w = h * a.w / a.h, x0 = 300 - w / 2, y0 = 370 - h;
        return `<svg ${W}><rect width="600" height="380" fill="#d8c49a"/>${img('PROP-robe5', 300, 370, h)}${pocketStitches(x0 + pk[0] * w, y0 + pk[1] * h, (pk[2] - pk[0]) * w, (pk[3] - pk[1]) * h)}</svg>`;
      }
      return `<svg ${W}><rect width="600" height="380" fill="#d8c49a"/><path d="M250 30 L350 30 L470 370 L130 370 Z" fill="${WHITE}" stroke="${INK}" stroke-width="4"/>` +
        `<rect x="320" y="190" width="80" height="70" fill="#f2efe4" stroke="${INK}" stroke-width="3"/>${pocketStitches(320, 190, 80, 40)}</svg>`;
    }
    if (id === 'masque') return `<svg ${W}><rect width="600" height="380" fill="#efe4c8"/>${maskArt(300, 370, 350, 7)}</svg>`;
    if (id === 'tableau') return `<svg ${W}><rect width="600" height="380" fill="#6b4b2e"/>${boardSVG(30, 25, 540, 330, true)}</svg>`;
    if (id === 'programme') return paperHTML('Carnaval de Fort-de-France · 1935', [
      '<b>Dimanche 3 mars</b> : le grand défilé. Toutes les couleurs !', '<b>Lundi 4 mars</b> : les mariages. En blanc !',
      '<b>Mardi 5 mars</b> : mardi gras. Les diables rouges !', '<b>Mercredi 6 mars</b> : noir et blanc. Au coucher du soleil, Vaval brûle.']);
    return '';
  }

  function portrait(id) {
    const pa = has('PORTRAIT-' + id);
    if (pa) return `<img class="portrait" src="${pa.src}" alt="">`;
    const fn = CHAR5[id]; if (!fn) return '';
    const top = { ISI: -252, ROS: -142, SIM: -204, MLU: -200, LAR: -206, ALC: -196 }[id] || -190;
    return `<svg viewBox="-60 ${top} 120 120" xmlns="http://www.w3.org/2000/svg" class="portrait">${fn({})}</svg>`;
  }

  window.ART = { render, closeup, portrait, figure, has };
})();
