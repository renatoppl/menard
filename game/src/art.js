/* ==========================================================================
   PLACEHOLDER ART — flat-colour SVG in a "ligne claire" spirit.
   Replace later with Nano Banana Pro layers (see art/prompts/).
   Every interactive thing carries:
     data-w="<word key>"   → tap names the word (story + hub)
     data-c="<char id>"    → tap names the character
     data-o="<object id>"  → in investigation mode, opens the close-up
   Clue-critical counts (suitcases, pelotes) are drawn FROM STATE, never baked
   into an image, so the art can never contradict the puzzle.
   ========================================================================== */
(function () {
  const INK = '#1b1b1b', SKIN = '#f2d3b5';
  const S = 'stroke="' + INK + '" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"';

  // ---------- small helpers ----------
  const g = (inner, attrs = '') => `<g ${attrs}>${inner}</g>`;
  const rect = (x, y, w, h, fill, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" ${S} ${extra}/>`;
  const circ = (cx, cy, r, fill, extra = '') => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fill}" ${S} ${extra}/>`;
  const ell = (cx, cy, rx, ry, fill, extra = '') => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="${fill}" ${S} ${extra}/>`;
  const path = (d, fill = 'none', extra = '') => `<path d="${d}" fill="${fill}" ${S} ${extra}/>`;
  const txt = (x, y, s, size = 18, fill = INK, extra = '') => `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" font-family="Georgia, serif" text-anchor="middle" ${extra}>${s}</text>`;

  // ---------- real art layers (art/layers.json + files present in art/final/) ----------
  // window.LAYERS is embedded by tools/build.py: { ...layers.json, available: { ID: {src, w, h} } }.
  // Every drawing function below first asks has(ID); if the file isn't there yet, it draws the SVG placeholder.
  const LAY = window.LAYERS || { available: {}, backgrounds: {}, characters: {}, props: {} };
  const has = id => (LAY.available || {})[id] || null;
  // bottom-centre anchored image, height h (scene units)
  function img(id, cx, bottom, h, attrs = '') {
    const a = has(id); if (!a) return '';
    const w = h * a.w / a.h;
    return `<image href="${a.src}" x="${(cx - w / 2).toFixed(1)}" y="${(bottom - h).toFixed(1)}" width="${w.toFixed(1)}" height="${h}" ${attrs}/>`;
  }
  const hotRect = (r, attrs) => `<rect x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}" fill="transparent" class="hot" ${attrs}/>`;
  const P = LAY.props || {};

  function eyes(hy, r, asleep, glasses) {
    let s = '';
    const ex = r * 0.38, ey = hy - r * 0.1;
    if (asleep) {
      s += path(`M${-ex - 6} ${ey} q6 5 12 0`) + path(`M${ex - 6} ${ey} q6 5 12 0`);
    } else {
      s += `<circle cx="${-ex}" cy="${ey}" r="3.2" fill="${INK}"/><circle cx="${ex}" cy="${ey}" r="3.2" fill="${INK}"/>`;
    }
    if (glasses) s += `<circle cx="${-ex}" cy="${ey}" r="8" fill="none" ${S} stroke-width="2"/><circle cx="${ex}" cy="${ey}" r="8" fill="none" ${S} stroke-width="2"/><line x1="${-ex + 8}" y1="${ey}" x2="${ex - 8}" y2="${ey}" ${S} stroke-width="2"/>`;
    return s;
  }
  function brows(hy, r, big) {
    const ex = r * 0.38, by = hy - r * 0.42, w = big ? 13 : 8, sw = big ? 6 : 3;
    return `<line x1="${-ex - w}" y1="${by + 2}" x2="${-ex + w}" y2="${by - 3}" stroke="${big ? '#8c8c8c' : INK}" stroke-width="${sw}" stroke-linecap="round"/>` +
           `<line x1="${ex - w}" y1="${by - 3}" x2="${ex + w}" y2="${by + 2}" stroke="${big ? '#8c8c8c' : INK}" stroke-width="${sw}" stroke-linecap="round"/>`;
  }
  function mouth(hy, r, kind) {
    const my = hy + r * 0.45;
    if (kind === 'o') return `<ellipse cx="0" cy="${my}" rx="4" ry="5" fill="${INK}"/>`;
    return path(`M-7 ${my} q7 5 14 0`);
  }

  // ---------- characters (origin = seat / ground centre, y up is negative) ----------
  const CHAR = {
    ISI(o) { // very tall, stooped, grey coat, green scarf, bowler, round glasses, huge brows
      const hy = -188, r = 26;
      return rect(-36, -158, 72, 158, '#8a949b', 'rx="10"') +
        rect(-44, -98, 14, 86, '#8a949b', 'rx="6"') + rect(30, -98, 14, 86, '#8a949b', 'rx="6"') +
        path('M-30 -158 L30 -158 L22 -140 L-22 -140 Z', '#3f7d4e') + rect(8, -142, 12, 46, '#3f7d4e') +
        g(circ(0, hy, r, SKIN) + path(`M2 ${hy - 2} l10 12 l-11 2`, SKIN) + eyes(hy, r, o.asleep, true) + brows(hy, r, true) + mouth(hy, r) +
          ell(0, hy - r + 4, 34, 6, INK) + path(`M-22 ${hy - r + 3} Q-22 ${hy - r - 30} 0 ${hy - r - 30} Q22 ${hy - r - 30} 22 ${hy - r + 3} Z`, INK), 'transform="rotate(-4 0 -188)"');
    },
    BAS(o) { // big, brown suit, red face, moustache
      const hy = -152, r = 33;
      return rect(-52, -122, 104, 122, '#7a5232', 'rx="18"') + path('M-12 -122 L0 -96 L12 -122', '#f4f0e6') +
        rect(-62, -100, 16, 80, '#7a5232', 'rx="7"') + rect(46, -100, 16, 80, '#7a5232', 'rx="7"') +
        circ(0, hy, r, '#f0b4a0') + ell(-28, hy - 8, 7, 10, '#5a3a22') + ell(28, hy - 8, 7, 10, '#5a3a22') +
        eyes(hy, r, o.asleep) + brows(hy, r) + path(`M-20 ${hy + 10} q10 -8 20 0 q10 -8 20 0 q-10 10 -20 3 q-10 7 -20 -3 Z`, '#4a2e1a') +
        (o.asleep ? txt(52, hy - 34, 'Z z z', 22, '#555', 'font-style="italic"') : '');
    },
    ODE(o) { // small, blue coat, blonde curls, big green hat
      const hy = -126, r = 24;
      return rect(-30, -102, 60, 102, '#3d6fb0', 'rx="14"') + rect(-38, -86, 12, 66, '#3d6fb0', 'rx="6"') + rect(26, -86, 12, 66, '#3d6fb0', 'rx="6"') +
        circ(-22, hy + 4, 10, '#e8c860') + circ(22, hy + 4, 10, '#e8c860') + circ(0, hy, r, SKIN) +
        eyes(hy, r, o.asleep) + brows(hy, r) + mouth(hy, r, o.speaking ? 'o' : '') +
        ell(0, hy - r + 6, 50, 9, '#4f9a5a') + path(`M-24 ${hy - r + 6} Q-20 ${hy - r - 24} 0 ${hy - r - 24} Q20 ${hy - r - 24} 24 ${hy - r + 6} Z`, '#4f9a5a') +
        `<circle cx="18" cy="${hy - r - 6}" r="5" fill="#e65b7a" ${S} stroke-width="2"/>`;
    },
    MOR(o) { // dark suit, grey beard, glasses
      const hy = -144, r = 26;
      return rect(-36, -116, 72, 116, '#333a45', 'rx="12"') + path('M-8 -116 L0 -100 L8 -116', '#f4f0e6') +
        rect(-44, -96, 13, 76, '#333a45', 'rx="6"') + rect(31, -96, 13, 76, '#333a45', 'rx="6"') +
        circ(0, hy, r, SKIN) + path(`M-22 ${hy + 4} Q-20 ${hy + 40} 0 ${hy + 42} Q20 ${hy + 40} 22 ${hy + 4} Q0 ${hy + 16} -22 ${hy + 4} Z`, '#b9b9b9') +
        path(`M-24 ${hy - 8} Q-20 ${hy - 30} 0 ${hy - 30} Q20 ${hy - 30} 24 ${hy - 8}`, '#9a9a9a') +
        eyes(hy, r, o.asleep, true) + brows(hy, r);
    },
    GER(o) { // small old lady, shawl, white bun, knitting needles
      const hy = -120, r = 24;
      return rect(-32, -96, 64, 96, '#7d6b8a', 'rx="16"') + path('M-32 -88 L0 -60 L32 -88', '#8f7d9c') +
        circ(0, hy - r - 6, 12, '#f2f2f2') + circ(0, hy, r, SKIN) + path(`M-24 ${hy - 4} Q-22 ${hy - 26} 0 ${hy - 26} Q22 ${hy - 26} 24 ${hy - 4}`, '#f2f2f2') +
        eyes(hy, r, o.asleep, true) + brows(hy, r) + mouth(hy, r) +
        `<line x1="-20" y1="-40" x2="14" y2="-70" ${S}/><line x1="20" y1="-40" x2="-14" y2="-70" ${S}/>` + rect(-20, -52, 40, 16, '#e8c83a', 'rx="3" stroke-width="2"') + `<line x1="-8" y1="-52" x2="-8" y2="-36" stroke="#fff" stroke-width="4"/><line x1="6" y1="-52" x2="6" y2="-36" stroke="#fff" stroke-width="4"/>`;
    },
    TOT(o) { // 7 years old, striped shirt, blue cap
      const hy = -88, r = 22;
      let stripes = '';
      for (let y = -60; y < 0; y += 12) stripes += `<line x1="-22" y1="${y}" x2="22" y2="${y}" stroke="#3e7cc2" stroke-width="4"/>`;
      return rect(-24, -66, 48, 66, '#f6f6f2', 'rx="12"') + stripes + rect(-24, -66, 48, 66, 'none', 'rx="12"') +
        circ(0, hy, r, SKIN) + eyes(hy, r, o.asleep) + brows(hy, r) + mouth(hy, r) +
        path(`M-22 ${hy - 6} Q-20 ${hy - 30} 0 ${hy - 30} Q20 ${hy - 30} 22 ${hy - 6} Z`, '#3e7cc2') + path(`M10 ${hy - 8} l28 2 l-6 6 l-22 -2`, '#2b5f99') +
        (o.asleep ? txt(34, hy - 30, 'z z', 18, '#555', 'font-style="italic"') : '');
    },
    CON(o) { // conductor: navy, cap with gold band
      const hy = -150, r = 25;
      return rect(-36, -122, 72, 122, '#1f3555', 'rx="10"') + `<circle cx="0" cy="-96" r="3" fill="#d9b44a"/><circle cx="0" cy="-76" r="3" fill="#d9b44a"/><circle cx="0" cy="-56" r="3" fill="#d9b44a"/>` +
        rect(-44, -100, 12, 80, '#1f3555', 'rx="6"') + rect(32, -100, 12, 80, '#1f3555', 'rx="6"') +
        circ(0, hy, r, SKIN) + eyes(hy, r, o.asleep) + brows(hy, r) + path(`M-10 ${hy + 10} q10 -5 20 0`) +
        rect(-24, hy - r - 16, 48, 18, '#1f3555', 'rx="3"') + rect(-24, hy - r - 2, 48, 5, '#d9b44a') + path(`M-26 ${hy - r + 3} l52 0 l-4 6 l-44 0 Z`, INK);
    },
    POR(o) { // porter: blue-grey smock, brown cap
      const hy = -144, r = 26;
      return rect(-38, -116, 76, 116, '#4a6a8a', 'rx="10"') + rect(-46, -96, 13, 76, '#4a6a8a', 'rx="6"') + rect(33, -96, 13, 76, '#4a6a8a', 'rx="6"') +
        circ(0, hy, r, SKIN) + eyes(hy, r, o.asleep) + brows(hy, r) + path(`M-10 ${hy + 8} q10 -6 20 0`, '#4a2e1a') +
        path(`M-24 ${hy - 10} Q-22 ${hy - 34} 0 ${hy - 34} Q22 ${hy - 34} 24 ${hy - 10} Z`, '#7a5a3a') + path(`M-24 ${hy - 10} l50 0 l6 6 l-56 0 Z`, '#5a3f26');
    },
    JUL(o) { // young assistant: beige suit, slick dark hair, green bow tie
      const hy = -142, r = 24;
      return rect(-32, -116, 64, 116, '#c9b48a', 'rx="10"') + path('M-10 -116 L0 -104 L10 -116', '#f4f0e6') +
        path('M-12 -112 l12 6 l12 -6 l0 12 l-12 -6 l-12 6 Z', '#3f7d4e') +
        rect(-40, -96, 12, 76, '#c9b48a', 'rx="6"') + rect(28, -96, 12, 76, '#c9b48a', 'rx="6"') +
        circ(0, hy, r, SKIN) + path(`M-24 ${hy - 4} Q-24 ${hy - 30} 4 ${hy - 28} Q26 ${hy - 26} 24 ${hy - 6} Q4 ${hy - 20} -24 ${hy - 4} Z`, '#2a2a2a') +
        eyes(hy, r, o.asleep) + brows(hy, r) + mouth(hy, r, 'o');
    }
  };
  const LEGS = { ISI: 96, BAS: 70, ODE: 62, MOR: 76, GER: 60, TOT: 44, CON: 80, POR: 76, JUL: 80 };
  const TROUSER = { ISI: '#3b3f44', BAS: '#5a3c24', ODE: '#2f5a94', MOR: '#262b33', GER: '#5d4f68', TOT: '#2b3a55', CON: '#18294a', POR: '#3a3a3a', JUL: '#a8935f' };

  function figure(id, x, y, opts = {}) {
    const fn = CHAR[id]; if (!fn) return '';
    let body = fn(opts);
    if (opts.standing) {
      const L = LEGS[id] || 70;
      body = rect(-24, -L, 20, L, TROUSER[id], 'rx="4"') + rect(4, -L, 20, L, TROUSER[id], 'rx="4"') +
        ell(-14, -4, 16, 7, INK) + ell(14, -4, 16, 7, INK) + `<g transform="translate(0 ${-L})">${body}</g>`;
    }
    const sc = opts.scale || 1;
    const cls = 'char' + (opts.speaking ? ' speaking' : '');
    return `<g class="${cls}" data-c="${id}" transform="translate(${x} ${y}) scale(${sc})">${body}</g>`;
  }

  // Which pose a character is in, from render state. R.pose = { GER: 'cold' } overrides.
  // Which pose a character is in, from render state. R.pose = { GER: 'cold' } overrides (set steps in case1.json).
  const charDy = (place, id) => (((LAY.characters || {})[place] || {}).dy || {})[id] || 0;
  function basePose(id, R) {
    if (R.place === 'compartiment') return id === 'CON' ? 'standing' : ((R.asleep || []).includes(id) ? 'asleep' : 'seated');
    if (R.place === 'restaurant') return has(`POSE-${id}-restaurant`) ? 'restaurant' : 'seated';  // side-on chairs: a pose made for them
    if (id === 'ISI' && R.umbrella) return 'umbrella';
    if (id === 'POR' && R.porterLift) return R.porterLift === 'ODE' && has('POSE-POR-light') ? 'light' : 'lift';  // the light case: no strain
    return 'standing';
  }
  // A character: real art if a pose file exists, else the SVG placeholder. Returns { svg, art, pose }.
  // Missing expression/pose variants fall back to the base pose, then to standing/seated —
  // except 'asleep', which is a clue and must never be shown awake.
  function person(id, R, svgX, svgY, svgOpts) {
    const base = basePose(id, R), want = (R.pose || {})[id] || base;
    const chain = want === 'asleep' ? ['asleep'] : [want, base, R.place === 'compartiment' || R.place === 'restaurant' ? 'seated' : 'standing'];
    const pose = chain.find(k => has(`POSE-${id}-${k}`));
    const pl = (LAY.characters || {})[R.place];
    if (pose && pl && pl.x[id] != null) {
      const cls = 'char' + (R.speaking === id ? ' speaking' : '');
      return { svg: `<g class="${cls}" data-c="${id}">${img(`POSE-${id}-${pose}`, pl.x[id], pl.y + charDy(R.place, id), pl.h[id])}</g>`, art: true, pose };
    }
    return { svg: figure(id, svgX, svgY, svgOpts), art: false, pose: want };
  }

  // ---------- props ----------
  const CASE_ART = { '#c2382f': 'PROP-case-red', '#2a2a2a': 'PROP-case-black', '#7a5232': 'PROP-case-brown' };
  function suitcase(x, y, color, w = 90, h = 46, attrs = '') {
    const aid = CASE_ART[color];
    if (has(aid)) return g(img(aid, x, y, h + 12), 'class="hot" ' + attrs);
    return g(rect(x - w / 2, y - h, w, h, color, 'rx="6"') + path(`M${x - 14} ${y - h} q0 -12 14 -12 q14 0 14 12`) +
      `<line x1="${x - w / 2 + 10}" y1="${y - h + 8}" x2="${x - w / 2 + 10}" y2="${y - 8}" stroke="${INK}" stroke-width="2"/>` +
      `<line x1="${x + w / 2 - 10}" y1="${y - h + 8}" x2="${x + w / 2 - 10}" y2="${y - 8}" stroke="${INK}" stroke-width="2"/>`, 'class="hot" ' + attrs);
  }
  function hands(cx, cy, r, time) {
    const m = /(\d+)h(\d+)/.exec(time || '10h00') || [0, 10, 0];
    const H = +m[1] % 12, M = +m[2];
    const ah = (H + M / 60) / 12 * Math.PI * 2, am = M / 60 * Math.PI * 2;
    return `<line x1="${cx}" y1="${cy}" x2="${cx + Math.sin(ah) * r * 0.5}" y2="${cy - Math.cos(ah) * r * 0.5}" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>` +
      `<line x1="${cx}" y1="${cy}" x2="${cx + Math.sin(am) * r * 0.78}" y2="${cy - Math.cos(am) * r * 0.78}" stroke="${INK}" stroke-width="3" stroke-linecap="round"/>` +
      `<circle cx="${cx}" cy="${cy}" r="4" fill="${INK}"/>`;
  }
  function clock(cx, cy, r, time) {
    let ticks = '';
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; ticks += `<line x1="${cx + Math.sin(a) * (r - 4)}" y1="${cy - Math.cos(a) * (r - 4)}" x2="${cx + Math.sin(a) * (r - 10)}" y2="${cy - Math.cos(a) * (r - 10)}" stroke="${INK}" stroke-width="2"/>`; }
    return g(circ(cx, cy, r, '#fbf7ea') + ticks + hands(cx, cy, r, time), 'class="hot" data-w="horloge" data-time="1"');
  }
  // full=false: only the rain strokes are clickable (used over real art, so the window stays tappable too)
  function rain(x, y, w, h, id, full = true) {
    let lines = '';
    for (let i = 0; i < 70; i++) {
      const lx = x + ((i * 37) % w), ly = y + ((i * 53) % h) - h;
      lines += `<line x1="${lx}" y1="${ly}" x2="${lx - 6}" y2="${ly + 22}" stroke="#d7e3ea" stroke-width="2" opacity=".85"/>`;
      lines += `<line x1="${lx}" y1="${ly + h}" x2="${lx - 6}" y2="${ly + h + 22}" stroke="#d7e3ea" stroke-width="2" opacity=".85"/>`;
    }
    return `<clipPath id="${id}"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath><g clip-path="url(#${id})" class="hot" data-w="pluie">${full ? `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="transparent"/>` : ''}<g class="rain">${lines}</g></g>`;
  }

  // Real-art background for the current state, or null (→ SVG placeholder).
  // Only the EXACT variant is used (curtain open/closed and station are clues: never approximate them).
  function bgId(R) {
    if (R.place === 'compartiment') return 'BG-compartiment' + (R.curtain === 'closed' ? '-closed' : '') + (R.station ? '-station' : '');
    return { quai_ostende: 'BG-quai-ostende', quai_bruxelles: 'BG-quai-bruxelles', restaurant: 'BG-restaurant', fin: 'KEY-FIN' }[R.place];
  }
  const SIGN = { quai_ostende: 'OSTENDE · OOSTENDE', quai_bruxelles: 'BRUXELLES-MIDI' };
  function artBg(R) {
    const a = has(bgId(R)); if (!a) return null;
    const B = (LAY.backgrounds || {})[R.place] || {};
    const s = Math.max(1000 / a.w, 560 / a.h), w = a.w * s, h = a.h * s;
    let out = `<image href="${a.src}" x="${((1000 - w) / 2).toFixed(1)}" y="${((560 - h) / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;
    (B.hotspots || []).forEach(hs => { out += hotRect(hs.r, `data-w="${hs.w}"` + (hs.o ? ` data-o="${hs.o}"` : '')); });
    if (B.rain) out += rain(B.rain[0], B.rain[1], B.rain[2], B.rain[3], 'ra-' + R.place, false);
    const signText = R.place === 'compartiment' ? R.station : SIGN[R.place];
    if (B.sign && signText) {
      const [x, y, sw, sh] = B.sign;
      let clip = '';
      if (B.occlude) { // window-frame bars in front of the sign hide part of the name
        let x0 = x; const parts = [];
        B.occlude.forEach(([a, b]) => { parts.push([x0, a]); x0 = b; }); parts.push([x0, x + sw]);
        out += `<clipPath id="sign-clip">${parts.map(([a, b]) => `<rect x="${a}" y="${y}" width="${b - a}" height="${sh}"/>`).join('')}</clipPath>`;
        clip = ' clip-path="url(#sign-clip)"';
      }
      out += `<g${clip}>` + txt(x + sw / 2, y + sh * 0.68, signText, Math.round(sh * 0.45), '#f4ecd8', `font-weight="bold" letter-spacing="2" textLength="${sw * 0.86}" lengthAdjust="spacingAndGlyphs"`) + '</g>';
    }
    if (B.clock) { const [cx, cy, r] = B.clock; out += g(`<circle cx="${cx}" cy="${cy}" r="${r}" fill="transparent"/>` + hands(cx, cy, r, R.time), 'class="hot" data-w="horloge" data-time="1"'); }
    return out;
  }
  function umbrella(x, y) {
    if (has('PROP-umbrella-open')) return g(img('PROP-umbrella-open', x, y + 122, 190), 'class="hot" data-w="parapluie"');
    return g(path(`M${x - 70} ${y} Q${x} ${y - 70} ${x + 70} ${y} Q${x + 52} ${y - 10} ${x + 35} ${y} Q${x + 17} ${y - 10} ${x} ${y} Q${x - 17} ${y - 10} ${x - 35} ${y} Q${x - 52} ${y - 10} ${x - 70} ${y} Z`, '#222') +
      `<line x1="${x}" y1="${y}" x2="${x}" y2="${y + 110}" ${S}/>` + path(`M${x} ${y + 110} q0 12 -12 12`), 'class="hot" data-w="parapluie"');
  }
  function pelotes(x, y, n) {
    const cols = ['#3e7cc2', '#f4f4f0', '#e8c83a', '#3e7cc2'];
    const keys = ['pelote_bleue', 'pelote_blanche', 'pelote_jaune', 'pelote_bleue'];
    const woolArt = ['PROP-wool-blue', 'PROP-wool-white', 'PROP-wool-yellow', 'PROP-wool-blue'];
    if (has('PROP-basket') && woolArt.every(has) && P.wool && P.basket) {
      // the COUNT comes from state: one image per ball, side by side, never overlapping.
      // Balls sit INSIDE the basket: basket, then balls, then the basket's front rim again on top.
      const [bx, bb, bh] = P.basket, bw = bh * has('PROP-basket').w / has('PROP-basket').h, top = bb - bh;
      let s = img('PROP-basket', bx, bb, bh);
      for (let i = 0; i < n; i++) s += g(img(woolArt[i], bx + (i - (n - 1) / 2) * P.wool.dx, top + bh * P.wool.sink, P.wool.h), `class="hot" data-w="${keys[i]}" data-o="pelotes"`);
      const L = bx - bw / 2, Rr = bx + bw / 2, rim = top + bh * 0.28;
      s += `<clipPath id="basket-front"><path d="M${L} ${rim} Q${bx} ${top + bh * 0.8} ${Rr} ${rim} L${Rr} ${bb} L${L} ${bb} Z"/></clipPath>` +
        img('PROP-basket', bx, bb, bh, 'clip-path="url(#basket-front)" pointer-events="none"');
      return g(s);
    }
    let s = path(`M${x - 62} ${y - 26} L${x + 62} ${y - 26} L${x + 50} ${y + 8} L${x - 50} ${y + 8} Z`, '#b8894f');
    for (let i = 0; i < n; i++) {
      const px = x - 45 + i * 30;
      s += g(circ(px, y - 34, 15, cols[i]) + path(`M${px - 10} ${y - 40} q10 8 20 0 M${px - 11} ${y - 30} q11 7 22 0`, 'none', 'stroke-width="1.5"'), `class="hot" data-w="${keys[i]}" data-o="pelotes"`);
    }
    return g(s);
  }
  function openCase(x, y, kind) {
    const aid = kind === 'dress' ? 'PROP-case-red-open-dress' : 'PROP-case-red-open-books';
    if (has(aid)) {
      const h = (P.open_case_1 || [0, 0, 92])[2], a = has(aid), w = h * a.w / a.h;
      // left half of the open case = dress / books, right half = hat / pipe
      const L = kind === 'dress' ? 'data-w="robe"' : 'data-w="livre" data-o="livre"', Rr = kind === 'dress' ? 'data-w="chapeau"' : 'data-w="pipe"';
      return g(img(aid, x, y, h) + hotRect([x - w / 2, y - h * 0.6, w / 2, h * 0.6], L) + hotRect([x, y - h * 0.6, w / 2, h * 0.6], Rr), 'data-o="valises"');
    }
    let inside = '';
    if (kind === 'dress') inside = path(`M${x - 22} ${y - 36} l10 -14 l24 0 l10 14 l-8 4 l4 26 l-36 0 l4 -26 Z`, '#f2a7c0', 'class="hot" data-w="robe"') + ell(x + 30, y - 22, 18, 6, '#4f9a5a', 'class="hot" data-w="chapeau"');
    if (kind === 'books') inside = rect(x - 40, y - 40, 22, 30, '#8a2f2f', 'class="hot" data-w="livre" data-o="livre"') + rect(x - 14, y - 38, 22, 28, '#2f4f8a', 'class="hot" data-w="livre"') + path(`M${x + 18} ${y - 24} l20 0 q8 0 8 -10 l6 0 q0 18 -14 18 l-20 0 Z`, '#5a3a22', 'class="hot" data-w="pipe"');
    return g(rect(x - 55, y - 80, 110, 34, '#c2382f', 'rx="5" transform="skewX(-12)" transform-origin="' + x + ' ' + (y - 46) + '"') + rect(x - 55, y - 46, 110, 46, '#c2382f', 'rx="6"') + rect(x - 48, y - 42, 96, 34, '#f1e6d2') + inside, `data-o="valises"`);
  }
  function diamond(x, y) {
    if (has('PROP-diamond')) return g(img('PROP-diamond', x, y + 22, (P.diamond || [0, 0, 44])[2]) + `<g class="sparkle"><path d="M${x + 26} ${y - 22} l3 -10 l3 10 l10 3 l-10 3 l-3 10 l-3 -10 l-10 -3 Z" fill="#fff" stroke="${INK}" stroke-width="1.5"/></g>`, 'class="hot" data-w="diamant"');
    return g(path(`M${x - 18} ${y} l8 -12 l20 0 l8 12 l-18 22 Z`, '#7fc3f0') + path(`M${x - 18} ${y} l36 0 M${x - 10} ${y - 12} l10 34 l10 -34`, 'none', 'stroke-width="1.5"') +
      `<g class="sparkle"><path d="M${x + 26} ${y - 22} l3 -10 l3 10 l10 3 l-10 3 l-3 10 l-3 -10 l-10 -3 Z" fill="#fff" stroke="${INK}" stroke-width="1.5"/></g>`, 'class="hot" data-w="diamant"');
  }

  // ---------- places ----------
  function platform(R, isBxl) {
    let s = '';
    s += rect(-5, -5, 1010, 400, '#a5b1b6', 'stroke="none"');
    // canopy
    s += path('M0 40 L1000 40', 'none', 'stroke-width="6"');
    for (let x = 40; x < 1000; x += 160) s += `<line x1="${x}" y1="40" x2="${x}" y2="380" stroke="${INK}" stroke-width="5"/>`;
    if (!isBxl) s += g(path('M30 150 L210 150 L190 185 L50 185 Z', '#e9e4da') + rect(90, 118, 70, 32, '#e9e4da') + rect(110, 92, 22, 26, '#c2382f'), 'class="hot" data-w="bateau"');
    // sign
    s += rect(330, 58, 340, 46, '#1f3555', 'rx="4"') + txt(500, 90, isBxl ? 'BRUXELLES-MIDI' : 'OSTENDE · OOSTENDE', 24, '#f4ecd8', 'font-weight="bold" letter-spacing="2"');
    s += clock(870, 95, 34, R.time);
    // train
    s += g(rect(230, 150, 780, 205, '#2f4f3f', 'rx="10"') + [290, 430, 570, 710, 850].map(x => rect(x, 180, 100, 70, '#cfe0e6', 'rx="6"')).join('') +
      rect(230, 300, 780, 10, '#d9b44a', 'stroke="none"') + txt(600, 340, '1', 26, '#d9b44a', 'font-weight="bold"'), 'class="hot" data-w="train"');
    // platform
    s += `<g class="hot" data-w="quai">` + rect(-5, 370, 1010, 200, '#bdb5a6') + `<line x1="0" y1="384" x2="1000" y2="384" stroke="#f4ecd8" stroke-width="6"/></g>`;
    s += rain(0, 0, 1000, 370, 'rq');
    return s;
  }

  function quai(R) {
    const isBxl = R.place === 'quai_bruxelles';
    const bg = artBg(R);
    let s = bg || platform(R, isBxl);
    const X = isBxl ? { ISI: 170, BAS: 400, GER: 580, CON: 660, JUL: 830 } : { ISI: 170, POR: 400, BAS: 600, ODE: 790 };
    const who = R.who || [];
    // POSE-POR-lift art already holds ONE red case in his arms: then only the other case is drawn (on the ground)
    const PL = P.porter_lift || {}, liftArt = R.porterLift === 'ODE' && has('POSE-POR-light') ? 'POSE-POR-light' : 'POSE-POR-lift';
    const baked = PL.baked && R.porterLift && who.includes('POR') && has(liftArt);
    if (!isBxl && !R.empty) {
      // the two red suitcases + porter (count is a clue: drawn from state)
      const liftB = R.porterLift === 'BAS', liftO = R.porterLift === 'ODE';
      [[liftB, 470], [liftO, 330]].forEach(([up, gx]) => {
        if (!up) s += suitcase(gx, 524, '#c2382f', 90, has('PROP-case-red') ? 70 : 46, 'data-w="valise_rouge"');
        else if (!baked) s += suitcase(400, 305, '#c2382f', 90, 46, 'data-w="valise_rouge"');
      });
    }
    let isiArtPose = null;
    who.forEach(id => {
      if (X[id] == null) return;
      const p = person(id, R, X[id], 530, { standing: true, speaking: R.speaking === id, scale: 1 });
      if (id === 'ISI' && p.art) isiArtPose = p.pose;
      s += p.svg;
    });
    // the open umbrella: part of Isidore's 'umbrella' pose when that art exists, else drawn on top
    if (R.umbrella && who.includes('ISI') && isiArtPose !== 'umbrella') s += umbrella(170, 200);
    return s;
  }

  const SEAT = { TOT: 120, GER: 245, BAS: 375, ODE: 505, MOR: 635, ISI: 765 };

  function compartiment(R) {
    let s = '';
    const who = R.who || [];
    const bg = artBg(R);
    if (bg) s += bg;
    else {
      // wall
      s += rect(-5, -5, 1010, 450, '#a9733f', 'stroke="none"');
      for (let x = 0; x < 860; x += 86) s += `<line x1="${x}" y1="0" x2="${x}" y2="440" stroke="#8f5f33" stroke-width="2"/>`;
      // window
      s += g(rect(160, 92, 560, 170, '#8e9ca3', 'rx="8"') +
        (R.station ? rect(470, 150, 220, 40, '#1f3555', 'rx="3"') + txt(580, 177, R.station, 18, '#f4ecd8', 'font-weight="bold"') : path('M160 230 Q300 200 440 222 T720 210 L720 262 L160 262 Z', '#6f8a6a', 'stroke="none"')) +
        rain(160, 92, 560, 170, 'rc') + rect(160, 92, 560, 170, 'none', 'rx="8" stroke-width="6"') + `<line x1="440" y1="92" x2="440" y2="262" stroke="${INK}" stroke-width="5"/>`, 'class="hot" data-w="fenetre" data-o="fenetre"');
      // rack
      s += `<line x1="80" y1="74" x2="850" y2="74" stroke="${INK}" stroke-width="6"/>` + `<line x1="80" y1="62" x2="850" y2="62" stroke="#c9c9c9" stroke-width="3"/>`;
    }
    // suitcases on the rack (count is a clue: always drawn from state)
    const onRack = { GER: '#7a5232', BAS: '#c2382f', ODE: '#c2382f', MOR: '#2a2a2a' };
    const wordFor = { GER: 'valise_marron', BAS: 'valise_rouge', ODE: 'valise_rouge', MOR: 'valise_noire' };
    if (!R.empty) Object.keys(onRack).forEach(k => {
      if ((R.cases === 'open1' || R.cases === 'open2') && k === 'BAS') return;
      if (R.cases === 'open2' && k === 'ODE') return;
      const extra = k === 'GER' ? 'data-o="etiquette"' : '';
      const rx = (P.rack && P.rack.x[k]) || SEAT[k];
      s += suitcase(rx, (P.rack && bg) ? P.rack.y : 70, onRack[k], 92, 44, `data-w="${wordFor[k]}" ${extra}`);
      if (k === 'GER' && !has('PROP-case-brown')) s += g(rect(SEAT[k] + 30, 44, 22, 14, '#f4ecd8', 'rx="2" stroke-width="2"'), 'class="hot" data-w="valise_marron" data-o="etiquette"');
    });
    if (!bg) {
      // door + curtain (corridor side)
      s += g(rect(860, 40, 140, 410, '#8f5f33') + rect(880, 100, 96, 200, '#d6dde0', 'rx="4"') +
        (R.curtain === 'closed'
          ? path('M880 100 L976 100 L976 300 L880 300 Z', '#6c7a3e') + [896, 912, 928, 944, 960].map(x => `<line x1="${x}" y1="104" x2="${x - 2}" y2="296" stroke="#4d5a2a" stroke-width="3"/>`).join('')
          : path('M880 100 L906 100 Q900 200 906 300 L880 300 Z', '#6c7a3e')) +
        circ(890, 330, 6, '#d9b44a'), 'class="hot" data-w="rideau"');
      // backrest + seat
      s += rect(60, 268, 790, 140, '#3d5a48', 'rx="14"');
      for (let x = 60 + 131; x < 850; x += 131) s += `<line x1="${x}" y1="278" x2="${x}" y2="400" stroke="#2c4335" stroke-width="3"/>`;
      s += rect(50, 398, 810, 42, '#4a6b56', 'rx="8"');
      // floor
      s += rect(-5, 440, 1010, 130, '#6b4b2e', 'stroke="none"') + `<line x1="0" y1="440" x2="1000" y2="440" stroke="${INK}" stroke-width="4"/>`;
    }
    // Isidore's umbrella against the bench (behind him)
    if (who.includes('ISI')) s += has('PROP-umbrella') && P.umbrella_bench
      ? g(img('PROP-umbrella', P.umbrella_bench[0], P.umbrella_bench[1], P.umbrella_bench[2]), 'class="hot" data-w="parapluie"')
      : g(`<line x1="830" y1="300" x2="842" y2="470" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>` + path('M818 300 Q830 270 842 300 Z', '#222'), 'class="hot" data-w="parapluie"');
    // characters on the bench
    who.forEach(id => {
      if (SEAT[id] != null) s += person(id, R, SEAT[id], 400, { asleep: (R.asleep || []).includes(id), speaking: R.speaking === id }).svg;
    });
    if (who.includes('CON')) s += person('CON', R, 925, 540, { standing: true, speaking: R.speaking === 'CON', scale: 0.82 }).svg;
    // props in front
    if (who.includes('GER')) {
      s += has('PROP-knitbag') && P.knitbag
        ? g(img('PROP-knitbag', ...P.knitbag), 'class="hot" data-w="sac"')
        : g(path('M150 490 L200 490 L206 450 L144 450 Z', '#6b3f6f') + path('M156 450 q19 -22 38 0', 'none'), 'class="hot" data-w="sac"');
      s += pelotes(270, 520, R.pelotes || 3);
    }
    if (R.paper === 'floor') s += has('PROP-paper-folded') && P.paper_floor
      ? g(img('PROP-paper-folded', ...P.paper_floor), 'class="hot" data-w="papier"')
      : g(rect(196, 520, 34, 24, '#fbf7ea', 'transform="rotate(-12 213 532)"'), 'class="hot" data-w="papier"');
    // Toto's drawing, the doctor's newspaper and Bastin's ticket stay as small engine-drawn overlays (tap targets)
    if (R.paper === 'toto' && who.includes('TOT')) {
      // on his lap: the real seated cut-out (seat x 143) sits lower than the placeholder figure; blue crayon (red is reserved)
      const [dx, dy] = has('POSE-TOT-seated') ? [122, 428 + charDy('compartiment', 'TOT')] : [98, 330];
      s += g(rect(dx, dy, 46, 34, '#fbf7ea', `transform="rotate(-8 ${dx + 23} ${dy + 17})"`) + path(`M${dx + 8} ${dy + 20} l10 -8 l12 6 l10 -6`, 'none', 'stroke="#3e7cc2" stroke-width="2"'), 'class="hot" data-w="dessin" data-o="dessin"');
    }
    if (who.includes('MOR')) s += has('PROP-doctor-bag') && P.doctor_bag
      ? g(img('PROP-doctor-bag', ...P.doctor_bag), 'class="hot" data-w="comprime" data-o="comprime"')
      : g(path('M610 500 L668 500 L676 462 L602 462 Z', '#1e1e1e') + path('M622 462 q14 -18 28 0', 'none') + `<line x1="626" y1="482" x2="652" y2="482" stroke="#d9b44a" stroke-width="3"/>`, 'class="hot" data-w="comprime" data-o="comprime"');
    if (who.includes('MOR') && !((R.asleep || []).includes('MOR')) && has('POSE-MOR-seated') && P.newspaper) s += hotRect(P.newspaper, 'data-w="journal"');
    else if (who.includes('MOR') && !((R.asleep || []).includes('MOR'))) s += g(rect(600, 330, 44, 30, '#efe9d9', 'transform="rotate(6 622 345)"') + `<line x1="606" y1="340" x2="636" y2="342" stroke="#888" stroke-width="2"/><line x1="606" y1="348" x2="632" y2="350" stroke="#888" stroke-width="2"/>`, 'class="hot" data-w="journal"');
    if (R.chocolates) s += has('PROP-chocolates') && P.chocolates
      ? g(img('PROP-chocolates', ...P.chocolates), 'class="hot" data-w="chocolat"')
      : g(rect(548, 384, 40, 16, '#5a3a22', 'rx="3"') + rect(548, 384, 40, 6, '#d9b44a', 'stroke-width="2"'), 'class="hot" data-w="chocolat"');
    if (who.includes('BAS')) s += g(rect(392, 318, 18, 12, '#f4ecd8', 'stroke-width="2"'), 'class="hot" data-w="billet" data-o="billet"');
    if (R.cases === 'open1' || R.cases === 'open2') s += openCase(400, 556, 'dress');
    if (R.cases === 'open2') s += openCase(560, 556, 'books');
    if (R.diamond) s += diamond(720, 300);
    return s;
  }

  function restaurant(R) {
    const bg = artBg(R);
    let s = '';
    if (!bg) {
      s += rect(-5, -5, 1010, 570, '#8b5e3c', 'stroke="none"');
      s += g(rect(250, 70, 500, 190, '#8e9ca3', 'rx="8"') + path('M250 220 Q400 190 520 215 T750 200 L750 260 L250 260 Z', '#6f8a6a', 'stroke="none"') + rain(250, 70, 500, 190, 'rr') + rect(250, 70, 500, 190, 'none', 'rx="8" stroke-width="6"'), 'class="hot" data-w="fenetre"');
      s += clock(880, 130, 40, R.time);
      s += path('M500 0 L500 36', 'none') + path('M470 36 L530 36 L548 64 L452 64 Z', '#e8c860');
      s += rect(-5, 430, 1010, 140, '#5a3f26', 'stroke="none"');
    } else s += bg;
    const who = R.who || [];
    if (who.includes('ISI')) s += person('ISI', R, 300, 420, { speaking: R.speaking === 'ISI' }).svg;
    if (who.includes('ODE')) s += person('ODE', R, 700, 420, { speaking: R.speaking === 'ODE' }).svg;
    if (!bg) s += g(rect(340, 340, 320, 24, '#fbf7ea') + path('M350 364 L650 364 L630 460 L370 460 Z', '#fbf7ea'), 'class="hot" data-w="table"');
    if (!R.empty) {
      const cx = (P.coffee && P.coffee.x) || [430, 570];
      cx.forEach(x => {
        s += has('PROP-coffee') && P.coffee
          ? g(img('PROP-coffee', x, P.coffee.y, P.coffee.h), 'class="hot" data-w="cafe"')
          : g(ell(x, 336, 26, 8, '#fbf7ea') + path(`M${x - 20} 336 L${x - 16} 316 L${x + 16} 316 L${x + 20} 336`, '#fbf7ea') + path(`M${x + 20} 322 q12 0 8 10`, 'none'), 'class="hot" data-w="cafe"');
      });
    }
    return s;
  }

  // the last picture: Isidore and his fries (KEY-FIN, one full-scene image), else a simple placeholder
  function fin(R) {
    const bg = artBg(R); if (bg) return bg;
    let s = rect(-5, -5, 1010, 570, '#9aa7ad', 'stroke="none"') + rain(0, 0, 1000, 560, 'rf');
    s += rect(-5, 470, 1010, 100, '#7d7468', 'stroke="none"');
    s += rect(560, 230, 330, 250, '#b98a55') + rect(540, 190, 370, 50, '#5f8f5a') + rect(560, 300, 330, 20, '#e8dcc0');
    s += figure('ISI', 330, 470, {});
    s += path('M392 330 L420 392 L448 330 Z', '#f4ecd8') + ell(420, 328, 30, 12, '#e8c83a') + path('M455 300 l10 -40', 'none', 'stroke="#e8c83a" stroke-width="7"');
    return s;
  }

  function render(R) {
    let inner = '';
    if (R.place === 'quai_ostende' || R.place === 'quai_bruxelles') inner = quai(R);
    else if (R.place === 'restaurant') inner = restaurant(R);
    else if (R.place === 'fin') inner = fin(R);
    else inner = compartiment(R);
    return `<svg viewBox="0 0 1000 560" xmlns="http://www.w3.org/2000/svg" class="scene-svg" role="img">${inner}<rect x="2" y="2" width="996" height="556" fill="none" stroke="${INK}" stroke-width="6"/></svg>`;
  }

  // ---------- close-ups (investigation) ----------
  function closeup(id, side) {
    const W = 'viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg"';
    const photo = { dessin: 'PROP-drawing', livre: 'PROP-book-hollow' }[id];
    if (photo && side !== 'back' && has(photo)) return `<img class="closeup-img" src="${has(photo).src}" alt="">`;
    if (id === 'dessin') {
      if (side === 'back') return `<div class="telegram"><div class="tg-head">TÉLÉGRAMME</div><div class="tg-meta">BRUXELLES · 9 JUIN 1934</div><div class="tg-body">DIAMANT BLEU · VALISE ROUGE<br>TRAIN 10 H · COMPARTIMENT 7<br><b>TU ES PRÊTE ?</b><br>— J.</div></div>`;
      return `<svg ${W}><rect width="600" height="380" fill="#fbf7ea"/><path d="M60 260 L460 260 L460 170 L160 170 L160 120 L100 120 L100 170 L60 170 Z" fill="none" stroke="#c2382f" stroke-width="6"/><circle cx="130" cy="285" r="24" fill="none" stroke="#3e7cc2" stroke-width="6"/><circle cx="260" cy="285" r="24" fill="none" stroke="#3e7cc2" stroke-width="6"/><circle cx="390" cy="285" r="24" fill="none" stroke="#3e7cc2" stroke-width="6"/><path d="M120 110 q-20 -40 10 -60 q30 -20 20 -50" fill="none" stroke="#888" stroke-width="5"/><path d="M500 60 l20 0 m-10 -10 l0 20" stroke="#e8c83a" stroke-width="6"/><text x="300" y="350" font-size="34" text-anchor="middle" fill="#3e7cc2" font-family="Comic Sans MS, cursive">TOTO</text></svg>`;
    }
    if (id === 'fenetre') return `<svg ${W}><rect width="600" height="380" fill="#8e9ca3"/>${rain(0, 0, 600, 380, 'rz')}<path d="M0 300 Q200 260 360 290 T600 270 L600 380 L0 380 Z" fill="#6f8a6a"/><rect x="4" y="4" width="592" height="372" fill="none" stroke="${INK}" stroke-width="8"/></svg>`;
    if (id === 'pelotes') { let s = `<svg ${W}><rect width="600" height="380" fill="#6b4b2e"/>`; const c = ['#3e7cc2', '#f4f4f0', '#e8c83a', '#3e7cc2']; c.forEach((col, i) => { s += `<circle cx="${110 + i * 125}" cy="200" r="52" fill="${col}" ${S}/><path d="M${80 + i * 125} 185 q30 22 60 0 M${76 + i * 125} 215 q34 20 68 0" fill="none" ${S} stroke-width="2"/><text x="${110 + i * 125}" y="300" font-size="40" text-anchor="middle" fill="#f4ecd8" font-family="Georgia">${i + 1}</text>`; }); return s + '</svg>'; }
    if (id === 'valises') return `<svg viewBox="200 440 520 140" xmlns="http://www.w3.org/2000/svg"><rect x="200" y="440" width="520" height="140" fill="#6b4b2e"/>${openCase(330, 570, 'dress')}${openCase(590, 570, 'books')}</svg>`;
    if (id === 'livre') return `<svg ${W}><rect width="600" height="380" fill="#f1e6d2"/><rect x="120" y="80" width="360" height="230" fill="#8a2f2f" ${S}/><rect x="150" y="105" width="300" height="180" fill="#f4ecd8" ${S}/><rect x="230" y="150" width="140" height="90" fill="#3b2a1a" ${S}/><text x="300" y="350" font-size="28" text-anchor="middle" fill="${INK}" font-family="Georgia">…</text></svg>`;
    if (id === 'comprime') return `<svg ${W}><rect width="600" height="380" fill="#efe9d9"/><rect x="150" y="110" width="300" height="160" fill="#fbf7ea" ${S} rx="10"/><text x="300" y="185" font-size="40" text-anchor="middle" font-family="Georgia" font-weight="bold">ASPIRINE</text><text x="300" y="230" font-size="22" text-anchor="middle" font-family="Georgia">Pharmacie Moreau · Paris</text></svg>`;
    if (id === 'billet') return `<div class="ticket"><div class="tk-head">CHEMINS DE FER BELGES</div><div class="tk-row">OSTENDE → BRUXELLES</div><div class="tk-row">1<sup>re</sup> CLASSE · COMPARTIMENT 7 · PLACE 3</div><div class="tk-row">M. H. BASTIN</div><div class="tk-res">Réservation : <b>J. Grosjean</b></div></div>`;
    if (id === 'etiquette') return `<div class="label-card"><div class="lb-hole"></div><div class="lb-text">Mme G. <b>Grosjean</b><br><small>Ostende</small></div></div>`;
    return '';
  }

  // portrait for option buttons / chips
  function portrait(id) {
    const pa = has('PORTRAIT-' + id);
    if (pa) return `<img class="portrait" src="${pa.src}" alt="">`;
    const fn = CHAR[id]; if (!fn) return '';
    const top = { ISI: -252, BAS: -196, ODE: -182, MOR: -182, GER: -170, TOT: -126, CON: -200, POR: -190, JUL: -176 }[id] || -190;
    return `<svg viewBox="-60 ${top} 120 120" xmlns="http://www.w3.org/2000/svg" class="portrait">${fn({})}</svg>`;
  }

  window.ART = { render, closeup, portrait, figure, has };
  // shared drawing helpers for other cases' scene files (game/src/art2.js reuses them)
  // Lettering painted on a board that is seen at an angle. Q = the board's corners [top-left, top-right, bottom-right,
  // bottom-left] in scene units; v = the baseline, from 0 (top edge) to 1 (bottom edge). SVG has no perspective transform, so
  // each line gets its own matrix from the board's edges at that height: it tilts, leans and narrows with the board.
  // o: size (text height as a share of the board's height), share (width of the text, as a share of the board's width), fill, extra
  function quadText(Q, v, str, o = {}) {
    const [TL, TR, BR, BL] = Q, mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
    const W = (TR[0] - TL[0] + BR[0] - BL[0]) / 2, H = (BL[1] - TL[1] + BR[1] - TR[1]) / 2;
    const l = mix(TL, BL, v), r = mix(TR, BR, v), top = mix(TL, TR, 0.5), bot = mix(BL, BR, 0.5), c = mix(l, r, 0.5);
    const m = [(r[0] - l[0]) / W, (r[1] - l[1]) / W, (bot[0] - top[0]) / H, (bot[1] - top[1]) / H, c[0], c[1]].map(n => n.toFixed(4)).join(' ');
    return `<text transform="matrix(${m})" x="0" y="0" font-size="${(H * (o.size || 0.5)).toFixed(2)}" fill="${o.fill || INK}" text-anchor="middle" ` +
      `${/font-family/.test(o.extra || '') ? '' : 'font-family="Georgia, serif"'}${o.share ? ` textLength="${(W * o.share).toFixed(1)}" lengthAdjust="spacingAndGlyphs"` : ''} ${o.extra || ''}>${str}</text>`;
  }

  window.ART_LIB = { quadText, INK, SKIN, S, g, rect, circ, ell, path, txt, img, has, hotRect, figure, hands, clock, rain, umbrella, LAY, CHAR, eyes, brows, mouth };
})();
