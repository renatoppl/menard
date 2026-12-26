/* ==========================================================================
   ENGINE — Les Enquêtes de l'inspecteur Ménard (prototype; one engine, every case)
   Data: window.CASE (built from script/caseN.json)
   Art:  window.ART  (game/src/art.js)
   ========================================================================== */
(function () {
  const C = window.CASE;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
  const clone = o => JSON.parse(JSON.stringify(o));
  const SAVE_KEY = (C.meta && C.meta.saveKey) || 'valise-rouge-save-v1';
  // Recorded audio: window.AUDIO is embedded by tools/build.py from the files present in audio/.
  // { voice: { '<line-id>[.slow|.simple]': 'assets/audio/voice/...' }, music: { cue: src }, amb: { cue: src }, sfx: { name: src } }
  // Any line without a file falls back to the browser's French voice, so audio can arrive gradually.
  const AUD = window.AUDIO || { voice: {}, music: {}, amb: {}, sfx: {} };

  const TIME_SAY = C.times || {}; // '10h00' → 'Il est dix heures.' (script/case1.json)
  // audio ID of a clock time; a case that says its times another way (case 6: « trois heures et quart ») prefixes them (meta.timeIdPrefix)
  const TIME_ID = t => 'TIME-' + ((C.meta && C.meta.timeIdPrefix) || '') + t;

  // ---------------- state ----------------
  const fresh = () => ({ gender: null, phase: 'title', si: 0, st: 0, R: null, words: [], clues: [], ded: {}, solved: [], seen: [], replay: null, reu: 0, hubIntro: false, asked: {} });
  let G = fresh();
  const settings = { slow: false, en: false, voiceName: null, music: true };
  // The entry screen (index.html, the drawer) reads this record: case number → 'progress' | 'solved'. Browser only.
  function mark(state) {
    try {
      const k = 'menard-affaires-v1', r = JSON.parse(localStorage.getItem(k)) || {}, n = C.meta.case;
      if (r[n] !== 'solved') { r[n] = state; localStorage.setItem(k, JSON.stringify(r)); }
    } catch (e) {}
  }
  function save() { try { localStorage.setItem(SAVE_KEY, JSON.stringify({ G, settings })); } catch (e) {} }
  function load() { try { const s = JSON.parse(localStorage.getItem(SAVE_KEY)); if (s && s.G) { Object.assign(settings, s.settings || {}); return s.G; } } catch (e) {} return null; }

  const tpl = s => (s || '')
    .replace(/\{prêt\}/g, G.gender === 'f' ? 'prête' : 'prêt')
    .replace(/\{anglais\}/g, G.gender === 'f' ? 'anglaise' : 'anglais');

  // ---------------- speech ----------------
  let speechToken = 0; // bumps on every new utterance; stale onend callbacks are ignored
  const TTS = {
    voices: [], fr: [],
    init() {
      if (!('speechSynthesis' in window)) return;
      const pick = () => {
        this.voices = speechSynthesis.getVoices();
        this.fr = this.voices.filter(v => /^fr/i.test(v.lang));
        fillVoiceSelect();
      };
      pick(); speechSynthesis.onvoiceschanged = pick;
    },
    voiceFor(gender) {
      if (!this.fr.length) return null;
      if (settings.voiceName) { const v = this.fr.find(v => v.name === settings.voiceName); if (v && gender !== 'f2') return v; }
      const frFR = this.fr.filter(v => /fr[-_]FR/i.test(v.lang));
      const pool = frFR.length ? frFR : this.fr;
      const F = /(amélie|amelie|audrey|aurélie|aurelie|marie|julie|hortense|denise|céline|celine|léa|lea|virginie|sylvie|eloise|vivienne|brigitte|coralie|jacqueline|yvette|josephine|google français)/i;
      const M = /(thomas|daniel|nicolas|paul|henri|claude|jacques|rémy|remy|yves|alain|jerome|jérôme|maurice|lucien|antoine|guillaume)/i;
      const want = gender === 'f' ? F : M;
      return pool.find(v => want.test(v.name)) || pool[0];
    },
    say(text, who, opts = {}, onend) {
      if (!('speechSynthesis' in window)) { onend && setTimeout(onend, 600); return; }
      const clean = (text || '').replace(/[«»“”]/g, '').replace(/Z+z*[\s…z]*/g, ' ').replace(/[\u{1F300}-\u{1FAFF}]/gu, '').trim();
      if (!clean) { onend && setTimeout(onend, 300); return; }
      const ch = C.characters[who] || C.characters.ISI;
      const u = new SpeechSynthesisUtterance(clean);
      u.lang = 'fr-FR';
      const v = this.voiceFor(ch.voice.gender); if (v) u.voice = v;
      u.pitch = ch.voice.pitch; u.rate = ch.voice.rate * (settings.slow || opts.slow ? 0.68 : 1);
      Music.duck(true);
      let done = false;
      const fin = () => { if (done) return; done = true; Music.duck(false); onend && onend(); };
      u.onend = fin; u.onerror = fin;
      // some browsers never fire onend without a voice: safety net based on length
      setTimeout(fin, 1500 + clean.length * 110 / (u.rate || 1));
      speechSynthesis.speak(u);
    },
    stop() { if ('speechSynthesis' in window) speechSynthesis.cancel(); }
  };
  let voiceEl = null;
  function stopVoice() { speechToken++; TTS.stop(); if (voiceEl) { voiceEl.onended = null; voiceEl.pause(); voiceEl = null; } Music.duck(false); }
  // Speak by stable ID (recorded file if present) or text (browser voice). onend fires once, unless interrupted.
  function speak(id, text, who, opts = {}, onend) {
    stopVoice();
    const tok = speechToken;
    const end = () => { if (tok === speechToken) onend && onend(); };
    const slow = settings.slow || opts.slow;
    const variants = opts.simple ? [id + '.simple'] : slow ? [id + '.slow', id] : [id];
    const src = id && variants.map(k => AUD.voice[k]).find(Boolean);
    if (src) {
      const a = voiceEl = new Audio(src);
      if (slow && !AUD.voice[id + '.slow']) a.playbackRate = 0.8;
      Music.duck(true);
      a.onended = () => { Music.duck(false); end(); };
      a.onerror = () => { Music.duck(false); if (tok === speechToken) TTS.say(text, who, opts, end); };
      a.play().catch(() => { if (tok === speechToken) TTS.say(text, who, opts, end); });
      return;
    }
    TTS.say(text, who, opts, end);
  }
  function play(line, who, opts = {}, onend) {
    const text = tpl(opts.text || line.fr);
    // gendered lines ({prêt}/{anglais}) have per-gender recordings: <id>.f / <id>.m
    const id = line.id && /\{(prêt|anglais)\}/.test(line.fr || '') ? `${line.id}.${G.gender || 'm'}` : line.id;
    speak(id, text, who, opts, onend);
  }
  // Short utterances that aren't script lines (words, clue text, taps, times) use derived IDs: W-<key>, CLUE-<id>, TAP-<who>, TIME-<t>
  const sayWord = k => C.words[k] && speak('W-' + k, C.words[k].fr, 'ISI');

  // ---------------- music + ambience ----------------
  // Two looping channels (music, ambience), cross-faded per scene; music ducks under voices.
  const Music = {
    ch: { music: null, amb: null }, cur: { music: null, amb: null }, ducked: false,
    base: { music: 0.32, amb: 0.22 },
    vol(kind) { return settings.music === false ? 0 : this.base[kind] * (this.ducked && kind === 'music' ? 0.45 : 1); },
    set(kind, cue) {
      const src = cue && (AUD[kind] || {})[cue];
      if (this.cur[kind] === (src ? cue : null) && (src ? this.ch[kind] : true)) return;
      const old = this.ch[kind];
      if (old) this.fade(old, 0, 900, () => old.pause());
      this.cur[kind] = src ? cue : null; this.ch[kind] = null;
      if (!src) return;
      const a = new Audio(src); a.loop = true; a.volume = 0; this.ch[kind] = a;
      a.play().then(() => this.fade(a, this.vol(kind), 1400)).catch(() => {});
    },
    scene(cues) { this.set('music', cues.music); this.set('amb', cues.amb); },
    duck(on) { if (this.ducked === on) return; this.ducked = on; this.refresh(250); },
    refresh(ms = 300) { ['music', 'amb'].forEach(k => this.ch[k] && this.fade(this.ch[k], this.vol(k), ms)); },
    fade(a, to, ms, then) {
      clearInterval(a._f); const from = a.volume, t0 = performance.now();
      a._f = setInterval(() => { const p = Math.min(1, (performance.now() - t0) / ms); a.volume = Math.max(0, Math.min(1, from + (to - from) * p)); if (p >= 1) { clearInterval(a._f); then && then(); } }, 40);
    }
  };
  // One-shot sound effects (audio/sfx/<name>.*), on the 🎵 toggle like the music (force: a sound the player asked to hear).
  // Missing file → silence. Returns the playing Audio (or null); a sound that cannot start fires its onerror.
  function sfx(name, vol = 0.5, force = false) {
    const src = (AUD.sfx || {})[name];
    if (!src || (settings.music === false && !force)) return null;
    try { const a = new Audio(src); a.volume = vol; a.play().catch(() => a.onerror && a.onerror()); return a; } catch (e) { return null; }
  }
  let listenEl = null;  // a recording played from a close-up (object "listen")
  function stopListen() { if (listenEl) { listenEl.onended = listenEl.onerror = null; listenEl.pause(); listenEl = null; } }
  // The train leaves (platform → on board, or a station sign goes away) or arrives (a station sign appears).
  const ONBOARD = ['compartiment', 'restaurant'];
  function trainEvent(a, b) {
    if (!a || !b || !ONBOARD.includes(b.place)) return null;
    if (!ONBOARD.includes(a.place)) return 'depart';
    if (!a.station && b.station) return 'arrive';
    if (a.station && !b.station) return 'depart';
    return null;
  }
  // default cues per place; a scene can override with "music"/"amb" in case1.json
  const PLACE_CUES = Object.assign({
    quai_ostende: { music: 'voyage', amb: 'quai' }, compartiment: { music: 'voyage', amb: 'train' },
    restaurant: { music: 'restaurant', amb: 'train' }, quai_bruxelles: { music: 'fin', amb: 'quai' }
  }, C.placeCues || {});
  // case-wide cues (title screen, hub, gathering, end card); case 2+ set them in "music" of the case JSON
  const CUES = Object.assign({ title: 'titre', hub: 'enquete', hubAmb: 'train', reunion: 'reunion', reunionAmb: null, end: 'fin' }, C.music || {});
  const ASKS = Object.keys(C.investigation.asks);  // 'ou', 'quoi', 'qui' (in the JSON's order)
  function cuesFor(sc, R) { const d = PLACE_CUES[(R || {}).place] || {}; return { music: (sc && sc.music) || d.music, amb: (sc && sc.amb) || d.amb }; }

  function fillVoiceSelect() {
    const sel = $('#voiceSel'); if (!sel) return;
    sel.innerHTML = '<option value="">Auto</option>' + TTS.fr.map(v => `<option ${v.name === settings.voiceName ? 'selected' : ''}>${v.name}</option>`).join('');
    $('#noVoice').hidden = TTS.fr.length > 0;
  }

  // ---------------- rendering ----------------
  function curScene() { return (G.phase === 'finale' ? C.finale : C.scenes)[G.si]; }
  function renderScene() {
    $('#scene').innerHTML = ART.render(G.R);
    $('#clock').textContent = '🕰 ' + (G.R.time || '');
    const sc = G.phase === 'hub' || G.phase === 'reunion' ? { title: 'L’enquête' } : curScene();
    $('#where').textContent = sc ? sc.title : '';
  }
  function setSpeaking(id) { G.R.speaking = id; $$('#scene .char').forEach(el => el.classList.toggle('speaking', el.dataset.c === id)); }

  // Every word of the French line is tappable: you hear it alone (and collect it if it's a notebook word).
  // Multi-word expressions (script/gloss.json: "s'il vous plaît", "j'ai mal à la tête"…) are ONE tap target:
  // you hear the whole expression. EN mode shows the English of just what you tapped, nothing else.
  const WORD_BY_FORM = {};
  Object.entries(C.words).forEach(([k, w]) => { WORD_BY_FORM[w.fr.toLowerCase().replace(/^(le|la|les|l'|un|une|des)\s*/, '')] = k; });
  const GL = C.gloss || { expr: [], words: {}, lines: {} };
  GL.expr.forEach(x => { x.t = x.k.split(' '); });  // already longest first (tools/build.py)
  const EXPR_BY_ID = Object.fromEntries(GL.expr.map(x => [x.id, x]));
  const norm = w => w.toLowerCase().replace(/’/g, "'");
  const esc = t => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const WORD = /[A-Za-zÀ-ÖØ-öø-ÿŒœ]+(?:['’-][A-Za-zÀ-ÖØ-öø-ÿŒœ]+)*/g;  // same pattern as tools/build.py WORD_RE
  function frHTML(text, lineId) {
    const toks = [...text.matchAll(WORD)].map(m => ({ a: m.index, b: m.index + m[0].length, w: norm(m[0]) }));
    // an expression matches when its words follow each other separated by spaces only (never across punctuation)
    const exprAt = i => GL.expr.find(x => x.t.length <= toks.length - i &&
      x.t.every((w, j) => toks[i + j].w === w && (j === 0 || /^\s+$/.test(text.slice(toks[i + j - 1].b, toks[i + j].a)))));
    let out = '', pos = 0;
    for (let i = 0; i < toks.length;) {
      const x = exprAt(i), n = x ? x.t.length : 1, a = toks[i].a, b = toks[i + n - 1].b;
      out += esc(text.slice(pos, a)) + `<span class="w${x ? ' x' : ''}"${x ? ` data-x="${x.id}"` : ''}${lineId ? ` data-l="${lineId}"` : ''}>${esc(text.slice(a, b))}</span>`;
      pos = b; i += n;
    }
    return out + esc(text.slice(pos));
  }
  function glossOf(sp) {
    const k = norm(sp.textContent), over = (GL.lines[sp.dataset.l] || {})[k];
    return over || (sp.dataset.x ? EXPR_BY_ID[sp.dataset.x].en : GL.words[k]) || '';
  }
  const clearGloss = () => $$('.gloss').forEach(x => x.parentNode.removeChild(x));
  function showGloss(sp) {
    clearGloss();
    const en = glossOf(sp); if (!en) return;
    const r = sp.getBoundingClientRect(), d = document.createElement('div');
    d.className = 'gloss'; d.textContent = en; d.lang = 'en';
    d.style.left = (r.left + r.width / 2) + 'px'; d.style.top = (r.top - 6) + 'px';
    document.body.appendChild(d);
    clearTimeout(showGloss._t); showGloss._t = setTimeout(clearGloss, 3200);
  }
  function onLineWordTap(e) {
    const sp = e.target.closest('.w'); if (!sp) return;
    const t = sp.textContent;
    sp.classList.remove('heard'); void sp.offsetWidth; sp.classList.add('heard');
    if (settings.en) showGloss(sp);
    if (sp.dataset.x) {  // a whole expression: hear it whole; collect any notebook word inside it
      t.split(/\s+/).forEach(w => WORD_BY_FORM[norm(w)] && addWord(WORD_BY_FORM[norm(w)]));
      return speak(sp.dataset.x, t, 'ISI', { slow: true });
    }
    const k = WORD_BY_FORM[norm(t)];
    if (k) { addWord(k); sayWord(k); } else speak(null, t, 'ISI', { slow: true });
  }

  let current = null; // the line currently shown (for replay / pardon)
  function showLine(line, who, then) {
    who = who || line.who || 'ISI';
    current = { line, who };
    const ch = C.characters[who] || C.characters.ISI;
    $('#spk').innerHTML = `<span class="spk-portrait">${ART.portrait(who)}</span><span class="spk-name">${ch.name}</span>`;
    $('#fr').innerHTML = frHTML(tpl(line.fr), line.id);
    setSpeaking(who);
    highlight(line.hl);
    play(line, who, {}, () => { setSpeaking(null); then && then(); });
  }
  // "hl": [IDs] on a line makes those characters glow one after another (Isidore pointing while he counts)
  function highlight(ids) {
    $$('#scene .char').forEach(el => {
      const i = (ids || []).indexOf(el.dataset.c);
      el.classList.toggle('hl', i >= 0);
      el.style.animationDelay = i >= 0 ? (i * 0.45) + 's' : '';
    });
  }
  function setControls({ next = true, label = '▶', options = null } = {}) {
    $('#next').hidden = !next; $('#next').textContent = label;
    const box = $('#opts'); box.innerHTML = '';
    box.hidden = !options;
    if (options) options.forEach(o => box.appendChild(o));
  }
  // sayId: stable audio ID for the option's words (e.g. S01-Q02-O1). The player hears what they chose, then the reaction.
  function optButton(o, onClick, sayId) {
    const b = document.createElement('button');
    b.className = 'opt';
    if (o.who) { b.innerHTML = `${ART.portrait(o.who)}<span class="opt-name">${C.characters[o.who].name}</span>`; b.title = C.characters[o.who].name; b.classList.add('opt-portrait'); }
    else b.innerHTML = `<span class="opt-icon">${o.icon || ''}</span><span>${tpl(o.fr)}</span>`;
    b.onclick = () => {
      if (b.closest('#opts').classList.contains('busy')) return;
      if (o.who) return onClick();
      $('#opts').classList.add('busy'); b.classList.add('picked');
      let fired = false;
      const go = () => { if (fired) return; fired = true; $('#opts').classList.remove('busy'); b.classList.remove('picked'); onClick(); };
      speak(sayId, tpl(o.fr), 'ISI', {}, go);
      setTimeout(go, 2200);
    };
    return b;
  }

  function toast(html, ms = 1800) {
    const t = $('#toast'); t.innerHTML = html; t.hidden = false;
    // a message about the notebook (💡, errors) must be in front of it, not behind it on the picture
    const over = !$('#modal').hidden, home = over ? document.body : $('#stage');
    if (t.parentElement !== home) home.appendChild(t);
    t.classList.toggle('over', over);
    t.classList.remove('pop'); void t.offsetWidth; t.classList.add('pop');
    clearTimeout(toast._t); toast._t = setTimeout(() => (t.hidden = true), ms);
  }
  function floatLabel(evt, html) {
    const f = document.createElement('div'); f.className = 'float'; f.innerHTML = html;
    const box = $('#stage').getBoundingClientRect();
    f.style.left = (evt.clientX - box.left) + 'px'; f.style.top = (evt.clientY - box.top - 30) + 'px';
    $('#stage').appendChild(f); setTimeout(() => f.remove(), 1600);
  }

  // ---------------- collecting ----------------
  function addWord(k) {
    if (!C.words[k]) return;
    if (!G.words.includes(k)) { G.words.push(k); bumpBadge(); save(); }
  }
  function addClue(id) {
    if (!id || G.clues.includes(id)) return;
    G.clues.push(id); save(); bumpBadge();
    toast(`📌 ${C.ui.newClue.fr} <span class="tiny">${C.clues[id].icon}</span>`);
    checkUnlocks();
    if (G.phase === 'hub') showHub();  // someone may now have something to react to
  }
  // Where a missing clue is waiting: the object to look at (↻ = turn it over) or the witness to talk to (💬) / show
  // something to (🔍). It names a place to look, never the clue. A clue that needs another one first leads to that one.
  function whereIs(id, seen = []) {
    const I = C.investigation;
    if (G.clues.includes(id) || seen.includes(id)) return null;
    const o = I.objects.find(x => x.clue === id || x.clueBack === id);
    if (o) {
      if (o.needs && !G.clues.includes(o.needs)) return whereIs(o.needs, seen.concat(id));
      return `${C.words[o.word].emoji} <b>${o.label}</b>${o.clueBack === id ? ' ↻' : ''}`;
    }
    const w = Object.keys(I.people).find(p => Object.values(I.people[p]).some(a => a.clue === id));
    if (w) return `💬 <b>${C.characters[w].name}</b>`;
    for (const k of Object.keys(I.show).filter(k => I.show[k].clue === id)) {
      const [c, p] = k.split(':');
      const at = G.clues.includes(c) ? `🔍 <b>${C.characters[p].name}</b>` : whereIs(c, seen.concat(id));
      if (at) return at;
    }
    return null;
  }
  function searchHint(id) {
    const at = whereIs(id);
    play(C.ui.searchMore, 'ISI'); toast(`💡 ${C.ui.searchMore.fr} ${at || '🔎'}`, 3600);
  }
  function bumpBadge() { const b = $('#carnetBtn'); b.classList.remove('bump'); void b.offsetWidth; b.classList.add('bump'); }
  function checkUnlocks() {
    // Deductions are all open from the start (see dedHTML); a set becomes "ready" once every clue it needs is found.
    const newly = C.deductions.filter(d => d.requires.every(r => G.clues.includes(r)) && !(G.ded[d.id] && G.ded[d.id]._open));
    newly.forEach(d => { G.ded[d.id] = Object.assign(G.ded[d.id] || {}, { _open: true }); if (dedShown(d)) setTimeout(() => toast(`📓 <b>${d.title}</b> ✔ 📌`, 2200), 900); });
    save();
  }

  // ---------------- story flow ----------------
  function startScene(si, phase) {
    G.phase = phase || G.phase; G.si = si; G.st = 0;
    const sc = curScene();
    G.R = Object.assign(clone(sc.render), { time: sc.time });
    renderScene(); hideHub();
    Music.scene(cuesFor(sc, G.R));
    titleCard(sc.title, (sc.day ? sc.day + ' · ' : '') + sc.time, () => runStep());
    save();
  }
  function titleCard(title, time, then) {
    const c = $('#card'); c.innerHTML = `<div class="card-title">${title}</div><div class="card-time">${time || ''}</div>`;
    c.hidden = false; c.classList.remove('fade'); void c.offsetWidth; c.classList.add('fade');
    setControls({ next: false });
    setTimeout(() => { c.hidden = true; then && then(); }, 1500);
  }
  function runStep() {
    const sc = curScene();
    const step = sc.steps[G.st];
    $('#stage').classList.remove('looking');
    if (!step) return endScene();
    if (step.t === 'set') {
      Object.assign(G.R, step.r);
      renderScene(); G.st++; save(); return runStep();
    }
    if (step.t === 'sfx' && !step.wait) { sfx(step.name, step.vol); G.st++; save(); return runStep(); }  // one-shot sound (audio/sfx/<name>)
    if (step.t === 'sfx') {  // "wait": the story holds until the sound ends (the chimes are counted); ▶ skips it
      const at = [G.phase, G.si, G.st];
      let a = null, done = false;
      const go = () => {
        if (done) return; done = true; if (next === go) next = null;
        if (a) { a.onended = a.onerror = null; a.pause(); }
        if (G.phase === at[0] && G.si === at[1] && G.st === at[2]) { G.st++; save(); runStep(); }
      };
      a = sfx(step.name, step.vol == null ? 0.75 : step.vol);
      if (!a) { G.st++; save(); return runStep(); }
      a.onended = go; a.onerror = go;
      setControls({ label: '🔔 ▶' }); next = go;
      return;
    }
    if (step.t === 'line') { showLine(step); setControls({}); return; }
    if (step.t === 'look') {
      showLine(step, 'ISI');
      $('#stage').classList.add('looking');
      setControls({ label: '👁 ▶' });
      return;
    }
    if (step.t === 'q') return askQuestion(step, () => { G.st++; save(); runStep(); });
  }
  function askQuestion(step, done) {
    showLine(step, step.who);
    const opts = step.opts.map((o, i) => optButton(o, () => {
      if (step.any) {
        const r = step.replies && step.replies[i];
        if (r) { showLine(r, step.who); setControls({}); next = done; } else done();
        return;
      }
      if (i === step.ans) {
        const b = C.ui.bravo[Math.floor(Math.random() * C.ui.bravo.length)];
        showLine(b, step.who === 'CON' ? 'CON' : 'ISI'); flash('ok'); setControls({}); next = done;
      } else {
        flash('no'); showLine(step.wrong, step.who);
        setControls({ next: false, options: opts });
      }
    }, `${step.id}-O${i}`));
    setControls({ next: false, options: opts });
  }
  let next = null; // one-shot continuation after a reply
  function onNext() {
    if ($('#next').hidden) return;
    stopVoice();
    if (next) { const n = next; next = null; return n(); }
    if (G.phase === 'story' || G.phase === 'finale' || G.replay) { G.st++; save(); runStep(); }
  }
  function endScene() {
    const sc = curScene();
    if (!G.seen.includes(sc.id)) G.seen.push(sc.id);
    if (G.replay) { const r = G.replay; G.replay = null; G.phase = r.phase; G.si = r.si; G.st = r.st; G.R = r.R; renderScene(); save(); return resume(); }
    if (G.phase === 'story') {
      if (G.si + 1 < C.scenes.length) {
        const ev = trainEvent(sc.render, C.scenes[G.si + 1].render);
        if (ev) sfx(ev);
        return startScene(G.si + 1, 'story');
      }
      return enterHub();
    }
    if (G.phase === 'finale') {
      if (G.si + 1 < C.finale.length) return startScene(G.si + 1, 'finale');
      return theEnd();
    }
  }
  function resume() {
    if (G.phase === 'hub') return enterHub(true);
    // (a game saved in the gathering before the case asked for all its notebook sets goes back to the investigation)
    if (G.phase === 'reunion' && !C.reunion.requires.every(x => G.solved.includes(x))) { G.phase = 'hub'; return enterHub(true); }
    if (G.phase === 'reunion') return startReunion(true);
    if (G.phase === 'story' || G.phase === 'finale') { hideHub(); return runStep(); }
  }
  function replay(sceneId) {
    closeModal();
    const idx = C.scenes.findIndex(s => s.id === sceneId);
    if (idx < 0) return;
    G.replay = { phase: G.phase, si: G.si, st: G.st, R: clone(G.R) };
    G.phase = 'story'; G.si = idx; G.st = 0;
    const sc = C.scenes[idx];
    G.R = Object.assign(clone(sc.render), { time: sc.time });
    renderScene(); hideHub();
    Music.scene(cuesFor(sc, G.R));
    titleCard('Souvenir · ' + sc.title, (sc.day ? sc.day + ' · ' : '') + sc.time, () => runStep());
  }

  function flash(kind) { const s = $('#stage'); s.classList.remove('ok', 'no'); void s.offsetWidth; s.classList.add(kind); }

  // ---------------- investigation hub ----------------
  let sel = null;
  function enterHub(quiet) {
    G.phase = 'hub';
    if (!G.R || G.R.place !== C.investigation.render.place || !quiet) G.R = clone(C.investigation.render);
    renderScene(); showHub();
    Music.scene({ music: CUES.hub, amb: CUES.hubAmb });
    if (!G.hubIntro) { G.hubIntro = true; showLine(C.investigation.intro, 'ISI'); }
    else showLine(C.ui.hubAgain, 'ISI');
    setControls({ next: false });
    save();
  }
  function hideHub() { $('#hub').hidden = true; }
  // "Montrer": only the clues this witness really reacts to (a written show["CLUE:WHO"]), never an "I don't know";
  // G.shown remembers the pairs already played, so the hub can say who still has something to react to
  const showItems = p => G.clues.filter(c => C.clues[c].showable && C.investigation.show[`${c}:${p}`]);
  const showNew = p => showItems(p).filter(c => !(G.shown || {})[`${c}:${p}`]);
  function showHub() {
    const H = $('#hub'); H.hidden = false;
    const people = Object.keys(C.investigation.people);
    const ready = C.reunion.requires.every(d => G.solved.includes(d));
    const asked = G.asked || (G.asked = {});
    H.innerHTML = `
      <div class="hub-row"><div class="hub-label">👥</div>${people.map(p => { const n = ASKS.filter(k => asked[p + ':' + k]).length, all = n === ASKS.length, more = all && showNew(p).length; return `<button class="chip person ${sel === p ? 'sel' : ''}" data-p="${p}" title="${C.characters[p].name}">${ART.portrait(p)}${n ? `<span class="asked ${more ? 'more' : all ? 'all' : ''}">${more ? '🔍' : all ? '✓' : n}</span>` : ''}</button>`; }).join('')}</div>
      <div class="hub-row acts" ${sel ? '' : 'hidden'}>${ASKS.map(k => `<button class="act ${sel && asked[sel + ':' + k] ? 'done' : ''}" data-a="${k}">${C.investigation.asks[k].icon} ${C.investigation.asks[k].label}</button>`).join('')}${(() => { const it = sel ? showItems(sel) : [], nw = sel ? showNew(sel).length : 0; return `<button class="act ${it.length && !nw ? 'done' : ''}" data-a="show" ${it.length ? '' : 'disabled'}>🔍 Montrer${nw ? ` <span class="count">${nw}</span>` : ''}</button>`; })()}</div>
      <div class="hub-row"><div class="hub-label">🔎</div>${C.investigation.objects.map(o => `<button class="chip obj" data-o="${o.id}">${C.words[o.word].emoji}<span>${o.label}</span></button>`).join('')}</div>
      <div class="hub-row end"><button id="reuBtn" class="big ${ready ? 'ready' : ''}" ${ready ? '' : 'disabled'}>${ready ? '⚖️ La réunion !' : '🔒 La réunion'}</button></div>`;
    $$('.person', H).forEach(b => b.onclick = () => { sel = b.dataset.p; const ch = C.characters[sel]; showLine({ id: 'TAP-' + sel, fr: ch.tap, en: ch.tapEn }, 'ISI'); showHub(); });
    $$('.act', H).forEach(b => b.onclick = () => b.dataset.a === 'show' ? openShow(sel) : ask(sel, b.dataset.a));
    $$('.obj', H).forEach(b => b.onclick = () => openCloseup(b.dataset.o));
    $('#reuBtn').onclick = () => startReunion();
  }
  function ask(p, k) {
    const q = C.investigation.asks[k], a = C.investigation.people[p][k];
    (G.asked || (G.asked = {}))[p + ':' + k] = 1; save(); showHub();
    // Isidore asks; when he has finished, the witness answers (a new tap cancels the pending answer)
    const answer = () => {
      const ch = C.characters[p];
      current = { line: a, who: p };
      $('#spk').innerHTML = `<span class="spk-portrait">${ART.portrait(p)}</span><span class="spk-name">${ch.name}</span>`;
      $('#fr').innerHTML = `<span class="q">${frHTML(q.fr, q.id)}</span><br>${frHTML(tpl(a.fr), a.id)}`;
      setSpeaking(p);
      play(a, p, {}, () => setSpeaking(null));
      if (a.clue) addClue(a.clue);
    };
    current = { line: q, who: 'ISI' };
    $('#spk').innerHTML = `<span class="spk-portrait">${ART.portrait('ISI')}</span><span class="spk-name">${C.characters.ISI.name}</span>`;
    $('#fr').innerHTML = `<span class="q">${frHTML(q.fr, q.id)}</span>`;
    setSpeaking('ISI');
    play(q, 'ISI', {}, () => setTimeout(answer, 250));
  }
  function openShow(p) {
    const items = showItems(p), seen = G.shown || (G.shown = {});
    if (!items.length) { showLine(C.ui.lookObjects, 'ISI'); return; }
    modal(`<h3>🔍 Montrer à ${C.characters[p].name}</h3><div class="show-grid">${items.map(c => `<button class="chip ${seen[`${c}:${p}`] ? 'shown' : ''}" data-c="${c}">${C.clues[c].icon}<span>${C.clues[c].label}</span></button>`).join('')}</div>`);
    $$('#modalBody [data-c]').forEach(b => b.onclick = () => {
      closeModal();
      const key = `${b.dataset.c}:${p}`, r = C.investigation.show[key];
      seen[key] = 1; save();
      showLine(r, p);
      if (r.clue) addClue(r.clue);
      showHub();
    });
  }
  function openCloseup(id) {
    const o = C.investigation.objects.find(x => x.id === id); if (!o) return;
    addWord(o.word);
    // an object can stay shut until a clue is found ("needs": clue id, "locked": the line Isidore says meanwhile)
    if (o.needs && !G.clues.includes(o.needs)) {
      modal(`<h3>${C.words[o.word].emoji} ${o.label}</h3><div class="closeup">${ART.closeup(id, 'locked')}</div>`);
      showLine(o.locked || C.ui.searchMore, 'ISI');
      return;
    }
    let side = 'front';
    // "listen": a recording (audio/sfx/<name>) that plays after Isidore's line, and again on 🔊
    const hear = () => { stopVoice(); stopListen(); listenEl = sfx(o.listen, 0.9, true); };
    const draw = () => {
      modal(`<h3>${C.words[o.word].emoji} ${o.label}</h3><div class="closeup">${ART.closeup(id, side)}</div>${o.back ? `<button class="act" id="flip">↻ Tournez</button>` : ''}${o.listen ? `<button class="act" id="listen">🔊 Écoutez</button>` : ''}`);
      if (o.back) $('#flip').onclick = () => { side = side === 'front' ? 'back' : 'front'; draw(); if (side === 'back') { showLine(o.back, 'ISI'); addClue(o.clueBack); } else showLine(o.say, 'ISI'); };
      if (o.listen) $('#listen').onclick = hear;
    };
    draw();
    showLine(o.say, 'ISI', o.listen ? hear : null);
    if (o.clue) addClue(o.clue);
  }

  // ---------------- carnet ----------------
  let tab = 'ded';
  function openCarnet(t) {
    if (t) tab = t;
    const tabs = [['mots', '🔤 Mots'], ['ind', '📌 Indices'], ['ded', '🧠 Déductions'], ['souv', '🎞 Souvenirs']];
    let body = '';
    if (tab === 'mots') body = G.words.length ? `<div class="word-grid">${G.words.map(k => `<button class="chip word" data-k="${k}">${C.words[k].emoji}<span>${C.words[k].fr}</span>${settings.en ? `<small>${C.words[k].en}</small>` : ''}</button>`).join('')}</div>` : '<p class="empty">Touchez les objets ! 👆</p>';
    if (tab === 'ind') body = G.clues.length ? `<ul class="clue-list">${G.clues.map(c => `<li data-c="${c}"><span>${C.clues[c].icon}</span> ${C.clues[c].fr}</li>`).join('')}</ul>` : '<p class="empty">Pas encore d’indices. 🔎</p>';
    if (tab === 'ded') body = dedHTML();
    if (tab === 'souv') body = `<ul class="souv-list">${C.scenes.filter(s => G.seen.includes(s.id)).map(s => `<li data-s="${s.id}">🎞 <b>${s.title}</b> <span>${s.time}</span></li>`).join('') || '<p class="empty">…</p>'}</ul>`;
    modal(`<div class="tabs">${tabs.map(([k, l]) => `<button class="tab ${k === tab ? 'on' : ''}" data-t="${k}">${l}</button>`).join('')}</div><div class="tab-body">${body}</div>`, 'carnet');
    $$('#modalBody .tab').forEach(b => b.onclick = () => openCarnet(b.dataset.t));
    $$('#modalBody .word').forEach(b => b.onclick = () => sayWord(b.dataset.k));
    $$('#modalBody .clue-list li').forEach(li => li.onclick = () => speak('CLUE-' + li.dataset.c, C.clues[li.dataset.c].fr, 'ISI'));
    $$('#modalBody .souv-list li').forEach(li => li.onclick = () => replay(li.dataset.s));
    wireDed();
  }
  // a set marked "hideUntilReady" (a bonus that would name the culprit) stays out of the notebook until every set the
  // gathering needs is solved, or the gathering has begun
  function dedShown(d) {
    return !d.hideUntilReady || ['reunion', 'finale', 'end'].includes(G.phase) || C.reunion.requires.every(x => G.solved.includes(x));
  }
  function dedHTML() {
    // Every deduction is open from the start, so the player knows what to look for. An item whose clue is still
    // missing shows a small 🔎: tap it, or 💡, and it says where to look (searchHint); memories (SOUVENIR:) count as found.
    return C.deductions.filter(dedShown).map(d => {
      const solved = G.solved.includes(d.id);
      const st = G.ded[d.id] || {};
      return `<div class="ded ${solved ? 'solved' : ''}" data-d="${d.id}"><div class="ded-title">${d.bonus ? '★ ' : ''}${d.title}${solved ? '<span class="stamp">CORRECT</span>' : ''}</div>
        ${d.items.map(it => {
          const parts = it.text.split('___');
          const v = solved ? it.ans : (st[it.id] || '');
          const missing = !solved && it.hint && !it.hint.startsWith('SOUVENIR:') && !G.clues.includes(it.hint);
          // "veilItems" (case 7 on): a sentence stays hidden until its clue is found, so the notebook never announces evidence
          // (tap its 🔎: the notebook says where to look)
          if (missing && C.meta.veilItems) return `<div class="ded-item todo veiled"><button class="seek" data-c="${it.hint}">🔎 …</button></div>`;
          return `<div class="ded-item${missing ? ' todo' : ''}"><button class="say" data-say="${d.id}|${it.id}">🔊</button> ${parts[0]}<button class="blank ${v ? 'filled' : ''}" data-d="${d.id}" data-i="${it.id}" ${solved ? 'disabled' : ''}>${v || '_____'}</button>${parts[1] || ''}${missing ? ` <button class="seek ded-todo" data-c="${it.hint}">🔎</button>` : ''}</div>`;
        }).join('')}
        ${solved ? '' : `<div class="ded-acts"><button class="act check" data-d="${d.id}">✔ Vérifier</button><button class="act hint" data-d="${d.id}">💡 Indice</button></div>`}</div>`;
    }).join('');
  }
  function wireDed() {
    $$('#modalBody .blank').forEach(b => b.onclick = e => {
      e.stopPropagation();
      const d = C.deductions.find(x => x.id === b.dataset.d), it = d.items.find(x => x.id === b.dataset.i);
      const st = G.ded[d.id] = G.ded[d.id] || {};
      $$('#modalBody .picker').forEach(x => x.remove());
      const pk = document.createElement('div'); pk.className = 'picker';
      it.opts.forEach((opt, oi) => {
        const o = document.createElement('button'); o.className = 'chip' + (st[it.id] === opt ? ' sel' : ''); o.textContent = opt;
        o.onclick = ev => {
          ev.stopPropagation();
          st[it.id] = opt; b.textContent = opt; b.classList.add('filled'); save(); pk.remove();
          speak(`DED-${it.id}-O${oi}`, opt, 'ISI');
        };
        pk.appendChild(o);
      });
      b.closest('.ded-item').appendChild(pk);
    });
    $$('#modalBody .say').forEach(b => b.onclick = () => {
      const [dId, iId] = b.dataset.say.split('|');
      const d = C.deductions.find(x => x.id === dId), it = d.items.find(x => x.id === iId);
      const v = G.solved.includes(dId) ? it.ans : ((G.ded[dId] || {})[iId] || '…');
      // the solved sentence has a recording (DED-<item>); other fillings use the browser voice
      speak(v === it.ans ? 'DED-' + iId : null, it.text.replace('___', v), 'ISI');
    });
    $$('#modalBody .check').forEach(b => b.onclick = () => {
      const d = C.deductions.find(x => x.id === b.dataset.d); const st = G.ded[d.id] || {};
      const errs = d.items.filter(it => st[it.id] !== it.ans).length;
      if (!errs) {
        G.solved.push(d.id); save();
        play(C.ui.correct, 'ISI'); openCarnet('ded');
        const ready = C.reunion.requires.every(x => G.solved.includes(x));
        if (ready && G.phase === 'hub') { setTimeout(() => { toast('⚖️ ' + C.ui.reunionReady.fr, 2600); play(C.ui.reunionReady, 'ISI'); showHub(); }, 900); }
      } else {
        const m = C.ui['errors' + Math.min(errs, 3)];
        const el = b.closest('.ded'); el.classList.remove('shake'); void el.offsetWidth; el.classList.add('shake');
        play(m, 'ISI'); toast('✖ ' + m.fr);
      }
    });
    $$('#modalBody .seek').forEach(b => b.onclick = () => searchHint(b.dataset.c));
    $$('#modalBody .hint').forEach(b => b.onclick = () => {
      const d = C.deductions.find(x => x.id === b.dataset.d); const st = G.ded[d.id] || {};
      const bad = d.items.find(it => st[it.id] !== it.ans) || d.items[0];
      if (bad.hint.startsWith('SOUVENIR:')) { const sid = bad.hint.split(':')[1]; const sc = C.scenes.find(s => s.id === sid); play(C.ui.hintSouvenir, 'ISI'); toast(`💡 ${C.ui.hintSouvenir.fr} 🎞 <b>${sc.title}</b>`, 3200); return; }
      const c = C.clues[bad.hint];
      if (!G.clues.includes(bad.hint)) { searchHint(bad.hint); return; }
      play(C.ui.hint, 'ISI', {}, () => speak('CLUE-' + bad.hint, c.fr, 'ISI')); toast(`💡 ${C.ui.hint.fr} ${c.icon} ${c.fr}`, 4200);
    });
  }

  // ---------------- réunion ----------------
  function startReunion(quiet) {
    closeModal(); hideHub();
    G.phase = 'reunion'; G.R = clone(C.investigation.render); G.R.curtain = 'open'; renderScene(); save();
    Music.scene({ music: CUES.reunion, amb: CUES.reunionAmb || CUES.hubAmb });
    const R = C.reunion;
    const askWho = () => {
      showLine(R.qWho, 'ISI');
      const opts = R.qWho.opts.map(id => optButton({ who: id }, () => {
        if (id === R.qWho.ans) { flash('ok'); askWhere(); }
        else { flash('no'); showLine(R.wrong, 'ISI'); setControls({ next: false, options: opts }); }
      }));
      setControls({ next: false, options: opts });
    };
    const askWhere = () => {
      showLine(R.qWhere, 'ISI');
      const opts = R.qWhere.opts.map((o, i) => optButton(o, () => {
        if (i === R.qWhere.ans) { flash('ok'); askMore(0); }
        else { flash('no'); showLine(R.wrong, 'ISI'); setControls({ next: false, options: opts }); }
      }, `${R.qWhere.id}-O${i}`));
      setControls({ next: false, options: opts });
    };
    // optional extra questions after qWhere ("qMore": [{id, fr, opts, ans}]): an option is a character ID (ans = that ID)
    // or {fr, icon} (ans = its index); with none, the finale starts at once (cases 1–3)
    const askMore = k => {
      const q = (R.qMore || [])[k];
      if (!q) { G.phase = 'finale'; startScene(0, 'finale'); return; }
      showLine(q, 'ISI');
      const opts = q.opts.map((o, i) => {
        const who = typeof o === 'string';
        return optButton(who ? { who: o } : o, () => {
          if (who ? o === q.ans : i === q.ans) { flash('ok'); askMore(k + 1); }
          else { flash('no'); showLine(R.wrong, 'ISI'); setControls({ next: false, options: opts }); }
        }, who ? undefined : `${q.id}-O${i}`);
      });
      setControls({ next: false, options: opts });
    };
    if (quiet) return askWho();
    showLine(R.intro, 'ISI'); setControls({}); next = askWho;
  }

  function theEnd() {
    G.phase = 'end'; save(); mark('solved');
    const B = C.bonus || { id: 'D5', done: '★ Bonus : J. = Jules ✔', todo: '★ Bonus : J. = ? (Carnet → Déductions)' };
    const bonus = G.solved.includes(B.id);
    modal(`<div class="end"><div class="end-stamp">${C.ui.fin.fr}</div>
      <p>🔤 <b>${G.words.length}</b> mots · 📌 <b>${G.clues.length}</b> indices · 🧠 <b>${G.solved.length}</b> déductions</p>
      <p>${bonus ? B.done : B.todo}</p>
      <p class="motto">« ${(C.meta && C.meta.motto) || 'Les mots ne mentent pas.'} »</p>
      <button class="big ready" id="again">↺ Rejouer</button> <a class="big" id="home" href="index.html">🗄 Les dossiers</a></div>`, 'end');
    $('#again').onclick = () => { try { localStorage.removeItem(SAVE_KEY); } catch (e) {} location.reload(); };
    Music.scene({ music: CUES.end, amb: null });
    play(C.ui.fin, 'ISI');
  }

  // ---------------- modal ----------------
  function modal(html, cls = '') { const m = $('#modal'); m.className = 'modal ' + cls; $('#modalBody').innerHTML = html; m.hidden = false; }
  function closeModal() {
    $('#modal').hidden = true; stopListen();
    const t = $('#toast'); if (t.classList.contains('over')) { t.classList.remove('over'); $('#stage').appendChild(t); }  // back on the picture
  }

  // ---------------- scene taps ----------------
  function onSceneClick(e) {
    const o = e.target.closest('[data-o]'), w = e.target.closest('[data-w]'), c = e.target.closest('[data-c]');
    if (G.phase === 'hub' && o) return openCloseup(o.dataset.o);
    if (w) {
      const k = w.dataset.w;
      if (w.dataset.time) { const t = TIME_SAY[G.R.time] || ''; speak(TIME_ID(G.R.time), t, 'ISI'); floatLabel(e, `🕰 ${t}`); addWord(k); return; }
      const word = C.words[k]; if (!word) return;
      addWord(k); sayWord(k); floatLabel(e, `${word.emoji} ${word.fr}`);
      return;
    }
    if (c) {
      const ch = C.characters[c.dataset.c]; speak('TAP-' + c.dataset.c, ch.tap, 'ISI'); floatLabel(e, `${ch.emoji} ${ch.name}`);
      if (G.phase === 'hub') { sel = c.dataset.c in C.investigation.people ? c.dataset.c : sel; showHub(); }
    }
  }

  // ---------------- boot ----------------
  // Phones: the game is played sideways. Starting (or ⛶) goes full screen and turns the picture to landscape where the
  // browser allows it (Android Chrome; iPhone Safari has no full screen, the CSS landscape layout still applies there).
  const PHONE = matchMedia('(hover: none) and (pointer: coarse)').matches && Math.min(screen.width, screen.height) < 600;
  const CAN_FS = PHONE && !!document.documentElement.requestFullscreen;
  function goLandscape() {
    if (!CAN_FS || document.fullscreenElement) return;
    document.documentElement.requestFullscreen({ navigationUI: 'hide' })
      .then(() => screen.orientation && screen.orientation.lock && screen.orientation.lock('landscape').catch(() => {}))
      .catch(() => {});
  }
  function titleScreen() {
    const saved = load();
    modal(`<div class="title">
        <div class="t-series">${C.meta.series}</div>
        <div class="t-case">Affaire n° ${C.meta.case}</div>
        <div class="t-title">${C.meta.title}</div>
        <div class="t-art">${ART.portrait('ISI')}</div>
        <p class="t-ask">Vous êtes…</p>
        <div class="t-gender"><button class="big" data-g="m">👨 Monsieur</button><button class="big" data-g="f">👩 Madame</button></div>
        ${saved && saved.phase !== 'title' && saved.phase !== 'end' ? '<button class="act" id="cont">↻ Continuer la partie</button>' : ''}
        <p class="t-tip">🔊 Son activé · 👆 Touchez tout !</p>
        <a class="t-back" href="index.html">🗄 Les dossiers</a>
      </div>`, 'title-modal');
    Music.scene({ music: CUES.title, amb: null });
    $$('[data-g]').forEach(b => b.onclick = () => { goLandscape(); G = fresh(); G.gender = b.dataset.g; mark('progress'); closeModal(); startScene(0, 'story'); });
    const cont = $('#cont');
    if (cont) cont.onclick = () => { goLandscape(); G =Object.assign(fresh(), saved); closeModal(); renderScene(); resume(); };
  }

  // Keyboard: Space/Enter/→ next · R repeat · P pardon · 1–4 choose · C carnet · Esc close
  function onKey(e) {
    if (e.target.closest('select, input, textarea') || e.metaKey || e.ctrlKey || e.altKey) return;
    const modalOpen = !$('#modal').hidden;
    if (e.key === 'Escape') { if (modalOpen && !$('#modal').classList.contains('title-modal')) closeModal(); return; }
    if (modalOpen) return;
    const k = e.key.toLowerCase();
    if (k === ' ' || k === 'enter' || k === 'arrowright') { e.preventDefault(); onNext(); }
    else if (k === 'r') $('#replay').click();
    else if (k === 'p') $('#pardon').click();
    else if (k === 'c') openCarnet();
    else if (/^[1-9]$/.test(k)) { const b = $$('#opts .opt')[+k - 1]; if (b && !$('#opts').hidden) b.click(); }
  }

  function boot() {
    load();
    TTS.init();
    $('#scene').addEventListener('click', onSceneClick);
    $('#next').onclick = onNext;
    $('#replay').onclick = () => current && play(current.line, current.who);
    $('#pardon').onclick = () => {
      if (!current) return;
      const l = current.line;
      if (l.simple) { $('#fr').innerHTML = frHTML(tpl(l.simple), l.id); play(l, current.who, { text: l.simple, simple: true, slow: true }); }
      else play(l, current.who, { slow: true });
    };
    $('#carnetBtn').onclick = () => openCarnet();
    $('#fsBtn').hidden = !CAN_FS;
    $('#fsBtn').onclick = () => document.fullscreenElement ? document.exitFullscreen().catch(() => {}) : goLandscape();
    $('#closeModal').onclick = () => { if (!$('#modal').classList.contains('title-modal')) closeModal(); };
    $('#slowBtn').onclick = () => { settings.slow = !settings.slow; $('#slowBtn').classList.toggle('on', settings.slow); save(); };
    $('#enBtn').onclick = () => { settings.en = !settings.en; $('#enBtn').classList.toggle('on', settings.en); if (!settings.en) clearGloss(); save(); };
    $('#voiceSel').onchange = e => { settings.voiceName = e.target.value || null; save(); };
    $('#clock').onclick = () => G.R && speak(TIME_ID(G.R.time), TIME_SAY[G.R.time] || '', 'ISI');
    $('#musicBtn').onclick = () => { settings.music = settings.music === false; $('#musicBtn').classList.toggle('on', settings.music); Music.refresh(); save(); };
    $('#musicBtn').classList.toggle('on', settings.music !== false);
    $('#fr').addEventListener('click', onLineWordTap);
    document.addEventListener('keydown', onKey);
    document.addEventListener('click', e => { if (!e.target.closest('.picker, .blank')) $$('.picker').forEach(x => x.remove()); });
    $('#slowBtn').classList.toggle('on', settings.slow); $('#enBtn').classList.toggle('on', settings.en);
    G.R = clone(C.scenes[0].render); G.R.time = C.scenes[0].time; renderScene();
    titleScreen();
  }
  window.addEventListener('DOMContentLoaded', boot);
  window.__G = () => G; // for tests
})();
