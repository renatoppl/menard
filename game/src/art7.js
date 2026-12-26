/* ==========================================================================
   CASE 7 SCENES — Le Passager du brouillard (Chamonix and the Brévent cable car, February 1935)
   Loaded after game/src/art.js (shared helpers in window.ART_LIB) and replaces window.ART.
   Same contract as the other cases:
     data-w="<word key>"   → tap names the word
     data-c="<char id>"    → tap names the character
     data-o="<object id>"  → in investigation mode, opens the close-up
   Placeholder SVG for every place and person until the real art exists (art/layers.json + art/final/),
   so the case is playable from the first draft. Clue-critical things are always drawn here, from state:
     the anonymous letter and its envelope's postmark (R.letter, close-up 'lettre'), the hotel register (R.register),
     the seating plan in the cabin (R.seats), the key board with the empty attic hook (R.keysZoom, close-up 'cles'),
     the ski board with Rey's empty slot (R.skiboard, close-up 'skis'), the dark cabin (R.dark), the open window
     and the empty seat (R.window, R.seatEmpty), the machine-room lever (R.lever), the roof prints (close-up 'toit'),
     the tobacco in Mathurin's sack (R.sac), the coat on its stand (R.coat), the ghost (R.ghost).
   ========================================================================== */
(function () {
  const L = window.ART_LIB;
  const { INK, SKIN, g, rect, circ, ell, path, img, has, hotRect, eyes, brows, mouth, LAY } = L;
  const B = place => (LAY.backgrounds || {})[place] || {};
  const HAND = `font-family="'Comic Sans MS', 'Chalkboard SE', 'Segoe Print', cursive"`;
  const SERIF = `font-family="Georgia, 'Times New Roman', serif"`;
  const txt = (x, y, str, size = 18, fill = INK, extra = '') => `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="middle" ${/font-family/.test(extra) ? '' : SERIF} ${extra}>${str}</text>`;
  const SNOW = '#f4f6fa', VIOLET = '#7a4a9a', FUR = '#9a9a96';

  // ---------- placeholder figures for the new cast (used until the pose art exists) ----------
  const head = (hy, r, o, skin = SKIN) => circ(0, hy, r, skin) + eyes(hy, r, false, false) + brows(hy, r) + mouth(hy, r, o.speaking ? 'o' : '');
  const coat = (w, h, fill) => rect(-w / 2, -h, w, h, fill, 'rx="8"');
  const CHAR7 = Object.assign({}, L.CHAR, {
    COL(o) {  // girl of eight: red bonnet and mittens, blue winter coat
      const hy = -104, r = 19;
      return rect(-18, -86, 36, 58, '#2f5a94', 'rx="8"') + rect(-14, -28, 11, 28, '#e8e0d0') + rect(3, -28, 11, 28, '#e8e0d0') +
        circ(-22, -52, 6, '#c8323a') + circ(22, -52, 6, '#c8323a') + head(hy, r, o, '#f2cfae') + path(`M-21 ${hy + 4} Q0 ${hy - 36} 21 ${hy + 4} Z`, '#c8323a');
    },
    FEL(o) {  // boy of ten: red knitted cap, brown jumper, knickerbockers
      const hy = -118, r = 20;
      return rect(-20, -98, 40, 56, '#7a4a2a', 'rx="8"') + rect(-18, -42, 16, 22, '#5a4a3a') + rect(2, -42, 16, 22, '#5a4a3a') +
        rect(-16, -20, 12, 20, '#e8e0d0') + rect(4, -20, 12, 20, '#e8e0d0') + head(hy, r, o, '#f0c9a2') + path(`M-21 ${hy - 4} Q0 ${hy - 36} 21 ${hy - 4} Z`, '#b8432a') + circ(0, hy - 30, 5, '#f4efe2');
    },
    MOL(o) {  // sturdy mechanic: blue work clothes, cap, rag in his belt
      const hy = -166, r = 23;
      return coat(52, 146, '#2f5a8a') + rect(-26, -78, 52, 6, '#1f3a5a') + rect(14, -72, 10, 26, '#d8d0c0') +
        head(hy, r, o, '#eac0a0') + rect(-22, hy - r - 6, 44, 14, '#1f3a5a', 'rx="4"') + rect(-26, hy - r + 4, 34, 5, '#16263a') + path(`M-12 ${hy + 12} q12 6 24 0`, 'none', 'stroke-width="4"');
    },
    JOL(o) {  // cabin conductor: navy uniform, brass buttons, peaked cap with a band, ticket punch
      const hy = -168, r = 21;
      return coat(46, 148, '#22304a') + [-120, -100, -80].map(y => circ(0, y, 3, '#e8b923')).join('') + rect(20, -96, 10, 18, '#9a9a9a') +
        head(hy, r, o, '#efc8a6') + rect(-20, hy - r - 10, 40, 14, '#22304a', 'rx="3"') + rect(-20, hy - r + 1, 40, 4, '#e8b923') + rect(-24, hy - r + 4, 30, 4, '#121a2a');
    },
    FAU(o) {  // big engineer in a huge shaggy grey wolf-fur coat, fur hat
      const hy = -178, r = 26;
      let fur = ell(0, -78, 44, 82, FUR);
      for (let i = 0; i < 9; i++) fur += path(`M${-36 + i * 9} ${-150 + (i % 3) * 30} l4 14`, 'none', 'stroke="#6a6a66" stroke-width="2"');
      return fur + head(hy, r, o, '#f0bca0') + path(`M-10 ${hy + 14} q10 4 20 0`, 'none', 'stroke-width="3"') + ell(0, hy - r + 2, 27, 12, '#7a7a76');
    },
    HEL(o) {  // tall elegant lady: fur-trimmed coat, violet silk scarf, small fur hat
      const hy = -186, r = 21;
      return path('M-22 0 L-18 -164 L18 -164 L22 0 Z', '#6a4a3a') + rect(-24, -30, 48, 10, '#d8c8b0') + path('M-16 -164 L0 -120 L16 -164 Z', VIOLET) +
        path('M8 -150 L22 -96', 'none', `stroke="${VIOLET}" stroke-width="7"`) + head(hy, r, o, '#f2d2b6') + ell(0, hy - r + 2, 20, 9, '#d8c8b0') +
        path(`M-21 ${hy + 2} Q-24 ${hy - 26} 0 ${hy - 22} Q24 ${hy - 26} 21 ${hy + 2}`, '#c8a050');
    },
    REY(o) {  // thin precise engineer: dark suit, small moustache, a roll of drawings
      const hy = -184, r = 20;
      return rect(-18, -164, 36, 164, '#2e3a2e', 'rx="6"') + path('M-8 -164 L0 -140 L8 -164 Z', '#f0ece0') + rect(18, -118, 12, 54, '#efe6c8', 'transform="rotate(-12 24 -90)"') +
        head(hy, r, o, '#efcfb0') + path(`M-8 ${hy + 8} q8 -4 16 0`, 'none', 'stroke-width="3"') + path(`M-20 ${hy - 6} Q0 ${hy - 30} 20 ${hy - 6} Q0 ${hy - 16} -20 ${hy - 6} Z`, '#3a2a1a');
    },
    DEL(o) {  // young woman: cloche hat, smart dark-blue coat, camera on a strap
      const hy = -170, r = 21;
      return path('M-22 0 L-18 -150 L18 -150 L22 0 Z', '#2a3a6a') + path('M-14 -150 L0 -100 L14 -150', 'none', 'stroke="#c8b070" stroke-width="3"') +
        rect(-12, -112, 24, 16, '#2a2a2a', 'rx="3"') + circ(0, -104, 5, '#6a6a7a') + head(hy, r, o, '#f2d0b0') + path(`M-25 ${hy - 2} Q-22 ${hy - 34} 0 ${hy - 32} Q22 ${hy - 34} 25 ${hy - 2} Z`, '#3a2a4a');
    },
    MAR(o) {  // young husband: grey suit, slicked hair, nervous
      const hy = -176, r = 21;
      return rect(-20, -156, 40, 156, '#6a6a72', 'rx="6"') + path('M-8 -156 L0 -132 L8 -156 Z', '#f0ece0') + rect(-3, -146, 6, 18, '#7a2a2a') +
        head(hy, r, o, '#f0d2b8') + path(`M-21 ${hy - 4} Q0 ${hy - 32} 21 ${hy - 4} Q4 ${hy - 20} -21 ${hy - 4} Z`, '#3a2a1a');
    },
    JOS(o) {  // young wife: brown coat, beret, skates over her shoulder
      const hy = -160, r = 20;
      return path('M-20 0 L-17 -140 L17 -140 L20 0 Z', '#9a6a3a') + path('M20 -130 L34 -100', 'none', 'stroke="#9a9a9a" stroke-width="3"') +
        head(hy, r, o, '#f4d6bc') + ell(4, hy - r + 2, 22, 8, '#3a5a8a') + path(`M-20 ${hy + 6} Q-22 ${hy - 20} 0 ${hy - 18} Q22 ${hy - 20} 20 ${hy + 6}`, '#8a5a2a');
    },
    MAT(o) {  // old guide: brown wool jacket, white moustache, coiled rope, leather sack
      const hy = -166, r = 23;
      return coat(48, 146, '#6a5032') + circ(-12, -112, 16, 'none', 'stroke="#c8a060" stroke-width="5"') + rect(16, -100, 26, 34, '#5a3a20', 'rx="6"') +
        head(hy, r, o, '#e6b896') + path(`M-16 ${hy + 10} q16 10 32 0`, '#f4f4f0', 'stroke-width="2"') + rect(-24, hy - r - 4, 48, 12, '#4a3a2a', 'rx="5"');
    },
    GAI(o) {  // broad gendarme: dark cape, kepi, big moustache
      const hy = -170, r = 24;
      return path('M-34 -10 L-26 -150 L26 -150 L34 -10 Z', '#1f2f4f') + rect(-26, -14, 52, 14, '#2a2a2a') +
        head(hy, r, o, '#eabca0') + path(`M-16 ${hy + 9} q16 10 32 0`, '#4a3a2a', 'stroke-width="2"') + rect(-18, hy - r - 18, 36, 22, '#1f2f4f', 'rx="3"') + rect(-22, hy - r + 2, 44, 5, '#121a2a');
    },
  });
  const LEGS = { ISI: 96 };
  function figure(id, x, y, opts = {}) {
    const fn = CHAR7[id]; if (!fn) return '';
    let body = fn(opts);
    const Lg = LEGS[id];
    if (opts.standing && Lg) {
      body = rect(-22, -Lg, 18, Lg, '#3b3f44', 'rx="4"') + rect(4, -Lg, 18, Lg, '#3b3f44', 'rx="4"') +
        ell(-13, -4, 15, 7, INK) + ell(13, -4, 15, 7, INK) + `<g transform="translate(0 ${-Lg})">${body}</g>`;
    }
    return `<g class="char${opts.speaking ? ' speaking' : ''}" data-c="${id}" transform="translate(${x} ${y}) scale(${opts.scale || 1})">${body}</g>`;
  }
  // which pose a person takes: the script's R.pose first, then what the place asks for (seated on the cabin bench…)
  // the big gestures (a wave, open arms, a notebook, a roll of plans) belong to a few scenes; everywhere else, the calm pose
  const day = R => R.light !== 'nuit';
  const SHOW = {
    ISI: R => !['salon7', 'grenier7'].includes(R.place) && day(R),  // no tipped hat on a grave night
    JOL: R => R.place === 'planpraz7',
    FAU: R => ['gare7', 'restaurant7'].includes(R.place),
    JOS: R => ['gare7', 'planpraz7'].includes(R.place) || (R.place === 'sommet7' && day(R)),
    FEL: R => R.place === 'sommet7' && day(R),
    COL: R => ['gare7', 'skis7'].includes(R.place),
    DEL: R => ['gare7', 'skis7'].includes(R.place) || (R.place === 'salon7' && (R.who || []).includes('GAI') && day(R)),
    REY: R => ['sommet7', 'planpraz7'].includes(R.place) && day(R),
  };
  function wantPose(id, R) {
    const p = (R.pose || {})[id]; if (p) return p;
    if (R.place === 'cabine7') return id === 'ISI' ? 'vertige' : 'seated';
    if (R.place === 'grenier7' && id === 'FAU') return 'skis';
    if (id === 'FEL' && (R.place === 'salon7' || !day(R))) return 'grave';  // no smile on the night of the storm or at the gathering
    return (SHOW[id] || (() => true))(R) || !has(`POSE-${id}-calm`) ? 'standing' : 'calm';
  }
  // art/layers.json characters.<place>: y (feet), x{ID}, h{ID}, dy{ID} (minus = further back), k{ID} (scale of the back row),
  // and xPose / yPose / hPose{ID-pose} for a pose that needs its own spot
  function person(id, R, xDefault, y, scale) {
    const want = wantPose(id, R);
    const pose = [want, 'standing'].find(k => has(`POSE-${id}-${k}`));
    const pl = (LAY.characters || {})[R.place] || {}, key = `${id}-${pose}`;
    const cls = 'char' + (R.speaking === id ? ' speaking' : '');
    const x = (pl.xPose || {})[key] ?? (pl.x || {})[id] ?? xDefault;
    const yy = (pl.yPose || {})[key] ?? ((pl.y ?? y) + ((pl.dy || {})[id] || 0));
    const k = (pl.k || {})[id] || 1, h = (pl.hPose || {})[key] ?? (pl.h || {})[id];
    if (pose && h) {
      const flip = (pl.flip || []).includes(key) ? ` transform="translate(${2 * x} 0) scale(-1 1)"` : '';
      return `<g class="${cls}" data-c="${id}"${flip}>${img(`POSE-${id}-${pose}`, x, yy, h * k)}</g>`;
    }
    return figure(id, x, yy, { standing: true, speaking: R.speaking === id, scale: (scale || 1) * k, pose: want });
  }
  function people(R, y, scale, x0 = 80, x1 = 920) {  // the back row is drawn first
    const who = R.who || [], pl = (LAY.characters || {})[R.place] || {};
    const step = who.length > 1 ? (x1 - x0) / (who.length - 1) : 0;
    const far = id => (pl.front || []).includes(`${id}-${wantPose(id, R)}`) ? 999 : (pl.dy || {})[id] || 0;
    return who.map((id, i) => [id, i]).sort((a, b) => far(a[0]) - far(b[0]) || a[1] - b[1])
      .map(([id, i]) => person(id, R, who.length > 1 ? x0 + i * step : (x0 + x1) / 2, y, scale)).join('');
  }

  // ---------- backgrounds ----------
  function artBg(R, id) {
    const a = has(id); if (!a) return null;
    const s = Math.max(1000 / a.w, 560 / a.h), w = a.w * s, h = a.h * s;
    let out = `<image href="${a.src}" x="${((1000 - w) / 2).toFixed(1)}" y="${((560 - h) / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;
    (B(R.place).hotspots || []).forEach(hs => { out += hotRect(hs.r, (hs.c ? `data-c="${hs.c}"` : `data-w="${hs.w}"`) + (hs.o ? ` data-o="${hs.o}"` : '')); });
    return out;
  }
  const SKY = { jour: '#7fb2e8', soir: '#d89a7a', nuit: '#1c2440' };
  function peaks(light) {
    const snow = light === 'nuit' ? '#9aa4bc' : light === 'soir' ? '#f6d6c6' : SNOW;
    return g(path('M0 300 L120 170 L200 240 L330 110 L470 250 L560 150 L700 260 L820 120 L1000 280 L1000 340 L0 340 Z', '#8a94a8') +
      path('M300 140 L330 110 L360 140 L340 150 Z M790 150 L820 120 L850 150 L830 160 Z M530 180 L560 150 L590 180 Z', snow), 'class="hot" data-w="montagne"');
  }
  function clouds(y, fill = '#f6f7fb') {
    let s = '';
    for (let i = 0; i < 9; i++) s += ell(60 + i * 115, y + (i % 2) * 10, 90, 34, fill, 'stroke="none"');
    return g(s, 'class="hot" data-w="brouillard"');
  }
  function storm(on) {
    if (!on) return '';
    let s = '<g pointer-events="none" opacity=".7">';
    for (let i = 0; i < 40; i++) { const x = (i * 97) % 1000, y = (i * 53) % 560; s += `<line x1="${x}" y1="${y}" x2="${x + 26}" y2="${y + 8}" stroke="#ffffff" stroke-width="2"/>`; }
    return s + '</g>';
  }
  function fogBands(on) {
    if (!on) return '';
    let s = '<g pointer-events="none" opacity=".6">';
    [[120, 200, 420], [520, 260, 480], [300, 360, 520]].forEach(([x, y, w], i) => {
      s += `<ellipse cx="${x}" cy="${y}" rx="${w / 2}" ry="22" fill="#eef0f2"><animateTransform attributeName="transform" type="translate" values="0 0; ${30 + i * 10} 0; 0 0" dur="${12 + i * 3}s" repeatCount="indefinite"/></ellipse>`;
    });
    return s + '</g>';
  }

  function gare(R) {
    const bg = artBg(R, 'BG-gare7');
    let s = bg || rect(-5, -5, 1010, 570, SKY.jour, 'stroke="none"') + peaks('jour') + rect(-5, 400, 1010, 170, SNOW, 'stroke="none"') +
      rect(560, 220, 300, 190, '#c8b89a') + path('M540 230 L710 150 L880 230 Z', '#6a4a3a') + path('M710 190 L1000 40', 'none', 'stroke="#3a3a3a" stroke-width="4"') +
      g(rect(640, 300, 60, 110, '#5a3a20'), 'class="hot" data-w="cabine"');
    const b = B('gare7');
    // the two boards are seen at a slight angle: their lettering is laid on their corners (backgrounds.gare7 in art/layers.json)
    if (bg && b.signQuad) s += L.quadText(b.signQuad, 0.65, 'TÉLÉPHÉRIQUE DU BRÉVENT', { size: 0.42, share: 0.9, fill: '#7a2a1a', extra: 'font-weight="bold"' }) +
      L.quadText(b.billetsQuad, 0.75, 'BILLETS', { size: 0.66, share: 0.46, fill: '#7a2a1a', extra: 'font-weight="bold"' });
    return s + people(R, 548);
  }

  // the cabin interior: benches front and back, two big windows, the ceiling hatch with its bolt, the lamp, the telephone
  function cabinBase(R) {
    const bg = artBg(R, R.window === 'open' && has('BG-cabine7-ouverte') ? 'BG-cabine7-ouverte' : R.fog && has('BG-cabine7-brume') ? 'BG-cabine7-brume' : 'BG-cabine7');
    if (bg) return bg + `<g pointer-events="none">${boltOnHatch(R.bolt === 'open')}</g>`;
    const out = R.fog ? '#dfe3e6' : R.light === 'soir' ? '#e6b08e' : '#bcd6ee';
    let s = rect(-5, -5, 1010, 570, '#8a2a24', 'stroke="none"') + rect(60, 60, 880, 300, out) + clouds(300) +
      rect(60, 60, 880, 300, 'none', 'stroke-width="10"') + rect(480, 60, 40, 300, '#8a2a24');
    if (R.window === 'open') s += path('M760 70 L930 40 L930 330 L760 350 Z', 'rgba(220,235,245,.5)', 'stroke-width="5"') + [120, 180, 240].map(y => path(`M700 ${y} q40 -10 80 0 t80 0`, 'none', 'stroke="#ffffff" stroke-width="3"')).join('');
    s += g(rect(820, 8, 90, 40, '#5a1a16', 'stroke-width="4"') + boltOnHatch(R.bolt === 'open'), 'class="hot" data-w="trappe"') +
      g(circ(500, 26, 14, R.dark ? '#3a3a3a' : '#fff4c0'), 'class="hot" data-w="lampe"') +
      g(rect(70, 380, 30, 50, '#2a2a2a', 'rx="4"'), 'class="hot" data-w="telephone"') + rect(-5, 470, 1010, 100, '#4a2a20', 'stroke="none"');
    return s;
  }
  // the bolt of the roof hatch (clue-critical): shut = the bar crosses into its catch; open = drawn back
  function boltOnHatch(open) {
    const h = B('cabine7').bolt || [898, 26, 1], [x, y, k] = h;
    return `<g transform="translate(${x} ${y}) scale(${k})">` + rect(-16, -5, 18, 10, '#8a8a8a', 'rx="2" stroke-width="2"') + rect(8, -6, 9, 12, '#6a6a6a', 'rx="2" stroke-width="2"') +
      rect(open ? -26 : -8, -2.5, 24, 5, '#e8e4d8', 'rx="2" stroke-width="1.5"') + circ(open ? -20 : -2, 0, 3, '#e8b923', 'stroke-width="1.2"') + '</g>';
  }
  // the view through Félix's telescope on Sunday morning (clue-critical): one smooth white slope, no track of any kind
  function scopeView() {
    const id = 'scope7', a = has('CU-scope7');
    if (a) {
      const s = Math.max(520 / a.w, 520 / a.h), w = a.w * s, h = a.h * s;
      return `<rect x="0" y="0" width="1000" height="560" fill="#0d0d12"/><clipPath id="${id}"><circle cx="500" cy="280" r="250"/></clipPath><image clip-path="url(#${id})" href="${a.src}" x="${500 - w / 2}" y="${280 - h / 2}" width="${w}" height="${h}"/>` +
        `<circle cx="500" cy="280" r="250" fill="none" stroke="#c8a040" stroke-width="14"/><circle cx="500" cy="280" r="258" fill="none" stroke="${INK}" stroke-width="3"/>`;
    }
    return `<rect x="0" y="0" width="1000" height="560" fill="#0d0d12"/><clipPath id="${id}"><circle cx="500" cy="280" r="250"/></clipPath><g clip-path="url(#${id})">` +
      `<rect x="240" y="20" width="520" height="520" fill="#a9cdf0"/>` + path('M240 210 L330 120 L390 180 L470 90 L560 190 L640 130 L760 230 L760 300 L240 300 Z', '#c9d6e6', 'stroke-width="2.5"') +
      path('M240 260 Q420 200 560 270 T770 250 L770 560 L240 560 Z', '#fdfeff', 'stroke-width="3"') + path('M240 400 Q400 350 540 410 T770 390', 'none', 'stroke="#d5e0ee" stroke-width="3"') +
      [[300, 300], [700, 290], [665, 330]].map(([x, y]) => path(`M${x} ${y} l-16 34 h32 Z M${x} ${y - 20} l-12 26 h24 Z`, '#2f5a48', 'stroke-width="2"')).join('') + '</g>' +
      `<circle cx="500" cy="280" r="250" fill="none" stroke="#c8a040" stroke-width="14"/><circle cx="500" cy="280" r="258" fill="none" stroke="${INK}" stroke-width="3"/>`;
  }
  function seatsPlan() {  // the seating plan, top-down, drawn over the cabin (clue-critical: who sits where)
    const at = { DEL: [180, 205], COL: [306, 205], REY: [446, 205], FAU: [580, 205], MAR: [706, 205], JOS: [830, 205], JOL: [230, 330], ISI: [390, 330] };
    const name = { FAU: 'M. Faure', REY: 'M. Rey', MAR: 'Marcel', JOS: 'Josette', DEL: 'Mme Arnaud', COL: 'Colette', ISI: 'Inspecteur', JOL: 'M. Joly' };
    let s = `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.62)"/>` + rect(90, 110, 820, 290, '#efe6d0', 'rx="18" stroke-width="5"') +
      [[250, 250], [500, 160], [680, 210]].map(([x, w]) => rect(x, 104, w, 12, '#bcd6ee', 'stroke-width="3"')).join('') + rect(120, 140, 770, 34, '#b89a7a', 'rx="4"') + rect(90, 230, 12, 110, '#7a4a2a', 'stroke-width="3"');
    s += g(rect(530, 150, 100, 100, 'rgba(90,40,30,.16)', 'stroke-dasharray="9 7" stroke-width="3" rx="4"'), 'class="hot" data-w="trappe"');
    Object.entries(at).forEach(([id, [x, y]]) => { s += rect(x - 57, y - 20, 114, 40, '#fbf7ea', 'rx="18" stroke-width="3"') + txt(x, y + 6, name[id], 15.5, INK, `${SERIF} font-weight="bold"`); });
    return s;
  }
  function cabine(R) {
    let s = cabinBase(R);
    if (!R.dark) {
      let who = R.who || [];
      if (R.seatEmpty) who = who.filter(w => w !== 'FAU');
      s += people(Object.assign({}, R, { who }), 548, 0.95, 90, 900);
      if (R.seatEmpty && !has('BG-cabine7')) s += g(rect(820, 380, 100, 40, '#6a3a2a'), 'class="hot" data-w="cabine"');
    }
    s += fogBands(R.fog && !R.dark && !has('BG-cabine7'));
    if (R.dark) s += `<rect x="-5" y="-5" width="1010" height="570" fill="#05060a"/>` + `<rect x="60" y="60" width="880" height="300" fill="none" stroke="#1a1e2a" stroke-width="3"/>`;
    if (R.seats) s += seatsPlan();
    return s;
  }

  function planpraz(R) {
    const bg = artBg(R, 'BG-planpraz7');
    let s = bg || rect(-5, -5, 1010, 570, '#c9cdd2', 'stroke="none"') + rect(-5, 380, 1010, 190, SNOW, 'stroke="none"') +
      rect(80, 160, 360, 230, '#9a8a7a') + path('M440 220 L1000 40', 'none', 'stroke="#3a3a3a" stroke-width="4"') + path('M440 250 L1000 70', 'none', 'stroke="#3a3a3a" stroke-width="4"') +
      g(rect(300, 240, 120, 110, '#8a2a24', 'rx="8"'), 'class="hot" data-w="cabine"');
    return s + fogBands(!bg) + people(R, 548, 0.9);
  }

  function sommet(R) {
    const light = R.light || 'jour';
    const bg = artBg(R, light === 'nuit' && has('BG-sommet7-nuit') ? 'BG-sommet7-nuit' : light === 'soir' && has('BG-sommet7-soir') ? 'BG-sommet7-soir' : 'BG-sommet7');
    let s = bg || rect(-5, -5, 1010, 570, SKY[light], 'stroke="none"') + peaks(light) + clouds(330, light === 'nuit' ? '#5a6278' : '#f6f7fb') +
      rect(-5, 430, 1010, 140, light === 'nuit' ? '#aeb6c8' : SNOW, 'stroke="none"') + rect(640, 150, 260, 280, '#a8a090') +
      g(rect(690, 260, 120, 100, '#8a2a24', 'rx="8"'), 'class="hot" data-w="cabine"') + path('M640 250 L0 380', 'none', 'stroke="#3a3a3a" stroke-width="4"') +
      g(rect(40, 380, 8, 70, '#7a5a3a') + rect(20, 360, 60, 14, '#c8a040', 'rx="6" transform="rotate(-14 50 367)"'), 'class="hot" data-w="longue-vue"') +
      rect(-5, 430, 620, 10, '#7a5a3a');
    const riding = Object.values(R.pose || {}).includes('luge');
    if (R.luge && !riding && has('PROP-luge7')) { const p = (LAY.props || {})[(R.who || []).includes('MAT') ? 'luge7-foule' : 'luge7'] || [600, 540, 70]; s += g(img('PROP-luge7', p[0], p[1], p[2]), 'class="hot" data-w="luge"'); }
    else if (R.luge && !riding) s += g(rect(420, 486, 90, 14, '#a8743a', 'rx="4"') + path('M416 500 q4 10 14 10 h80', 'none', 'stroke-width="3"'), 'class="hot" data-w="luge"');
    return s + storm(R.storm && !(bg && light === 'nuit')) + people(R, 548, 0.95);
  }

  function machines(R) {
    const bg = artBg(R, 'BG-machines7');
    let s = bg || rect(-5, -5, 1010, 570, '#5a5048', 'stroke="none"') + rect(-5, 450, 1010, 120, '#3a332c', 'stroke="none"') +
      g(circ(300, 230, 150, '#6a6a6a', 'stroke-width="6"') + circ(300, 230, 30, '#3a3a3a'), 'class="hot" data-w="roue"') +
      g(rect(40, 40, 920, 20, '#4a4038'), 'class="hot" data-w="galerie"') + g(rect(820, 300, 40, 60, '#2a2a2a', 'rx="4"'), 'class="hot" data-w="telephone"');
    // the lever (clue state: up or down)
    const down = R.lever === 'bas', bd = B('machines7');
    if (bg) s += g(leverArm(bd.stand[0], bd.stand[1], down, 1), 'class="hot" data-w="levier"') + g(keyBoard(...bd.board), 'class="hot" data-w="cle"');
    else s += g(rect(560, 300, 60, 120, '#3a3a3a') + leverArm(590, 330, down, 1), 'class="hot" data-w="levier"') + g(keyBoard(680, 120, 0.7), 'class="hot" data-w="cle"');
    s += people(R, 548, 0.9);
    if (R.keysZoom) s += `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.55)"/>` + g(keyBoard(214, 60, 2.2), 'class="hot" data-w="cle"');
    return s;
  }
  // the big lever, pivoting in the slot of its stand: up = everything runs, down = everything stops
  function leverArm(x, y, down, k) {
    const dx = 74 * k, dy = (down ? 58 : -66) * k;
    return `<path d="M${x} ${y} L${x + dx} ${y + dy}" fill="none" stroke="${INK}" stroke-width="${14 * k}" stroke-linecap="round"/>` + `<path d="M${x} ${y} L${x + dx} ${y + dy}" fill="none" stroke="#a9b0b6" stroke-width="${8 * k}" stroke-linecap="round"/>` +
      circ(x, y, 8 * k, '#5a6068', `stroke-width="${2.5 * k}"`) + circ(x + dx, y + dy, 14 * k, '#c8322a', `stroke-width="${3 * k}"`) + `<circle cx="${x + dx - 4 * k}" cy="${y + dy - 5 * k}" r="${3.5 * k}" fill="#fff" opacity=".6"/>`;
  }
  // the key board: four hooks with their labels; the GRENIER hook is empty (its key went missing on Saturday morning)
  function keyBoard(x, y, k) {
    const labels = ['CAVE', 'SKIS', 'PORTE', 'GRENIER'];
    let s = rect(x, y, 260 * k, 180 * k, '#7a5a3a', `rx="${6 * k}" stroke-width="${3 * k}"`);
    labels.forEach((lab, i) => {
      const cx = x + (36 + i * 62) * k, cy = y + 60 * k;
      s += circ(cx, cy - 14 * k, 4 * k, '#c8c8c8') + txt(cx, cy + 74 * k, lab, 9.5 * k, '#f4efe2', `${SERIF} font-weight="bold"`);
      if (lab !== 'GRENIER') s += [[INK, 6], ['#d8ae48', 3.4]].map(([c, w]) => `<circle cx="${cx}" cy="${cy + k}" r="${9 * k}" fill="none" stroke="${c}" stroke-width="${w * k}"/>`).join('') +
        path(`M${cx - 2.6 * k} ${cy + 11 * k} h${5.2 * k} v${22 * k} h${8 * k} v${5 * k} h${-5 * k} v${3 * k} h${5 * k} v${5 * k} h${-13.2 * k} Z`, '#d8ae48', `stroke-width="${1.4 * k}"`);
    });
    return s;
  }

  function skis(R) {
    const bg = artBg(R, 'BG-skis7');
    let s = bg || rect(-5, -5, 1010, 570, '#8a6a4a', 'stroke="none"') + rect(-5, 450, 1010, 120, '#5a4030', 'stroke="none"');
    if (bg && has('PROP-skis7')) s += g(rackOfSkis(), 'class="hot" data-w="ski"');
    else if (R.skiboard || !bg) s += g(skiBoard(500, 60, 1.55), 'class="hot" data-w="ski"');
    return s + people(R, 548, 0.9, 80, 500);
  }
  const OWNERS = ['Hôtel', 'Mme Arnaud', 'Colette', 'M. Rey', 'Josette', 'Marcel'];
  function rackOfSkis() {  // clue-critical: slot 4, M. Rey, is empty
    const b = B('skis7');
    return b.slots.map((x, i) => `<text x="${x}" y="${b.names - 20}" font-size="17" fill="#3a2412" text-anchor="middle" ${SERIF} font-weight="bold">${i + 1}</text>` +
      `<text x="${x}" y="${b.names + 6}" font-size="14.5" fill="#3a2412" text-anchor="middle" ${HAND} font-weight="bold"${OWNERS[i].length > 8 ? ' textLength="76" lengthAdjust="spacingAndGlyphs"' : ''}>${OWNERS[i]}</text>` +
      (OWNERS[i] === 'M. Rey' ? `<rect x="${x - 34}" y="150" width="68" height="250" fill="#fff" opacity="0"/>` : img('PROP-skis7', x, b.rail, OWNERS[i] === 'Colette' ? b.skiH * .74 : b.skiH))).join('');
  }
  // the ski rack: six numbered slots with their owners; number 4, M. Rey, is empty
  function skiBoard(x, y, k) {
    const owners = OWNERS;
    let s = rect(x, y, 300 * k, 230 * k, '#6a4a30', `rx="${6 * k}" stroke-width="${3 * k}"`);
    owners.forEach((who, i) => {
      const cx = x + (28 + i * 49) * k;
      s += txt(cx, y + 222 * k, String(i + 1), 12 * k, '#f4efe2', `${SERIF} font-weight="bold"`) + txt(cx, y + 18 * k, who, 10 * k, '#f4efe2', `${SERIF} font-weight="bold"` + (who.length > 7 ? ` textLength="${44 * k}" lengthAdjust="spacingAndGlyphs"` : ''));
      if (who !== 'M. Rey') s += rect(cx - 9 * k, y + 28 * k, 7 * k, 176 * k, '#c8a060', `rx="${3 * k}" stroke-width="${k}"`) + rect(cx + 2 * k, y + 28 * k, 7 * k, 176 * k, '#c8a060', `rx="${3 * k}" stroke-width="${k}"`);
    });
    return s;
  }

  function restaurant(R) {
    const bg = artBg(R, 'BG-restaurant7');
    let s = bg || rect(-5, -5, 1010, 570, '#e8d8b8', 'stroke="none"') + rect(560, 40, 380, 220, SKY.jour) + g(path('M560 220 L700 100 L800 180 L860 90 L940 200 L940 260 L560 260 Z', SNOW), 'class="hot" data-w="montagne"') +
      rect(560, 40, 380, 220, 'none', 'stroke-width="8"') + rect(60, 400, 880, 30, '#f4efe2');
    s += bg ? `<clipPath id="guests7"><rect x="0" y="0" width="1000" height="384"/></clipPath><g clip-path="url(#guests7)">${people(R, 548, 0.9)}</g>` : people(R, 548, 0.9);
    if (bg) s += `<clipPath id="table7"><path d="M150 287 H848 L858 378 L842 386 V424 H160 V386 L144 378 Z M268 290 v-22 l8 -6 v-10 h10 v10 l8 6 v22 Z M535 290 v-22 l8 -6 v-10 h10 v10 l8 6 v22 Z M711 290 v-22 l8 -6 v-10 h10 v10 l8 6 v22 Z"/></clipPath><g clip-path="url(#table7)" pointer-events="none">${artBg(Object.assign({}, R, { place: '' }), 'BG-restaurant7')}</g>`;
    return s;
  }

  function salon(R) {
    const night = R.light === 'nuit';
    const bg = artBg(R, night && has('BG-salon7-nuit') ? 'BG-salon7-nuit' : 'BG-salon7');
    let s = bg || rect(-5, -5, 1010, 570, night ? '#4a3424' : '#8a6a44', 'stroke="none"') + rect(-5, 0, 1010, 40, '#3a2818', 'stroke="none"') +
      g(rect(460, 4, 80, 30, '#5a4028', 'stroke-width="4"'), 'class="hot" data-w="grenier"') +
      rect(60, 80, 160, 150, night ? '#1c2440' : '#c8d0dc') + rect(60, 80, 160, 150, 'none', 'stroke-width="8"') +
      rect(780, 220, 160, 230, '#8a8a8a') + rect(810, 330, 100, 90, night ? '#e8762a' : '#3a2a1a') + rect(-5, 450, 1010, 120, '#5a4030', 'stroke="none"');
    if (!bg && R.storm) { for (let i = 0; i < 10; i++) { const x = 70 + (i * 37) % 130, y = 90 + (i * 29) % 120; s += `<line x1="${x}" y1="${y}" x2="${x + 14}" y2="${y + 5}" stroke="#ffffff" stroke-width="2" pointer-events="none"/>`; } }
    if (bg && R.time) s += clockHands(B('salon7').clock, R.time);
    if (R.coat && has('PROP-manteau7')) s += g(img('PROP-manteau7', ...B('salon7').coat), 'class="hot" data-w="manteau" data-o="manteau"');
    else if (R.coat) s += g(rect(735, 300, 8, 150, '#5a3a20') + ell(739, 330, 34, 70, FUR) + ell(739, 262, 24, 10, '#7a7a76'), 'class="hot" data-w="manteau"');
    s += people(R, 548, 0.85, 80, 700);
    if (R.ghost && has('POSE-FAN-fantome')) s += g(img('POSE-FAN-fantome', ...B('salon7').ghost), 'class="hot" data-w="jambon"');
    else if (R.ghost) s += g(ell(560, 330, 46, 110, 'rgba(210,214,220,.85)') + circ(560, 230, 26, 'rgba(210,214,220,.9)') + ell(610, 340, 26, 16, '#c8786a'), 'class="hot" data-w="jambon"');
    if (R.sac) s += `<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.45)"/>` + g(sackOfTobacco(500, 300), 'class="hot" data-w="tabac"');
    return s;
  }
  function clockHands([cx, cy, r], t) {  // the mantel clock shows the scene's time
    const [h, m] = String(t).split('h').map(Number), a = ((h % 12) + m / 60) * 30, b = m * 6;
    const hand = (deg, len, w) => `<line x1="${cx}" y1="${cy}" x2="${(cx + Math.sin(deg * Math.PI / 180) * len).toFixed(1)}" y2="${(cy - Math.cos(deg * Math.PI / 180) * len).toFixed(1)}" stroke="${INK}" stroke-width="${w}" stroke-linecap="round"/>`;
    return `<g pointer-events="none">${hand(a, r * .5, 3)}${hand(b, r * .8, 2)}</g>`;
  }
  function sackOfTobacco(x, y) {
    if (has('PROP-sac7')) return img('PROP-sac7', x, y + 190, 380);
    let s = ell(x, y + 40, 170, 110, '#6a4a2a', 'stroke-width="5"');
    [-110, -40, 30, 100].forEach((dx, i) => { s += rect(x + dx - 30, y - 20 + (i % 2) * 20, 64, 90, ['#c8b070', '#b8483a', '#3a6a8a', '#c8b070'][i], 'rx="4"') + rect(x + dx - 12, y + (i % 2) * 20, 28, 28, '#c8323a') + path(`M${x + dx + 2} ${y + 6 + (i % 2) * 20} v16 M${x + dx - 6} ${y + 14 + (i % 2) * 20} h16`, 'none', 'stroke="#ffffff" stroke-width="4"'); });
    return s;
  }

  function grenier(R) {
    const bg = artBg(R, 'BG-grenier7');
    let s = bg || rect(-5, -5, 1010, 570, '#5a4632', 'stroke="none"') + path('M0 0 L500 -40 L1000 0 L1000 120 L0 120 Z', '#3a2a1a') +
      rect(760, 160, 180, 260, '#f4f6fa') + storm(true) + rect(200, 380, 120, 70, '#8a6a4a') + g(ell(260, 372, 34, 18, '#c8786a'), 'class="hot" data-w="jambon"') +
      rect(-5, 450, 1010, 120, '#4a3828', 'stroke="none"');
    return s + people(R, 548, 0.9);
  }

  function luge(R) {  // Monday: the painted picture; until it exists, the summit with the inspector on the sled
    return artBg(R, 'KEY-LUGE-7') || sommet(Object.assign({}, R, { place: 'sommet7', light: 'jour', luge: false, pose: { ISI: 'luge' } }));
  }
  function vue(R) {  // the first ride up: the cabin above the sea of fog; until the picture exists, the inside of the cabin
    return artBg(R, 'KEY-VUE-7') || cabine(Object.assign({}, R, { place: 'cabine7' }));
  }
  function fin(R) {
    const bg = artBg(R, 'KEY-FIN-7');
    if (bg) return bg;
    return rect(-5, -5, 1010, 570, '#8a5a34', 'stroke="none"') + rect(140, 380, 720, 40, '#c8a070') + g(ell(500, 370, 80, 30, '#e8c860') + rect(440, 370, 120, 50, '#8a3a2a'), 'class="hot" data-w="fondue"') +
      people(R, 548, 0.8);
  }

  // ---------- overlays: the letter, the register ----------
  function letterSheet(cx, cy, k = 1) {
    return g(rect(cx - 210 * k, cy - 140 * k, 420 * k, 280 * k, '#fbf8ee', `stroke-width="${3 * k}"`) +
      txt(cx, cy - 30 * k, 'Si vous montez samedi,', 30 * k, '#1a1a1a', `${HAND}`) + txt(cx, cy + 22 * k, 'vous ne descendrez pas.', 30 * k, '#1a1a1a', `${HAND}`), 'class="hot" data-w="lettre"');
  }
  function envelope(cx, cy, k = 1) {  // clue-critical: the postmark (Grenoble, Thursday 14 February 1935, 8 a.m.)
    let s = rect(cx - 230 * k, cy - 130 * k, 460 * k, 260 * k, '#efe2c4', `stroke-width="${3 * k}"`) +
      txt(cx - 20 * k, cy + 60 * k, 'Monsieur Edmond Faure', 22 * k, '#1a1a1a', HAND) + txt(cx - 20 * k, cy + 92 * k, 'Faure &amp; Cie · Grenoble', 20 * k, '#1a1a1a', HAND) +
      `<rect x="${cx + 146 * k}" y="${cy - 118 * k}" width="${68 * k}" height="${80 * k}" fill="#f6efdc" stroke="${INK}" stroke-width="${1.5 * k}" stroke-dasharray="${3 * k} ${2.4 * k}"/>` + rect(cx + 153 * k, cy - 111 * k, 54 * k, 66 * k, '#c8463a', `stroke-width="${1.5 * k}"`) +
      `<path d="M${cx + 157 * k} ${cy - 56 * k} l${14 * k} ${-26 * k} l${8 * k} ${12 * k} l${10 * k} ${-20 * k} l${14 * k} ${34 * k} Z" fill="#f6efdc"/>`;
    const px = cx + 50 * k, py = cy - 72 * k;
    s += `<circle cx="${px}" cy="${py}" r="${54 * k}" fill="rgba(239,226,196,.85)" stroke="#3a3a8a" stroke-width="${3 * k}"/>` +
      txt(px, py - 16 * k, 'GRENOBLE', 13 * k, '#3a3a8a', `${SERIF} font-weight="bold"`) + txt(px, py + 6 * k, '14 · 2 · 35', 14 * k, '#3a3a8a', SERIF) + txt(px, py + 28 * k, '8 H', 14 * k, '#3a3a8a', SERIF);
    return g(s, 'class="hot" data-w="tampon"');
  }
  function registerPage(cx, cy, k = 1) {  // clue-critical: who lives where, and arrived when
    const rows = [['M. et Mme Faure', 'Grenoble', 'vendredi'], ['M. Rey', 'Lyon', 'vendredi'], ['Mme Arnaud et sa fille', 'Paris', 'vendredi'],
      ['M. et Mme Pelletier', 'Paris', 'à Chamonix depuis lundi'], ['M. Ménard', 'Paris', 'vendredi']];
    let s = rect(cx - 300 * k, cy - 170 * k, 600 * k, 340 * k, '#fbf6e4', `stroke-width="${3 * k}"`) + txt(cx, cy - 132 * k, 'HÔTEL DU BRÉVENT', 22 * k, '#7a2a1a', `${SERIF} font-weight="bold" letter-spacing="2"`);
    rows.forEach(([n, v, d], i) => {
      const y = cy - 80 * k + i * 54 * k;
      s += `<line x1="${cx - 280 * k}" y1="${y + 14 * k}" x2="${cx + 280 * k}" y2="${y + 14 * k}" stroke="#c8b890" stroke-width="${k}"/>` +
        `<text x="${cx - 270 * k}" y="${y}" font-size="${19 * k}" fill="#1a1a3a" ${HAND}>${n}</text>` + `<text x="${cx - 20 * k}" y="${y}" font-size="${19 * k}" fill="#1a1a3a" ${HAND}>${v}</text>` +
        `<text x="${cx + 86 * k}" y="${y}" font-size="${16 * k}" fill="#1a1a3a" ${HAND}>${d}</text>`;
    });
    return g(s, 'class="hot" data-w="registre"');
  }
  const dim = '<rect x="0" y="0" width="1000" height="560" fill="rgba(20,24,40,.55)"/>';

  function render(R) {
    const inner = { gare7: gare, cabine7: cabine, planpraz7: planpraz, sommet7: sommet, machines7: machines, skis7: skis,
      restaurant7: restaurant, salon7: salon, grenier7: grenier, luge7: luge, vue7: vue, fin7: fin }[R.place] || salon;
    let s = inner(R);
    if (R.scope) s = g(scopeView(), 'class="hot" data-w="neige"');
    if (R.letter) s += dim + letterSheet(500, 280, 1.2);
    if (R.register) s += dim + registerPage(500, 280, 1.3);
    return `<svg viewBox="0 0 1000 560" xmlns="http://www.w3.org/2000/svg" class="scene-svg" role="img">${s}<rect x="2" y="2" width="996" height="556" fill="none" stroke="${INK}" stroke-width="6"/></svg>`;
  }

  // ---------- close-ups (investigation) ----------
  const W = 'viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg"';
  // a magnified piece of a painted place: (x, y, w) in scene units, 600×380 on screen
  function zoomOf(bgId, x, y, w, over = '') {
    const a = has(bgId); if (!a) return null;
    const s = Math.max(1000 / a.w, 560 / a.h), W0 = a.w * s, H0 = a.h * s, h = w * 380 / 600;
    return `<svg ${W}><svg x="0" y="0" width="600" height="380" viewBox="${x} ${y} ${w} ${h}" preserveAspectRatio="none"><image href="${a.src}" x="${(1000 - W0) / 2}" y="${(560 - H0) / 2}" width="${W0}" height="${H0}"/>${over}</svg></svg>`;
  }
  function realCloseup(id) {
    if (id === 'cabine') return zoomOf('BG-cabine7-ouverte', 545, 110, 380);
    if (id === 'levier' && has('BG-machines7')) return zoomOf('BG-machines7', 395, 290, 300, leverArm(...B('machines7').stand, false, 1));
    if (id === 'skis' && has('BG-skis7') && has('PROP-skis7')) return zoomOf('BG-skis7', 405, 30, 560, rackOfSkis());
    if (id === 'manteau' && has('PROP-manteau7')) return `<svg ${W}><rect width="600" height="380" fill="#6a4a30"/>${[100, 200, 300, 400, 500].map(x => path(`M${x} 0 V380`, 'none', 'stroke="#513722" stroke-width="3"')).join('')}${img('PROP-manteau7', 300, 640, 640)}</svg>`;
    const roof = id === 'toit' && has('CU-toit7-ferme');
    if (roof) {  // clue-critical: a man's footprints in the frost, from the hatch to the edge of the roof
      const s = Math.max(600 / roof.w, 380 / roof.h), w = roof.w * s, h = roof.h * s, oy = ((LAY.props || {}).toit7 || {}).oy ?? (380 - h) / 2;
      const prints = (((LAY.props || {}).toit7 || {}).prints || []).map(([x, y, a, k]) => `<g transform="translate(${x} ${y}) rotate(${a}) scale(${k})"><ellipse cx="0" cy="-7" rx="6.5" ry="10" fill="#6f7f9c"/><ellipse cx="0" cy="9" rx="5" ry="6" fill="#6f7f9c"/></g>`).join('');
      return `<svg ${W}><image href="${roof.src}" x="${(600 - w) / 2}" y="${oy}" width="${w}" height="${h}"/>${prints}</svg>`;
    }
    return null;
  }
  function closeup(id, side) {
    const real = realCloseup(id); if (real) return real;
    if (id === 'lettre') return `<svg ${W}><rect width="600" height="380" fill="#5a4a3a"/>${side === 'back' ? envelope(300, 190, 1.1) : letterSheet(300, 190, 1.2)}</svg>`;
    if (id === 'registre') return `<svg ${W}><rect width="600" height="380" fill="#5a4a3a"/>${registerPage(300, 190, 0.95)}</svg>`;
    if (id === 'cles') return `<svg ${W}><rect width="600" height="380" fill="#5a5048"/>${keyBoard(100, 20, 1.55)}</svg>`;
    if (id === 'skis') return `<svg ${W}><rect width="600" height="380" fill="#8a6a4a"/>${skiBoard(120, 12, 1.2)}</svg>`;
    if (id === 'manteau') return `<svg ${W}><rect width="600" height="380" fill="#4a3424"/>${ell(300, 200, 150, 170, FUR, 'stroke-width="4"')}` +
      `${rect(200, 170, 70, 60, '#7a7a76', 'rx="8"')}${rect(330, 170, 70, 60, '#7a7a76', 'rx="8"')}${path('M300 40 L300 370', 'none', 'stroke-width="3"')}</svg>`;
    if (id === 'cabine') return `<svg ${W}><rect width="600" height="380" fill="#8a2a24"/>${rect(80, 40, 440, 280, '#dfe3e6', 'stroke-width="8"')}` +
      `${rect(470, 150, 40, 70, '#c8c8c8', 'rx="6"')}${path('M490 160 v50', 'none', 'stroke-width="6"')}</svg>`;
    if (id === 'toit') {  // clue-critical: a man's footprints in the frost on the cabin roof, from the hatch to the edge
      let s = `<svg ${W}><rect width="600" height="380" fill="#3a3a44"/>${rect(60, 70, 480, 260, '#dfe6ee', 'stroke-width="5"')}${rect(90, 100, 90, 70, '#8a2a24', 'stroke-width="4"')}`;
      [[200, 150], [240, 190], [280, 160], [320, 200], [360, 170], [400, 210], [440, 180], [480, 220]].forEach(([x, y], i) => {
        s += `<ellipse cx="${x}" cy="${y}" rx="11" ry="20" fill="#8a96a8" transform="rotate(${i % 2 ? 20 : -20} ${x} ${y})" stroke="none"/>`;
      });
      return s + '</svg>';
    }
    if (id === 'levier') return `<svg ${W}><rect width="600" height="380" fill="#5a5048"/>${rect(240, 160, 120, 200, '#3a3a3a')}${path('M300 210 L420 90', 'none', 'stroke="#c83a2a" stroke-width="22"')}${circ(420, 90, 26, '#c83a2a')}</svg>`;
    return '';
  }

  function portrait(id) {
    const pa = has('PORTRAIT-' + id);
    if (pa) return `<img class="portrait" src="${pa.src}" alt="">`;
    const fn = CHAR7[id]; if (!fn) return '';
    const top = { ISI: -252, COL: -142, FEL: -158, MOL: -210, JOL: -210, FAU: -228, HEL: -230, REY: -226, DEL: -216, MAR: -218, JOS: -200, MAT: -210, GAI: -230 }[id] || -200;
    return `<svg viewBox="-60 ${top} 120 120" xmlns="http://www.w3.org/2000/svg" class="portrait">${fn({})}</svg>`;
  }

  window.ART = { render, closeup, portrait, figure, has };
})();
