/* ==========================================================================
   CASE 6 SCENES — Le Disque de Shanghai (the French Concession of Shanghai, January 1935)
   Loaded after game/src/art.js (shared helpers in window.ART_LIB) and replaces window.ART.
   Same contract as the other cases:
     data-w="<word key>"   → tap names the word
     data-c="<char id>"    → tap names the character
     data-o="<object id>"  → in investigation mode, opens the close-up
   Clue-critical things are drawn here from state, never baked into the art:
     the chimes panel (R.carillon = [phrases, hour strokes], timed like tools/sfx6.py), the hands of the Customs House
     clock on the quay and of Olga's wall clock (R.time), the inspector's watch (R.watch), the blank wax discs in the
     cabinet (R.waxes) and the boxed master with its "Prise 2" (R.box), the red recording lamp (R.rec), Olga's records
     (R.records: 12 or 13, the 13th thick and unlabelled), the printed record label (R.label: 'bertin' | 'vassiliev'),
     and every close-up (the cabinet, the disc from the box, the label, the Lotus card, the clock from the window).
   Positions come from art/layers.json (backgrounds.studio6.cabinet etc.) so they can be re-fitted to the real art.
   ========================================================================== */
(function () {
  const L = window.ART_LIB;
  const { INK, SKIN, g, rect, circ, ell, path, img, has, hotRect, eyes, brows, mouth, LAY } = L;
  const B = place => (LAY.backgrounds || {})[place] || {};
  const HAND = `font-family="'Comic Sans MS', 'Chalkboard SE', 'Segoe Print', cursive"`;
  const SERIF = `font-family="Georgia, 'Times New Roman', serif"`;
  const WAX = '#d9a441', WAX_D = '#a8741f', GOLD = '#e8b923';
  // text with its own font (ART_LIB's txt always sets Georgia, and a second font-family attribute would be ignored)
  const txt = (x, y, str, size = 18, fill = INK, extra = '') => `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="middle" ${/font-family/.test(extra) ? '' : SERIF} ${extra}>${str}</text>`;
  const PHRASE_S = 3.0, BONG0 = 0.8, BONG_S = 2.2;  // chime timing: keep in step with tools/sfx6.py

  // ---------- placeholder figures for the new cast (used until the pose art exists) ----------
  const head = (hy, r, o, skin = SKIN) => circ(0, hy, r, skin) + eyes(hy, r, false, false) + brows(hy, r) + mouth(hy, r, o.speaking ? 'o' : '');
  const CHAR6 = Object.assign({}, L.CHAR, {
    NGU(o) {  // slim young sergeant: dark-blue tunic, brass buttons, Sam Browne belt, kepi
      const hy = -168, r = 22;
      return rect(-24, -146, 48, 146, '#23344f', 'rx="8"') + [-120, -100, -80, -60].map(y => circ(0, y, 3, GOLD)).join('') +
        path('M-24 -140 L24 -60', 'none', 'stroke="#6b4b2e" stroke-width="5"') + rect(-24, -64, 48, 8, '#6b4b2e') +
        head(hy, r, o, '#e9c39a') + rect(-19, hy - r - 14, 38, 18, '#23344f', 'rx="3"') + rect(-22, hy - r + 2, 44, 5, '#16243a') + circ(0, hy - r - 6, 4, GOLD);
    },
    AHF(o) {  // boy of ten: padded blue cotton jacket, flat cap, a stack of newspapers under one arm
      const hy = -112, r = 20;
      return rect(-20, -92, 40, 60, '#3a6aa8', 'rx="8"') + rect(-16, -32, 13, 32, '#2a2a2a') + rect(3, -32, 13, 32, '#2a2a2a') +
        rect(16, -84, 30, 22, '#efe9d8', 'transform="rotate(-8 30 -74)"') + head(hy, r, o, '#efc9a0') + path(`M-21 ${hy - 8} Q0 ${hy - 34} 21 ${hy - 8} Z`, '#5a4a3a') + rect(-24, hy - 10, 30, 5, '#5a4a3a');
    },
    LIN(o) {  // young singer: long dark-red qipao, fur-collared coat, 1930s waved bob
      const hy = -170, r = 21;
      return path('M-22 0 L-18 -148 L18 -148 L22 0 Z', '#8a1f33') + path('M-30 -148 L-22 -40 L-14 -148 Z', '#3a3030') + path('M30 -148 L22 -40 L14 -148 Z', '#3a3030') +
        ell(0, -146, 26, 9, '#e8e0d0') + head(hy, r, o, '#f2d2b0') + path(`M-23 ${hy + 6} Q-26 ${hy - 30} 0 ${hy - 26} Q26 ${hy - 30} 23 ${hy + 6} Q12 ${hy - 10} 0 ${hy - 14} Q-12 ${hy - 10} -23 ${hy + 6} Z`, '#151515');
    },
    VAS(o) {  // tall thin Russian émigré: worn long dark coat, grey-streaked hair, violin case (or the violin, or the flat box)
      const hy = -192, r = 21;
      let held = rect(26, -96, 16, 70, '#3a2418', 'rx="6"');
      if (o.pose === 'violon') held = path('M-30 -150 L22 -128 L18 -116 L-34 -140 Z', '#8a4a1a') + path('M-60 -170 L40 -120', 'none', 'stroke="#d8c8a0" stroke-width="2"');
      if (o.pose === 'disque') held = rect(-30, -120, 60, 60, '#c9b48a', 'rx="3"');
      if (o.pose === 'carton') held += rect(-46, -110, 22, 80, '#5a4a6a', 'rx="2"');
      return rect(-22, -170, 44, 170, '#3a3444', 'rx="8"') + path('M-22 -170 L0 -130 L22 -170 Z', '#2a2632') + held +
        head(hy, r, o, '#efd6bc') + path(`M-21 ${hy - 6} Q0 ${hy - 32} 21 ${hy - 6} Q8 ${hy - 18} -21 ${hy - 6} Z`, '#7a7a7a');
    },
    BER(o) {  // round director: three-piece suit, bow tie, pointed grey beard, monocle
      const hy = -150, r = 25;
      return ell(0, -64, 42, 64, '#4a3a2a') + rect(-14, -110, 28, 60, '#d8c8a0') + path('M-10 -118 L0 -112 L10 -118 L10 -106 L0 -112 L-10 -106 Z', '#2a2a5a') +
        head(hy, r, o, '#f0c0a8') + path(`M-8 ${hy + 16} L0 ${hy + 34} L8 ${hy + 16} Z`, '#9a9a9a') + circ(9, hy - 3, 7, 'none', 'stroke-width="2"') +
        path(`M-24 ${hy - 6} Q0 ${hy - 30} 24 ${hy - 6} Q0 ${hy - 18} -24 ${hy - 6} Z`, '#8a8a8a');
    },
    OLG(o) {  // warm round Russian café owner: flowered shawl, apron, hair braided in a crown
      const hy = -150, r = 24;
      return ell(0, -66, 38, 66, '#3a4a7a') + path('M-36 -124 L0 -60 L36 -124 Z', '#c8402a') + [[-18, -110], [14, -104], [0, -86]].map(([x, y]) => circ(x, y, 5, '#f0c040')).join('') +
        rect(-22, -70, 44, 64, '#f4efe2') + head(hy, r, o, '#f2cdb0') + ell(0, hy - r + 4, 22, 8, '#c8a050');
    },
  });
  const LEGS = { ISI: 96, NGU: 0, AHF: 0, LIN: 0, VAS: 0, BER: 54, OLG: 0 };
  function figure(id, x, y, opts = {}) {
    const fn = CHAR6[id]; if (!fn) return '';
    let body = fn(opts);
    const Lg = LEGS[id];
    if (opts.standing && Lg) {
      body = rect(-22, -Lg, 18, Lg, '#3b3f44', 'rx="4"') + rect(4, -Lg, 18, Lg, '#3b3f44', 'rx="4"') +
        ell(-13, -4, 15, 7, INK) + ell(13, -4, 15, 7, INK) + `<g transform="translate(0 ${-Lg})">${body}</g>`;
    }
    return `<g class="char${opts.speaking ? ' speaking' : ''}" data-c="${id}" transform="translate(${x} ${y}) scale(${opts.scale || 1})">${body}</g>`;
  }

  // ---------- poses ----------
  function person(id, R, xDefault, y, scale) {
    const want = (R.pose || {})[id] || 'standing';
    const pose = [want, 'standing'].find(k => has(`POSE-${id}-${k}`));
    const pl = (LAY.characters || {})[R.place] || {};
    const cls = 'char' + (R.speaking === id ? ' speaking' : '');
    let x = ((pl.xPose || {})[`${id}-${want}`]) ?? ((pl.x || {})[id]) ?? xDefault;
    let yy = ((pl.yPose || {})[`${id}-${want}`]) ?? ((pl.y ?? y) + (((pl.dy || {})[id]) || 0));
    let k = 1;
    if (id === 'VAS' && R.vasFar) { const f = pl.far || [820, 430, 0.45]; x = f[0]; yy = f[1]; k = f[2]; }  // across the avenue, small
    if (pose && pl.h && pl.h[id]) {
      const h = (((pl.hPose || {})[`${id}-${pose}`]) || pl.h[id]) * k;
      const flip = (pl.flip || []).includes(id) ? ` transform="translate(${2 * x} 0) scale(-1 1)"` : '';
      return `<g class="${cls}" data-c="${id}"${flip}>${img(`POSE-${id}-${pose}`, x, yy, h)}</g>`;
    }
    return figure(id, x, yy, { standing: true, speaking: R.speaking === id, scale: (scale || 1) * k, pose: want });
  }
  function people(R, order, y, scale) {
    let s = '';
    const dy = ((LAY.characters || {})[R.place] || {}).dy || {};
    (R.who || []).map((id, i) => [id, i]).sort((a, b) => (dy[a[0]] || 0) - (dy[b[0]] || 0) || a[1] - b[1])
      .forEach(([id, i]) => { s += person(id, R, order[id] != null ? order[id] : 100 + i * 120, y, scale); });
    return s;
  }

  // ---------- backgrounds ----------
  const BG_ID = { quai6: 'BG-quai6', avenue6: 'BG-avenue6', fin6: 'KEY-FIN-6', fin6b: 'KEY-FIN-6b' };
  function bgId(R) {
    if (R.place === 'cafe6') return R.light === 'soir' && has('BG-cafe6-soir') ? 'BG-cafe6-soir' : 'BG-cafe6';
    if (R.place === 'studio6') return R.light === 'matin' && has('BG-studio6-matin') ? 'BG-studio6-matin' : 'BG-studio6';
    return BG_ID[R.place];
  }
  function artBg(R) {
    const a = has(bgId(R)); if (!a) return null;
    const s = Math.max(1000 / a.w, 560 / a.h), w = a.w * s, h = a.h * s;
    let out = `<image href="${a.src}" x="${((1000 - w) / 2).toFixed(1)}" y="${((560 - h) / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;
    (B(R.place).hotspots || []).forEach(hs => { out += hotRect(hs.r, (hs.c ? `data-c="${hs.c}"` : `data-w="${hs.w}"`) + (hs.o ? ` data-o="${hs.o}"` : '')); });
    return out;
  }
  function fog(on) {  // a few slow drifting bands of river mist (decoration only)
    if (!on) return '';
    let s = '<g pointer-events="none" opacity=".55">';
    [[60, 250, 340], [420, 300, 420], [700, 220, 380], [200, 380, 300]].forEach(([x, y, w], i) => {
      s += `<ellipse cx="${x}" cy="${y}" rx="${w / 2}" ry="18" fill="#f4f4f0"><animateTransform attributeName="transform" type="translate" values="0 0; ${40 + i * 10} 0; 0 0" dur="${14 + i * 3}s" repeatCount="indefinite"/></ellipse>`;
    });
    return s + '</g>';
  }

  // a clock face: blank (when the art drew its own hands, or has no art) or just a tap target
  function clockFace([cx, cy, r], paint) {
    if (!paint) return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="transparent"/>`;
    let t = `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#f4f1e6" stroke="${INK}" stroke-width="${Math.max(1, r / 12).toFixed(1)}"/>`;
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; t += `<line x1="${(cx + Math.sin(a) * r * .78).toFixed(1)}" y1="${(cy - Math.cos(a) * r * .78).toFixed(1)}" x2="${(cx + Math.sin(a) * r * .92).toFixed(1)}" y2="${(cy - Math.cos(a) * r * .92).toFixed(1)}" stroke="${INK}" stroke-width="${Math.max(.8, r / 16).toFixed(1)}"/>`; }
    return t;
  }

  // ---------- the chimes (clue-critical: the phrases and hour strokes are counted here) ----------
  // Each phrase (four little bells) lights up as the synthesized chime plays it; then each BONG of the hour bell.
  // c = [phrases, strokes, delay s]: the delay is where the chime falls inside a recording (the disc: ≈ 7 s); lit = drawn already lit (a close-up)
  function carillonPanel(c, cx = 500, y = 14, k = 1, litNow = false) {
    if (!c) return '';
    const [f, b] = c, d0 = c[2] || 0, GW = 58 * k, BW = 30 * k;
    const w = 74 * k + f * GW + (b ? 14 * k + b * BW : 0), h = 66 * k, x = cx - w / 2;
    const lit = t => litNow ? '' : `<animate attributeName="opacity" from=".18" to="1" begin="${(t + d0).toFixed(2)}s" dur=".25s" fill="freeze"/>`;
    const dim = litNow ? '1' : '.18';
    let s = `<g pointer-events="none"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${12 * k}" fill="rgba(251,247,234,.94)" stroke="${INK}" stroke-width="3"/>`;
    // the clock tower, small
    const tx = x + 30 * k, ty = y + h - 10 * k;
    s += rect(tx - 9 * k, ty - 44 * k, 18 * k, 44 * k, '#cfc4a8', 'stroke-width="2"') + path(`M${tx - 9 * k} ${ty - 44 * k} L${tx} ${ty - 56 * k} L${tx + 9 * k} ${ty - 44 * k} Z`, '#8a7a5a', 'stroke-width="2"') +
      circ(tx, ty - 32 * k, 6 * k, '#fbf7ea', 'stroke-width="1.5"');
    for (let i = 0; i < f; i++) {
      const gx = x + 64 * k + i * GW;
      let notes = `<rect x="${gx - 4 * k}" y="${y + 8 * k}" width="${GW - 8 * k}" height="${h - 16 * k}" rx="${8 * k}" fill="#f1e2b8" stroke="${INK}" stroke-width="2"/>`;
      [0, 1, 2, 3].forEach(j => {  // four bells of one phrase, at their pitch heights (high → low)
        const nx = gx + 6 * k + j * 10.5 * k, ny = y + (22 + [0, 6, 12, 22][j]) * k;
        notes += path(`M${nx - 5 * k} ${ny + 8 * k} Q${nx - 5 * k} ${ny - 4 * k} ${nx} ${ny - 5 * k} Q${nx + 5 * k} ${ny - 4 * k} ${nx + 5 * k} ${ny + 8 * k} Z`, GOLD, 'stroke-width="1.5"');
      });
      s += `<g opacity="${dim}">${notes}${lit(0.15 + i * PHRASE_S)}</g>`;
    }
    for (let j = 0; j < b; j++) {
      const bx = x + 64 * k + f * GW + 14 * k + j * BW + BW / 2 - 4 * k;
      s += `<g opacity="${dim}">${circ(bx, y + h / 2, 12 * k, '#7a5a2a', 'stroke-width="2"')}${circ(bx, y + h / 2, 5 * k, '#e8c060', 'stroke-width="1"')}${lit(0.15 + f * PHRASE_S + BONG0 + j * BONG_S)}</g>`;
    }
    return s + '</g>';
  }

  // ---------- the inspector's pocket watch (R.watch: its own wrong time) ----------
  function watchOverlay(t) {
    if (!t) return '';
    const x = 880, y = 120, r = 62;
    return g(`<circle cx="${x}" cy="${y - r - 8}" r="10" fill="none" stroke="${GOLD}" stroke-width="5"/>` + circ(x, y, r + 8, GOLD, 'stroke-width="3"') +
      L.clock(x, y, r, t).replace('class="hot" data-w="horloge" data-time="1"', ''), 'class="hot" data-w="montre"');
  }

  // ---------- the printed record label (clue-critical text) ----------
  function recordLabel(cx, cy, R0, who) {
    let s = circ(cx, cy, R0, '#151515', 'stroke-width="4"');
    for (let r = R0 - 8; r > R0 * 0.46; r -= 7) s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#2c2c2c" stroke-width="1.5"/>`;
    const lr = R0 * 0.44;
    s += circ(cx, cy, lr, '#f3e6c4', 'stroke-width="3"') + `<circle cx="${cx}" cy="${cy}" r="${lr - 6}" fill="none" stroke="#a8283e" stroke-width="2"/>`;
    const f = lr / 150;  // text sizes scale with the label
    s += txt(cx, cy - lr * 0.62, '★ DISQUES ÉTOILE ★', Math.round(20 * f), '#a8283e', `${SERIF} font-weight="bold" letter-spacing="2"`);
    s += txt(cx, cy - lr * 0.3, 'LA LUNE DE SHANGHAI', Math.round(25 * f), '#1d2a4a', `${SERIF} font-weight="bold" textLength="${(lr * 1.5).toFixed(0)}" lengthAdjust="spacingAndGlyphs"`);
    s += circ(cx, cy, 9 * f, '#151515', 'stroke-width="1"');
    s += txt(cx, cy + lr * 0.3, 'Chant : Lin Mei', Math.round(21 * f), '#1d2a4a', SERIF);
    s += txt(cx, cy + lr * 0.56, who === 'vassiliev' ? 'Musique : V. Vassiliev' : 'Musique : L. Bertin', Math.round(23 * f), '#a8283e', `${SERIF} font-weight="bold"`);
    return s;
  }
  const labelOverlay = who => `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.5)"/>` + g(recordLabel(500, 280, 250, who), 'class="hot" data-w="etiquette"');

  // ---------- the wax discs in the warm cabinet (counted here) and the boxed master ----------
  // cab = [x, y, w, h] of the cabinet's open inside; up to 5 blank discs (edge-on, amber) and the flat box.
  function cabinetInside(cab, n, box, k = 1) {
    const [x, y, w, h] = cab;
    let s = rect(x, y, w, h, '#3a3328', 'stroke-width="3"') + rect(x, y + h * 0.5 - 3, w, 6, '#7a6a4a') + rect(x + 4, y + h - 8, w - 8, 6, '#7a6a4a');
    const r = Math.min(w * 0.085, h * 0.2), shelfY = y + h * 0.5 - 3;  // the blank discs stand face-on in a row on the top shelf
    for (let i = 0; i < n; i++) {
      const dx = x + w * 0.5 + (i - 2) * w * 0.18, dy = shelfY - r - 1;
      s += `<circle cx="${dx.toFixed(1)}" cy="${dy.toFixed(1)}" r="${r.toFixed(1)}" fill="${WAX}" stroke="${INK}" stroke-width="${2 * k}"/>` +
        `<circle cx="${dx.toFixed(1)}" cy="${dy.toFixed(1)}" r="${(r * 0.62).toFixed(1)}" fill="none" stroke="${WAX_D}" stroke-width="${k}"/>` +
        `<circle cx="${dx.toFixed(1)}" cy="${dy.toFixed(1)}" r="${(r * 0.12).toFixed(1)}" fill="${INK}"/>` +
        `<path d="M${(dx - r * 0.55).toFixed(1)} ${(dy - r * 0.3).toFixed(1)} q${(r * 0.25).toFixed(1)} ${(-r * 0.35).toFixed(1)} ${(r * 0.6).toFixed(1)} ${(-r * 0.4).toFixed(1)}" fill="none" stroke="#f6dc98" stroke-width="${2 * k}"/>`;
    }
    if (box) {  // the flat box of the master on the bottom shelf, its handwritten label facing out
      const bw = w * 0.84, bh = h * 0.3, bx = x + (w - bw) / 2, by = y + h - 8 - bh;
      s += rect(bx, by, bw, bh, '#c9b48a', `stroke-width="${2.5 * k}"`) + rect(bx + bw * 0.12, by + bh * 0.18, bw * 0.76, bh * 0.64, '#fbf6e4', `stroke-width="${1.5 * k}"`) +
        txt(bx + bw / 2, by + bh * 0.47, 'La Lune de Shanghai', Math.max(8, Math.round(bh * 0.22)), '#1d3d6b', `${HAND} textLength="${(bw * 0.68).toFixed(0)}" lengthAdjust="spacingAndGlyphs"`) +
        txt(bx + bw / 2, by + bh * 0.72, 'Prise 2', Math.max(8, Math.round(bh * 0.22)), '#a8283e', `${HAND} font-weight="bold"`);
    }
    return s;
  }

  // the same, laid on the real cabinet's shelves (backgrounds.studio6.discShelf / boxShelf = [x, shelf top y, width])
  function cabinetOnArt(BS, n, box) {
    const [dx0, dy0, dw] = BS.discShelf, [bx0, by0, bw0] = BS.boxShelf;
    const r = dw * 0.09;
    let s = '';
    for (let i = 0; i < n; i++) {
      const cx = dx0 + dw * 0.5 + (i - 2) * dw * 0.19, cy = dy0 - r - 1;
      s += `<circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${r.toFixed(1)}" fill="${WAX}" stroke="${INK}" stroke-width="1.6"/><circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${(r * .6).toFixed(1)}" fill="none" stroke="${WAX_D}" stroke-width="1"/><circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${(r * .14).toFixed(1)}" fill="${INK}"/>`;
    }
    if (box) {
      const bw = bw0 * 0.9, bh = bw * 0.36, bx = bx0 + (bw0 - bw) / 2, by = by0 - bh;
      s += rect(bx, by, bw, bh, '#c9b48a', 'stroke-width="2"') + rect(bx + bw * .1, by + bh * .16, bw * .8, bh * .68, '#fbf6e4', 'stroke-width="1"') +
        txt(bx + bw / 2, by + bh * .46, 'La Lune de Shanghai', Math.round(bh * .22), '#1d3d6b', `${HAND} textLength="${(bw * .72).toFixed(0)}" lengthAdjust="spacingAndGlyphs"`) +
        txt(bx + bw / 2, by + bh * .74, 'Prise 2', Math.round(bh * .24), '#a8283e', `${HAND} font-weight="bold"`);
    }
    return s;
  }

  // ---------- Olga's record shelf (counted here: 12, then 13 with one thick, unlabelled wax disc) ----------
  function shelfRecords(sh, n, k = 1) {
    const [x, y, w, h] = sh, COL = ['#a8283e', '#2a5a8a', '#3a7a4a', '#c8902a', '#6a3a7a', '#1d3d6b', '#8a5a2a', '#2a6a6a', '#b8582a', '#4a4a8a', '#7a2a2a', '#3a5a2a'];
    let s = '', cx = x + 6;
    const sw = (w - 12) / 15.5;  // a sleeve's thickness; the thirteenth is a fat wax disc in plain paper
    for (let i = 0; i < n; i++) {
      const thick = i === 12, ww = thick ? sw * 2.2 : sw * 0.9;
      s += rect(cx, y + h * (thick ? 0.02 : 0.06), ww, h * (thick ? 0.98 : 0.94), thick ? '#e8dcc0' : COL[i % 12], `stroke-width="${1.8 * k}"`);
      if (!thick) s += rect(cx + ww * 0.2, y + h * 0.3, ww * 0.6, h * 0.18, '#f6efd8', 'stroke-width="1"');
      cx += ww + sw * 0.12;
    }
    return s;
  }

  // ---------- the same on the real art, in the shelves' own perspective (layers: backgrounds.<place>.recordShelf / discStack / boxSpot) ----------
  // A point at parameter t along a receding edge, with perspective-correct spacing: the ends' depths are 1/h (h = the screen height of
  // the same object at each end), so equal steps in the room become shorter steps towards the far end.
  const lerpPersp = (A, B, hA, hB, t) => { const a = (1 - t) / hA, b = t / hB, k = a + b; return [(A[0] * a + B[0] * b) / k, (A[1] * a + B[1] * b) / k]; };
  const hPersp = (hA, hB, t) => 1 / ((1 - t) / hA + t / hB);
  // an image whose rectangle is mapped onto the parallelogram (bottom-left p0, bottom-right p1, height h going straight up)
  function imgOnSlice(a, p0, p1, h) {
    const m = [(p1[0] - p0[0]) / a.w, (p1[1] - p0[1]) / a.w, 0, h / a.h, p0[0], p0[1]];  // image y in [-a.h, 0] → from p0 up to p0 - h
    return `<g transform="matrix(${m.map(v => v.toFixed(4)).join(' ')})"><image href="${a.src}" x="0" y="${-a.h}" width="${a.w}" height="${a.h}" preserveAspectRatio="none"/></g>`;
  }
  // Olga's records: twelve coloured spines and (13th) the thick plain one, standing along the front of the bottom board
  function shelfOnArt(RS, n) {
    const parts = [...Array(12).keys()].map(i => has('PROP-disque6-' + (i + 1))), thick = has('PROP-disque6-cire');
    if (parts.some(x => !x) || !thick) return null;
    const [A, B] = RS.base, [hA, hB] = RS.h, [t0, t1] = RS.fill || [0.04, 0.96];
    const u = (t1 - t0) / (12 * 1.18 + 3.2), gap = u * 0.18;  // twelve spines + the thick one fill the board when all thirteen are there
    let t = t0, s = '';
    for (let i = 0; i < n; i++) {
      const thk = i === 12, du = thk ? u * 3 : u, a = thk ? thick : parts[i];
      const p0 = lerpPersp(A, B, hA, hB, t), p1 = lerpPersp(A, B, hA, hB, t + du);
      s += imgOnSlice(a, p0, p1, hPersp(hA, hB, t + du / 2) * (thk ? 1.02 : 0.94));
      t += du + gap;
    }
    return s;
  }
  // the blank wax discs, lying in a stack on the cabinet's lower shelf (each disc's thick edge shows: easy to count)
  function stackOnArt(DS, n, P) {
    const a = has('PROP-cire6'); if (!a || !n) return a ? '' : null;
    const w = DS.w, h = w * a.h / a.w, step = h * (P.band || 0.3), [x, y] = DS.base;
    let s = '';
    for (let i = 0; i < n; i++) s += `<image href="${a.src}" x="${(x - w / 2).toFixed(1)}" y="${(y - h - i * step).toFixed(1)}" width="${w}" height="${h.toFixed(1)}"/>`;
    return `<g transform="translate(${x} ${y}) matrix(1 ${DS.shear || 0} 0 1 0 0) translate(${-x} ${-y})">${s}</g>`;
  }
  // the boxed master standing on the top shelf; its paper label is written by the engine on the label's corners in the art (props.boite6.label)
  function boxOnArt(BX, P) {
    const a = has('PROP-boite6'); if (!a) return null;
    const w = BX.w, h = w * a.h / a.w, [x, y] = BX.base, sh = BX.shear || 0;
    const q = (P.label || [[.3, .35], [.75, .33], [.76, .6], [.31, .62]]).map(([u, v]) => [x - w / 2 + u * w, y - h + v * h]);
    const [TL, TR, , BL] = q, lw = Math.hypot(TR[0] - TL[0], TR[1] - TL[1]), lh = Math.hypot(BL[0] - TL[0], BL[1] - TL[1]);
    const m = [(TR[0] - TL[0]) / lw, (TR[1] - TL[1]) / lw, (BL[0] - TL[0]) / lh, (BL[1] - TL[1]) / lh, TL[0], TL[1]];
    const label = `<g transform="matrix(${m.map(v => v.toFixed(4)).join(' ')})">` +
      txt(lw / 2, lh * 0.42, 'La Lune de Shanghai', Math.max(4, lh * 0.26).toFixed(1), '#1d3d6b', `${HAND} textLength="${(lw * 0.9).toFixed(1)}" lengthAdjust="spacingAndGlyphs"`) +
      txt(lw / 2, lh * 0.8, 'Prise 2', Math.max(4, lh * 0.3).toFixed(1), '#a8283e', `${HAND} font-weight="bold"`) + '</g>';
    return `<g transform="translate(${x} ${y}) matrix(1 ${sh} 0 1 0 0) translate(${-x} ${-y})"><image href="${a.src}" x="${(x - w / 2).toFixed(1)}" y="${(y - h).toFixed(1)}" width="${w}" height="${h.toFixed(1)}"/>${label}</g>`;
  }
  // a magnified view of a region of the scene itself (background + overlays), framed: the zoom shows exactly what the scene shows
  function zoomInset(inner, box, frame, id = 'zi') {  // a clipped, scaled group (no nested <svg>: tools address the scene's one <svg>)
    const [bx, by, bw, bh] = box, [fx, fy, fw, fh] = frame, k = Math.min(fw / bw, fh / bh);
    return `<rect x="${fx - 6}" y="${fy - 6}" width="${fw + 12}" height="${fh + 12}" rx="8" fill="#2a2420" stroke="${INK}" stroke-width="5"/>` +
      `<clipPath id="${id}"><rect x="${fx}" y="${fy}" width="${fw}" height="${fh}"/></clipPath>` +
      `<g clip-path="url(#${id})"><g transform="translate(${(fx - bx * k).toFixed(2)} ${(fy - by * k).toFixed(2)}) scale(${k.toFixed(4)})">${inner}</g></g>`;
  }


  // ---------- places ----------
  function quai(R) {
    const bg = artBg(R), BQ = B('quai6');
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 330, '#c9cfd2', 'stroke="none"') + rect(-5, 320, 1010, 120, '#7d8a86', 'stroke="none"');
      s += g(rect(560, 40, 90, 290, '#d9cfb4') + path('M560 40 L605 0 L650 40 Z', '#8a7a5a') + rect(480, 170, 250, 160, '#d9cfb4'), 'class="hot" data-w="douane"');
      s += g(path('M100 360 L300 360 L280 400 L120 400 Z', '#3a3a3a') + rect(160, 300, 20, 60, '#3a3a3a'), 'class="hot" data-w="bateau"');
      s += hotRect([0, 330, 1000, 100], 'data-w="fleuve"');
      s += rect(-5, 430, 1010, 140, '#b0a894', 'stroke="none"');
    }
    const CK = BQ.clock || [605, 88, 26];
    s += g(clockFace(CK, !bg || BQ.clockFace) + L.hands(CK[0], CK[1], CK[2], R.time).replace(/stroke-width="5"/, `stroke-width="${Math.max(2, CK[2] / 6).toFixed(1)}"`).replace(/stroke-width="3"/, `stroke-width="${Math.max(1.5, CK[2] / 9).toFixed(1)}"`), 'class="hot" data-w="horloge" data-time="1"');
    s += (bg ? '' : fog(R.fog)) + people(R, { ISI: 300, NGU: 470, AHF: 620 }, 548);  // the real art has its own mist
    return s + watchOverlay(R.watch) + carillonPanel(R.carillon);
  }

  function avenue(R) {
    const bg = artBg(R);
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 300, '#cfd6da', 'stroke="none"') + rect(-5, 290, 1010, 280, '#9a948a', 'stroke="none"');
      [60, 220, 780, 940].forEach(x => { s += g(rect(x - 6, 120, 12, 190, '#6b5b4b') + path(`M${x} 120 l-50 -60 M${x} 120 l40 -70 M${x} 150 l-40 -30`, 'none', 'stroke="#6b5b4b" stroke-width="5"'), 'class="hot" data-w="arbre"'); });
      s += g(rect(330, 170, 330, 140, '#2f6a4a', 'rx="10"') + [350, 420, 490, 560].map(x => rect(x, 190, 55, 50, '#cfe2e8')).join('') + path('M495 170 L470 120 L520 120', 'none', 'stroke-width="3"'), 'class="hot" data-w="tramway"');
      s += path('M-5 380 L1005 380 M-5 400 L1005 400', 'none', 'stroke="#5a5a5a" stroke-width="4"');
      s += g(path('M500 300 L500 560', 'none', 'stroke="#d8d0c0" stroke-width="6" stroke-dasharray="20 14"'), 'class="hot" data-w="frontiere"');
    }
    s += people(R, { ISI: 140, NGU: 280, AHF: 400, VAS: 760, LIN: 860, BER: 640 }, 548);
    return s + carillonPanel(R.carillon);
  }

  function cafe(R) {
    const bg = artBg(R), BC = B('cafe6');
    let s = bg || '';
    if (!bg) {
      const night = R.light === 'soir';
      s += rect(-5, -5, 1010, 460, night ? '#7a4a3a' : '#c99a72', 'stroke="none"') + rect(-5, 448, 1010, 120, '#6a4a32', 'stroke="none"');
      s += g(rect(40, 210, 260, 120, '#6b4b2e') + ell(170, 190, 40, 50, '#c8a040') + rect(160, 120, 20, 30, '#c8a040'), 'class="hot" data-w="samovar"');
      s += g(rect(640, 120, 300, 16, '#6b4b2e'), 'class="hot" data-w="disque"');
      s += g(rect(360, 300, 200, 14, '#7a5232') + rect(445, 314, 16, 120, '#6b4b2e'), 'class="hot" data-w="the"');
      s += g(rect(560, 240, 70, 60, '#7a5232') + path('M590 240 Q620 170 660 160 L670 200 Q630 200 605 240 Z', '#c8a040'), 'class="hot" data-w="gramophone"');
    }
    const SH = BC.shelf || [650, 64, 270, 56];
    const recs = R.records ? ((bg && BC.recordShelf && shelfOnArt(BC.recordShelf, R.records)) || shelfRecords(SH, R.records)) : '';
    if (R.records) s += g(`<rect x="${SH[0]}" y="${SH[1]}" width="${SH[2]}" height="${SH[3]}" fill="transparent"/>` + recs, 'class="hot" data-w="disque"');
    const PD = BC.pendule || [470, 90, 34];
    s += g(clockFace(PD, !bg || BC.clockFace) + L.hands(PD[0], PD[1], PD[2], R.time), 'class="hot" data-w="pendule" data-time="1"');
    s += people(R, { ISI: 120, NGU: 240, OLG: 380, VAS: 800, LIN: 520, BER: 640, AHF: 900 }, 548);
    if (R.shelfZoom && R.records) {  // Olga's shelf, magnified (the scene itself, cropped), so the records can be counted on any screen
      if (bg && BC.shelfZoom) {
        const zb = BC.shelfZoom, k = Math.min(760 / zb[2], 380 / zb[3]), fw = zb[2] * k, fh = zb[3] * k;
        s += g(zoomInset(bg + recs, zb, [500 - fw / 2, 30, fw, fh], 'zi-shelf'), 'class="hot" data-w="disque"');
      } else {
        const [x, y, w, h] = SH, k = 3.2, W2 = w * k + 40, H2 = h * k + 46, X = 500 - W2 / 2, Y = 40;
        s += g(`<rect x="${X}" y="${Y}" width="${W2}" height="${H2}" rx="10" fill="#8a5a32" stroke="${INK}" stroke-width="4"/>` +
          `<g transform="translate(${X + 20 - x * k} ${Y + 14 - y * k}) scale(${k})">${shelfRecords(SH, R.records, 1 / k)}</g>` +
          `<rect x="${X + 10}" y="${Y + 14 + h * k}" width="${W2 - 20}" height="14" fill="#5a3a20" stroke="${INK}" stroke-width="3"/>`, 'class="hot" data-w="disque"');
      }
    }
    if (R.label) s += labelOverlay(R.label);
    return s;
  }

  function studio(R) {
    const bg = artBg(R), BS = B('studio6');
    let s = bg || '';
    if (!bg) {
      const morning = R.light === 'matin';
      s += rect(-5, -5, 1010, 460, morning ? '#d8d2c4' : '#b8a888', 'stroke="none"') + rect(-5, 448, 1010, 120, '#5a4a3a', 'stroke="none"');
      s += g(rect(40, 60, 180, 200, '#cfd8dc') + rect(120, 110, 22, 120, '#9a9a8a') + path('M120 110 L131 90 L142 110 Z', '#8a7a5a'), 'class="hot" data-w="fenetre"');
      s += g(rect(260, 300, 160, 100, '#3a3a3a') + ell(340, 296, 60, 14, WAX), 'class="hot" data-w="machine"');
      s += g(rect(460, 120, 8, 200, '#555') + rect(440, 100, 48, 30, '#888', 'rx="6"'), 'class="hot" data-w="micro"');
      s += g(rect(560, 280, 180, 120, '#1e1e1e') + rect(560, 270, 180, 16, '#f4f4f0'), 'class="hot" data-w="piano"');
    }
    const CB = BS.cabinet || [790, 150, 150, 260];
    if (!bg) s += rect(CB[0] - 8, CB[1] - 8, CB[2] + 16, CB[3] + 16, '#6a6a6a');
    const P6 = LAY.props || {};
    const onArt = bg && BS.discStack ? [stackOnArt(BS.discStack, R.waxes || 0, P6.cire6 || {}), R.box ? boxOnArt(BS.boxSpot, P6.boite6 || {}) : ''] : null;
    const inCab = onArt && onArt.every(x => x !== null) ? onArt.join('') : bg && BS.discShelf ? cabinetOnArt(BS, R.waxes || 0, R.box) : cabinetInside(BS.cabinetInside || CB, R.waxes || 0, R.box);
    s += g(`<rect x="${CB[0]}" y="${CB[1]}" width="${CB[2]}" height="${CB[3]}" fill="transparent"/>` + inCab, 'class="hot" data-w="armoire" data-o="armoire"');
    const LP = BS.lamp || [500, 40, 14];
    s += g((bg ? '' : circ(LP[0], LP[1], LP[2], '#6a2a22', 'stroke-width="2.5"')) +
      (R.rec ? `<circle cx="${LP[0]}" cy="${LP[1]}" r="${LP[2] * 2.4}" fill="#ff3a2a" opacity=".35"><animate attributeName="opacity" values=".45;.12;.45" dur="1s" repeatCount="indefinite"/></circle><circle cx="${LP[0]}" cy="${LP[1]}" r="${LP[2]}" fill="#ff5a3a" opacity=".85"/>`
        : `<circle cx="${LP[0]}" cy="${LP[1]}" r="${LP[2] * 1.05}" fill="#1a0a08" opacity=".55"/>`), 'class="hot" data-w="lampe"');
    s += people(R, { ISI: 90, NGU: 200, BER: 330, LIN: 450, VAS: 590, OLG: 700, AHF: 760 }, 548);
    if (R.cabZoom) {  // the open cabinet, magnified (the scene itself, cropped), so the wax discs can be counted on any screen
      s += `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.35)"/>`;
      if (bg && BS.zoom && onArt) {
        const zb = BS.zoom, k = Math.min(520 / zb[3], 460 / zb[2]), fw = zb[2] * k, fh = zb[3] * k;
        s += g(zoomInset(bg + inCab, zb, [500 - fw / 2, 20, fw, fh], 'zi-cab'), 'class="hot" data-w="armoire"');
      } else s += g(`<rect x="330" y="40" width="340" height="400" rx="10" fill="#7a7a7a" stroke="${INK}" stroke-width="5"/>` + cabinetInside([350, 58, 300, 364], R.waxes || 0, R.box, 1.6), 'class="hot" data-w="armoire"');
    }
    if (R.label) s += labelOverlay(R.label);
    return s + carillonPanel(R.carillon);
  }

  function fin(R) {
    const bg = artBg(R);
    if (bg) return bg;
    return cafe(Object.assign({}, R, { place: 'cafe6', label: null }));
  }

  // the very last picture (noon, the last day): Ah-Fu teaches the inspector to eat soup dumplings (KEY-FIN-6b); the chimes panel can sit on it
  function fin6b(R) {
    const bg = artBg(R);
    let s = bg || '';
    if (!bg) {
      s += rect(-5, -5, 1010, 570, '#e8dcc4', 'stroke="none"') + rect(300, 330, 420, 30, '#7a5232') + ell(510, 320, 60, 22, '#d8b878');
      s += figure('ISI', 380, 548, { standing: true }) + figure('AHF', 560, 548, { standing: true }) + figure('NGU', 700, 548, { standing: true });
    }
    return s + carillonPanel(R.carillon);
  }

  function render(R) {
    const inner = { quai6: quai, avenue6: avenue, cafe6: cafe, studio6: studio, fin6: fin, fin6b }[R.place] || studio;
    return `<svg viewBox="0 0 1000 560" xmlns="http://www.w3.org/2000/svg" class="scene-svg" role="img">${inner(R)}<rect x="2" y="2" width="996" height="556" fill="none" stroke="${INK}" stroke-width="6"/></svg>`;
  }

  // ---------- close-ups (investigation) ----------
  const HUB_R = () => (window.CASE && window.CASE.investigation && window.CASE.investigation.render) || { place: 'studio6', light: 'matin', waxes: 2, box: true };
  const W = 'viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg"';
  function closeup(id) {
    const R = Object.assign({}, HUB_R());
    if (id === 'armoire' && has('PROP-cire6') && has('PROP-boite6') && artBg(R) && B('studio6').zoom) {  // the real cabinet, magnified: the box, and the stack of discs
      const BS = B('studio6'), P6 = LAY.props || {};
      const inner = artBg(R) + stackOnArt(BS.discStack, R.waxes || 0, P6.cire6 || {}) + (R.box ? boxOnArt(BS.boxSpot, P6.boite6 || {}) : '');
      const bz = BS.zoomBox || [878, 178, 58, 64], sz = BS.zoomStack || [864, 352, 64, 68];
      return `<svg ${W}><rect width="600" height="380" fill="#2a2420"/>${zoomInset(inner, bz, [18, 40, 270, 300], 'zi-arm1')}${zoomInset(inner, sz, [312, 40, 270, 300], 'zi-arm2')}</svg>`;
    }
    if (id === 'armoire') return `<svg ${W}><rect width="600" height="380" fill="#5a5a5a"/><rect x="150" y="14" width="300" height="352" fill="#7a7a7a" stroke="${INK}" stroke-width="4"/>` +
      cabinetInside([166, 30, 268, 320], R.waxes || 0, R.box, 1.4) + `<rect x="230" y="366" width="140" height="10" fill="#e86a2a" opacity=".7"/></svg>`;
    if (id === 'disque') {  // the disc from the box on the studio machine: plain wax, no number scratched in the centre
      let s = `<svg ${W}><rect width="600" height="380" fill="#3a3328"/><rect x="40" y="240" width="520" height="120" rx="8" fill="#2a2a2a" stroke="${INK}" stroke-width="4"/>` +
        `<ellipse cx="300" cy="236" rx="210" ry="74" fill="${WAX}" stroke="${INK}" stroke-width="4"/>`;
      for (let r = 200; r > 70; r -= 12) s += `<ellipse cx="300" cy="236" rx="${r}" ry="${r * 0.35}" fill="none" stroke="${WAX_D}" stroke-width="1.2" opacity=".7"/>`;
      s += `<ellipse cx="300" cy="236" rx="56" ry="20" fill="#e8b860" stroke="${WAX_D}" stroke-width="2"/><circle cx="300" cy="236" r="5" fill="${INK}"/>` +
        path('M500 150 L420 214', 'none', 'stroke="#9a9a9a" stroke-width="8" stroke-linecap="round"') + circ(500, 150, 16, '#6a6a6a') +
        txt(300, 242, '?', 26, '#a8741f', `${HAND} font-weight="bold"`);
      return s + carillonPanel([1, 0], 300, 16, 1.1, true) + '</svg>';
    }
    if (id === 'etiquette') return `<svg ${W}><rect width="600" height="380" fill="#efe4c8"/>${recordLabel(300, 190, 175, 'bertin')}</svg>`;
    if (id === 'carte') return `<svg ${W}><rect width="600" height="380" fill="#5a4a3a"/><g transform="rotate(-3 300 190)">` +
      `<rect x="90" y="70" width="420" height="240" rx="6" fill="#fbf6e4" stroke="${INK}" stroke-width="4"/>` +
      path('M300 150 Q276 118 300 92 Q324 118 300 150 Z M300 150 Q256 136 246 104 Q284 108 300 150 Z M300 150 Q344 136 354 104 Q316 108 300 150 Z', '#e88aa0', 'stroke-width="2"') +
      txt(300, 188, 'DISQUES LOTUS', 34, '#1d3d6b', `${SERIF} font-weight="bold" letter-spacing="3"`) + txt(300, 218, 'M. Chen · Rue de Nankin', 21, '#1d3d6b', SERIF) +
      txt(300, 270, 'Vendredi, 10 h', 30, '#a8283e', `${HAND} font-weight="bold"`) + '</g></svg>';
    if (id === 'fenetre') {  // the Customs House clock across the roofs, from the open window (its hands at the hub's time)
      const a = has('BG-quai6'), CK = B('quai6').clock || [605, 88, 26];
      if (a) {
        const w = CK[2] * 12, h = w * 380 / 600;
        const x = Math.max(0, Math.min(1000 - w, CK[0] - w / 2)), y = Math.max(0, Math.min(560 - h, CK[1] - h * 0.35));
        return `<svg viewBox="${x} ${y} ${w} ${h}" xmlns="http://www.w3.org/2000/svg">${artBg({ place: 'quai6' })}${L.hands(CK[0], CK[1], CK[2], R.time)}` +
          `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="#6b4b2e" stroke-width="${w / 40}"/></svg>`;
      }
      return `<svg ${W}><rect width="600" height="380" fill="#c9cfd2"/>${rect(250, 60, 100, 320, '#d9cfb4')}${path('M250 60 L300 10 L350 60 Z', '#8a7a5a')}${L.clock(300, 130, 36, R.time).replace('class="hot" data-w="horloge" data-time="1"', '')}<rect x="6" y="6" width="588" height="368" fill="none" stroke="#6b4b2e" stroke-width="12"/></svg>`;
    }
    return '';
  }

  function portrait(id) {
    const pa = has('PORTRAIT-' + id);
    if (pa) return `<img class="portrait" src="${pa.src}" alt="">`;
    const fn = CHAR6[id]; if (!fn) return '';
    const top = { ISI: -252, NGU: -210, AHF: -150, LIN: -212, VAS: -234, BER: -196, OLG: -196 }[id] || -200;
    return `<svg viewBox="-60 ${top} 120 120" xmlns="http://www.w3.org/2000/svg" class="portrait">${fn({})}</svg>`;
  }

  window.ART = { render, closeup, portrait, figure, has };
})();
