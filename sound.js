// Dead Ground sound: effects, recorded voices and background, each with its own switch and volume.
(function () {
  const LINES = {
    Vashenko: {
      took: ["You left the door open at {r}. I walked through it.", "Weakness is an invitation, General. You keep sending them.", "I take what people cannot hold. Today that was {r}."],
      held: ["You came at {r} with that? I almost felt sorry for you.", "Try again when you have learned to count.", "My door is closed, General. Find a weaker one, as I do."],
      lost: ["Fine. Keep {r}. There is always something softer.", "You are stronger than you look. Perhaps we should talk.", "Enjoy today, General. I am patient when I have to be."] },
    Adeyemi: {
      took: ["Patience wins, General. {r} is mine.", "I told you I measure in seasons. {r} was only a matter of time.", "You cannot hold ground you cannot fuel."],
      held: ["{r} stays where it belongs. Go home and count your drums.", "You burned a week of fuel to learn what I already knew.", "Patience, General. I have more fuel than you have time."],
      lost: ["A setback. I measure in seasons, not days.", "Enjoy {r} while the trucks still run on my diesel.", "Keep your little victory. I still hold the fuel."] },
    Kaur: {
      took: ["This is what the largest army on the board looks like from below.", "{r} is mine. Add it to the list.", "Stay small, General. It suits you."],
      held: ["I do not negotiate with people I am beating. That is you.", "You threw men at {r}. I barely noticed.", "Come back when you have an army."],
      lost: ["A scratch. I hold more ground than you can count.", "Write {r} down. It will not happen twice.", "You have made an enemy. I had none to spare until now."] },
    Lindqvist: {
      took: ["Nothing personal. My factories need the ground.", "I needed {r} for the plants. My offer of terms still stands.", "I would rather trade with you than bury your men. Think on it."],
      held: ["{r} holds. My offer of terms still stands.", "Thin borders are not weak ones, General.", "Talk to me before Kaur finds us both."],
      lost: ["I cannot hold every border. You knew that.", "You found the thin line at {r}. Now talk to me before Kaur finds us both.", "The plants keep running. I will rebuild."] },
    Moreau: {
      took: ["In and out before you finished your coffee. {r} is mine.", "You guard the front door, General. I came in the back at {r}.", "Speed is the only armour I need."],
      held: ["You were slow at {r}. You are always slow.", "I saw you coming three days off. So did {r}.", "Next time bring something that can keep up."],
      lost: ["Lucky. I will be gone before you can find me again.", "Take {r}. I travel light.", "You hit hard. I hit first, usually. Remember that."] },
    Ishikawa: {
      took: ["{r} was a business decision. Nothing more.", "The tide turned, General. {r} turned with it.", "Every port has a price. {r} paid mine."],
      held: ["{r} has a harbour and a long memory.", "You cannot blockade what you cannot reach.", "I will still trade with you. At a higher rate."],
      lost: ["The sea gives, the sea takes. Keep {r} for now.", "A poor trade on my part. I will not repeat it.", "Perhaps we should talk terms. I always do eventually."] },
    Brandt: {
      took: ["You built your walls too thin at {r}. I build mine thick.", "{r} is behind my line now. Come and see how long it holds.", "I waited. You blinked. {r} is mine."],
      held: ["{r} held. My walls usually do.", "You hit a wall at {r}. That is what walls are for.", "Bring a bigger army next time. Or a smaller ego."],
      lost: ["You got through at {r}. Enjoy it. I am already digging the next line.", "A breach, not a defeat. I have been here before.", "Take {r}. You will spend the season holding it."] },
    Okafor: {
      took: ["{r} was a bargain. Thank you for the discount.", "I made you an offer for {r}. You should have taken it.", "Every border has a price. Yours was cheap."],
      held: ["{r} is not for sale at that price.", "You paid a lot to learn {r} is mine.", "Come back with a better offer."],
      lost: ["A bad trade on my part. I will make it back.", "Keep {r}. I know what it cost you.", "Markets go down. Markets come back up."] } };
  const BASE = '/sound/';
  const KEY = 'deadground.sound';
  const DEFAULTS = { fxOn:true, fx:7, voiceOn:true, voice:8, bgOn:false, bg:4 };
  const ORDER_SOUND = { assault:'assault', raid:'raid', airstrike:'air_campaign', siege:'siege', helo:'helicopter', missile:'missile' };
  // What the officer calls back when an order goes through: units, buildings and fuel.
  const ORDERED = ['inf','gren','snip','sf','off','apc','tank','drone','heli','fjet','bomb','msl',
    'barracks','hangar','motorpool','hq','depot','synth','radio','flak','silo','fuel'];
  const WON = l => l.cat === 'battle' && !FAILED(l) && !/^Prisoner taken/.test(l.text);
  const FAILED = l => l.cat === 'battle' && /( failed\.| came up short)/.test(l.text);
  const LOST_TEAM = l => l.cat === 'expedition' && /team did not come back/.test(l.text);
  const EMPTY = l => l.cat === 'expedition' && /nothing worth carrying out|was stripped before the team/.test(l.text) && !LOST_TEAM(l);
  const FOUND = l => l.cat === 'expedition' && !LOST_TEAM(l) && !EMPTY(l);
  // Most serious first. The third item is the effect that goes with it, if any.
  const EVENTS = [
    ['season_over', l => l.cat === 'season' && /^Season closed/.test(l.text), null],
    ['lost_ground', l => / from you\./.test(l.text), 'attacked'],
    ['region_dead', l => /You have lost it\./.test(l.text), 'loss'],
    ['officer_taken', l => /lifted one of your officers/.test(l.text), 'attacked'],
    ['treasury_empty', l => /^Treasury empty/.test(l.text), 'loss'],
    ['contamination', l => /which is yours/.test(l.text), 'loss'],
    ['held', l => l.cat === 'attacked' && !/^Your network on|broke your pact|lifted one of/.test(l.text), 'attacked'],
    ['attack_failed', FAILED, 'loss'],
    ['expedition_lost', LOST_TEAM, null],
    ['took_ground', l => l.cat === 'battle' && /succeeded\. Region taken/.test(l.text), 'win'],
    ['strike_done', l => l.cat === 'battle', 'win'],
    ['halfway', l => /^Halfway point\./.test(l.text), null],
    ['expedition_back', l => l.cat === 'expedition', null],
    ['units_ready', l => l.cat === 'ready', null]
  ];
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const plain = s => s.replace(/[\u2018\u2019]/g, '\'').trim();
  const MATCH = {};
  Object.keys(LINES).forEach(g => { MATCH[g] = [];
    ['took','held','lost'].forEach(k => LINES[g][k].forEach((t, i) =>
      MATCH[g].push([new RegExp('^' + plain(t).split('{r}').map(esc).join('.{2,40}') + '$'), g.toLowerCase() + '_' + k + (i + 1)]))); });

  // What the generals say about each other when we listen in. The names and regions stay in the written line.
  const OVERHEARD = [[/^(.+) is mine now\. Do not send boys after it\.$/, 'mine'], [/^Tell (.+) to stop wasting shells on (.+)\.$/, 'shells'],
    [/^(.+) hit us at (.+) and bounced\. Log it and move on\.$/, 'bounced'], [/^You will need more than that for (.+)\.$/, 'more']];

  // Overheard messages are put together from pieces in the general's own voice, so the names and regions are spoken.
  // A general who has no pieces yet falls back to the plain recording of the line.
  const PIECED = ['Brandt','Moreau','Okafor','Ishikawa','Lindqvist'], PLACES = {"Northern Reach":"northern_reach","The Ashlands":"ashlands","Gulf Corridor":"gulf_corridor","Andine Shelf":"andine_shelf","Verdant Basin":"verdant_basin","Southern Cone":"southern_cone","Atlantic Rim":"atlantic_rim","Iron Marches":"iron_marches","Boreal Watch":"boreal_watch","Tessarine Plain":"tessarine_plain","The Meridian":"the_meridian","Siberian Waste":"siberian_waste","Anatolian Gate":"anatolian_gate","Sand Sea Dominion":"sand_sea","Maghreb Line":"maghreb_line","Sahel Dust Belt":"sahel_dust","Equatorial Green":"equatorial_green","Cape Reserve":"cape_reserve","Steppe Khanate":"steppe_khanate","Han Basin":"han_basin","Indus Delta":"indus_delta","Monsoon Archipelago":"monsoon_arch","Pacific Marches":"pacific_marches","Southern Continent":"southern_continent"};
  function pieced(who, kind, line, to) {
    const m = OVERHEARD.find(o => o[1] === kind)[0].exec(line), n = x => LINES[x] ? 'n_' + x.toLowerCase() : null, r = x => PLACES[x] ? 'r_' + PLACES[x] : null;
    const say = kind === 'mine' ? [r(m[1]), 'c_mine'] : kind === 'shells' ? ['c_tell', n(m[1]), 'c_shells', r(m[2])] : kind === 'bounced' ? [n(m[1]), 'c_hit', r(m[2]), 'c_bounced'] : ['c_more', r(m[1])];
    if (to) say.unshift(n(to), '_');
    return PIECED.indexOf(who) >= 0 && say.every(Boolean) ? 'over:' + who.toLowerCase() + '|' + say.join('|') : null;
  }

  let ac = null, out = {}, cache = {}, voice = null, voiceRun = 0, bgNodes = null, waiting = null, listeners = [];
  let prefs = Object.assign({}, DEFAULTS);
  try { Object.assign(prefs, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) {}

  const gainOf = v => Math.pow(Math.max(0, Math.min(10, v)) / 10, 1.6);
  function ctx() {
    if (ac) return ac;
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return null;
    try { ac = new AC(); } catch (e) { return null; }
    ['fx','voice','bg'].forEach(k => { out[k] = ac.createGain(); out[k].connect(ac.destination); });
    levels();
    return ac;
  }
  function levels() {
    if (!ac) return;
    const t = ac.currentTime, duck = voice ? 0.35 : 1;
    out.fx.gain.setTargetAtTime(prefs.fxOn ? gainOf(prefs.fx) : 0, t, 0.03);
    out.voice.gain.setTargetAtTime(prefs.voiceOn ? gainOf(prefs.voice) : 0, t, 0.03);
    out.bg.gain.setTargetAtTime(prefs.bgOn ? gainOf(prefs.bg) * duck : 0, t, 0.25);
  }
  function edges(b) {   // where the sound really starts and stops
    const x = b.getChannelData(0); let i = 0, j = x.length - 1;
    while (i < j && Math.abs(x[i]) < 0.01) i++; while (j > i && Math.abs(x[j]) < 0.01) j--;
    const pad = Math.round(b.sampleRate * 0.012); return [Math.max(0, i - pad), Math.min(x.length, j + pad)];
  }
  // One radio message out of its pieces: a click, the words over steady low static, a click.
  function assemble(name) {
    const p = name.slice(5).split('|'), who = p.shift();
    return Promise.all([load('over_bed'), load('over_click'), ...p.map(k => k === '_' ? null : load(who + '_' + k))]).then(([bed, click, ...words]) => {
      const sr = bed.sampleRate, spot = []; let at = click.length + Math.round(sr * 0.2);
      words.forEach(b => { if (!b) { at += Math.round(sr * 0.3); return; } const e = edges(b); spot.push([b, e, at]); at += e[1] - e[0] + Math.round(sr * 0.07); });
      const stop = at + Math.round(sr * 0.2), o = ac.createBuffer(1, stop + click.length, sr), y = o.getChannelData(0), n = bed.getChannelData(0), c = click.getChannelData(0);
      for (let i = click.length; i < stop; i++) y[i] = n[i % n.length];
      spot.forEach(([b, e, t]) => { const x = b.getChannelData(0); for (let i = e[0]; i < e[1]; i++) y[t + i - e[0]] += x[i]; });
      for (let i = 0; i < c.length; i++) { y[i] = c[i]; y[stop + i] = c[i]; }
      return o;
    });
  }
  function load(name) {
    if (/^over:/.test(name)) return cache[name] || (cache[name] = assemble(name).catch(e => { delete cache[name]; throw e; }));
    if (!cache[name]) cache[name] = fetch(BASE + name + '.mp3').then(r => { if (!r.ok) throw new Error('missing ' + name); return r.arrayBuffer(); })
      .then(b => new Promise((ok, no) => ctx().decodeAudioData(b, ok, no)))
      .catch(e => { delete cache[name]; throw e; });
    return cache[name];
  }
  function start(buf, group, at, dur) {
    const s = ac.createBufferSource(); s.buffer = buf; s.connect(out[group]);
    s.start(at || 0); if (dur) s.stop((at || ac.currentTime) + dur);
    return s;
  }
  const log = what => { try { if (window.DG_SOUND_LOG) window.DG_SOUND_LOG.push(what); } catch (e) {} };
  function changed() { listeners.forEach(f => { try { f(); } catch (e) {} }); }

  // Browsers hold sound back until the player presses something.
  function wake() {
    const c = ctx(); if (!c) return;
    const go = () => { if (waiting) { const w = waiting; waiting = null; if (Date.now() - w.at < 120000) callOut(w.steps, true); } background(); };
    if (c.state === 'running') go(); else c.resume().then(go).catch(() => {});
  }
  let playing = null;
  function fx(name) {
    if (!name || !prefs.fxOn) return;
    const c = ctx(); if (!c) return;
    if (c.state !== 'running') { waiting = { steps:[['fx', name]], at:Date.now() }; return; }
    load(name).then(b => {
      if (playing) { try { playing.stop(); } catch (e) {} }
      playing = start(b, 'fx', 0, /^geiger/.test(name) ? 4 : 0); log(name);
    }).catch(() => {});
  }
  function stopVoice() {
    voiceRun++;
    if (voice) { voice.src.forEach(s => { try { s.stop(); } catch (e) {} }); }
    const was = voice; voice = null; levels(); if (was) { changed(); setTimeout(nextCall, 0); }
  }
  // Plays one or more clips in a row: a name is a voice recording, 'fx:name' is a sound effect. Pressing the same button again stops it.
  // spare: a recording to use if the first can't be put together.
  function speak(id, names, spare) {
    if (voice && voice.id === id) { stopVoice(); return; }
    stopVoice(); stopCall(); queue = []; waiting = null;
    const c = ctx(); if (!c) return;
    names = names.filter(n => prefs.fxOn || !/^fx:/.test(n));
    const run = voiceRun;
    // Hold the floor from the moment it is asked for, so nothing else starts while the recordings load.
    voice = { id, src:[] }; levels(); changed();
    if (playing) { try { playing.stop(); } catch (e) {} playing = null; }
    Promise.all([c.resume(), ...names.map(n => /^fx:/.test(n) ? load(n.slice(3)).catch(() => null) : load(n).catch(e => { if (!spare) throw e; return load(spare); }))]).then(r => {
      if (run !== voiceRun) return;
      let at = c.currentTime + 0.05; const src = [];
      r.slice(1).forEach((b, i) => { if (!b) return; const isFx = /^fx:/.test(names[i]); src.push(start(b, isFx ? 'fx' : 'voice', at)); at += b.duration + (isFx ? 0.1 : 0.25); });
      voice = { id, src }; log(names.join('+')); levels(); changed();
      src[src.length - 1].onended = () => { if (run === voiceRun) { voice = null; levels(); changed(); nextCall(); } };
    }).catch(() => { if (run === voiceRun) stopVoice(); });
  }
  // Call-outs: the officer and the effects one after another, never on top of each other.
  // An order speaks right away. News waits for whatever is being said to finish.
  let queue = [], call = null;
  function stopCall() {
    if (call) { const c = call; call = null; clearTimeout(c.timer); if (c.cue) c.cue(); c.src.forEach(s => { s.onended = null; try { s.stop(); } catch (e) {} }); }
  }
  // cue: called when the last step starts, so the page can hold a result back until the officer says it.
  function callOut(steps, wait, cue) {
    steps = steps.filter(x => x[1] && (x[0] === 'fx' ? prefs.fxOn : prefs.voiceOn));
    if (!steps.length) return;
    const c = ctx(); if (!c) return;
    if (c.state !== 'running') { waiting = { steps, at:Date.now() }; return; }
    if (!wait) { stopVoice(); if (call && call.order) stopCall(); queue.unshift({ steps, order:true, cue, cueAt:Math.min(1, steps.length - 1) }); if (call) { if (!call.cue) queue.push({ steps:call.steps, order:false }); stopCall(); } }
    else queue.push({ steps, order:false });
    nextCall();
  }
  function nextCall() {
    if (call || voice || !queue.length) return;
    const q = queue.shift(), mine = call = { steps:q.steps, order:q.order, cue:q.cue, src:[] };
    const done = () => { if (call === mine) { if (mine.cue) mine.cue(); call = null; nextCall(); } };
    Promise.all(q.steps.map(x => load(x[1]).catch(() => null))).then(bufs => {
      if (call !== mine) return;
      if (playing) { try { playing.stop(); } catch (e) {} playing = null; }
      let at = ac.currentTime + 0.03;
      bufs.forEach((b, i) => { if (b) { const len = /^geiger/.test(q.steps[i][1]) ? Math.min(4, b.duration) : 0; mine.src.push(start(b, q.steps[i][0], at, len)); if (mine.cue && i === q.cueAt) mine.timer = setTimeout(mine.cue, (at - ac.currentTime) * 1000); at += (len || b.duration) + (q.steps[i][2] || 0.1); } });
      if (!mine.src.length) return done();
      log(q.steps.map(x => x[1]).join('>'));
      mine.src[mine.src.length - 1].onended = done;
    });
  }
  // Fold the end of the loop over its start so it never clicks or gaps.
  function seamless(b) {
    const f = Math.floor(b.sampleRate * 1.5), n = b.length - f, o = ac.createBuffer(b.numberOfChannels, n, b.sampleRate);
    for (let ch = 0; ch < b.numberOfChannels; ch++) {
      const x = b.getChannelData(ch), y = o.getChannelData(ch);
      for (let i = 0; i < n; i++) y[i] = x[i];
      for (let i = 0; i < f; i++) { const a = i / f * Math.PI / 2; y[i] = x[i] * Math.sin(a) + x[n + i] * Math.cos(a); }
    }
    return o;
  }
  function background() {
    if (!prefs.bgOn || document.hidden) { if (bgNodes) { bgNodes.forEach(s => { try { s.stop(ac.currentTime + 0.8); } catch (e) {} }); bgNodes = null; } levels(); return; }
    if (bgNodes || !ctx() || ac.state !== 'running') return;
    bgNodes = [];
    const mine = bgNodes;
    [['wind', 2.2], ['radio', 2.2]].forEach(([n, g]) => load(n).then(b => {
      if (bgNodes !== mine) return;
      const s = ac.createBufferSource(), v = ac.createGain(); v.gain.value = g;
      s.buffer = seamless(b); s.loop = true; s.connect(v); v.connect(out.bg); s.start(); mine.push(s); log('loop ' + n);
    }).catch(() => {}));
    levels();
  }
  document.addEventListener('visibilitychange', background);
  ['keydown','pointerdown','click','touchend'].forEach(e => document.addEventListener(e, wake, true));

  function worst(items) {
    const hit = [];
    EVENTS.forEach(e => { if (items.some(l => e[1](l))) hit.push(e); });
    return hit;
  }
  window.DGSound = {
    prefs: () => Object.assign({}, prefs),
    set(k, v) {
      prefs[k] = v; try { localStorage.setItem(KEY, JSON.stringify(prefs)); } catch (e) {}
      if (k === 'voiceOn' && !v) { stopVoice(); stopCall(); }
      levels(); background(); changed();
      if (k === 'fx' || (k === 'fxOn' && v)) fx('message');
      if (k === 'voice' || (k === 'voiceOn' && v)) { stopVoice(); speak('sample', ['officer_strike_done']); }
    },
    onChange(f) { listeners.push(f); return () => { listeners = listeners.filter(x => x !== f); }; },
    speaking: id => !!voice && voice.id === id,
    // Attack committed: the officer gives the word, then the guns.
    order: mission => callOut([['voice', 'officer_commence'], ['fx', ORDER_SOUND[mission]]]),
    ordered: key => { if (ORDERED.indexOf(key) >= 0) callOut([['voice', 'ordered_' + key]]); },
    message: () => fx('message'),
    geigerLevel: tier => tier >= 2 ? 'high' : tier === 1 ? 'medium' : 'low',
    geiger: level => fx('geiger_' + level),
    expedition: level => callOut([['voice', 'officer_expedition_start'], ['fx', 'geiger_' + level]]),
    // Covert work, prisoners, demolition, cleanup and pacts: the start line, a breath, then how it went. Resolves when the result is being spoken.
    mission(op, status) {
      const covert = ['sabotage','disrupt','rescue','kidnap'].indexOf(op) >= 0, line = (k, gap) => ['voice', 'intel_' + op + '_' + k, gap];
      let steps;
      if (covert) {
        const won = / succeeded\./.test(status);
        if (!won && !/ was compromised\./.test(status)) return Promise.resolve();
        steps = [line('start', 1.4), line(won ? 'won' : 'lost', 0.3)];
        if (!won) steps.push(['voice', /did not come back/.test(status) ? 'intel_team_lost' : 'intel_team_out']);
      } else if (op === 'invite') {
        // A real player answers later, and signing an offer already made to you needs no opening line.
        steps = /^Offer sent/.test(status) ? [line('sent')] : /^Pact signed/.test(status) ? [line('won')]
          : / has signed\./.test(status) ? [line('start', 1.4), line('won')] : / declined\./.test(status) ? [line('start', 1.4), line('lost')] : null;
        if (!steps) return Promise.resolve();
      } else steps = [line('start', 1.4), line('won')];
      if (!prefs.voiceOn || !ctx() || ac.state !== 'running') { callOut(steps); return Promise.resolve(); }
      return new Promise(go => { const t = setTimeout(go, 8000); callOut(steps, false, () => { clearTimeout(t); go(); }); });
    },
    // How your own attacks and expeditions went, as officer lines. The briefing uses these too.
    results(items) {
      const war = [], teams = [];
      if (items.some(WON)) war.push('officer_victory');
      if (items.some(FAILED)) war.push('officer_failed');
      if (items.some(LOST_TEAM)) teams.push('officer_expedition_lost');
      if (items.some(EMPTY)) teams.push('officer_expedition_empty');
      if (items.some(FOUND)) teams.push('officer_expedition_found');
      return { war, teams };
    },
    // One effect for a batch of news, the most serious thing in it, then the officer on how your own attacks and expeditions went.
    // When the page has just been opened the officer keeps quiet: his briefing covers all of it.
    news(items, opening) {
      const h = worst(items).find(e => e[2]), steps = [], r = this.results(items);
      if (h) steps.push(['fx', h[2]]);
      if (!opening) r.war.concat(r.teams).forEach(n => steps.push(['voice', n]));
      callOut(steps, true);
    },
    // The recording for a general's line, or null if there isn't one.
    lineFor(general, text) {
      const m = MATCH[general]; if (!m) return null;
      const t = plain(text), hit = m.find(x => x[0].test(t));
      return hit ? hit[1] : null;
    },
    radioIn(text) {
      const t = text || '';
      let m = /^Radio, Gen\. ([A-Za-z]+): [\u201c"](.*)[\u201d"]$/.exec(t);
      if (m) { const clip = this.lineFor(m[1], m[2]); return clip ? { general:m[1], clip } : null; }
      m = /^Overheard(?: on an open channel)?, Gen\. ([A-Za-z]+)(?: to Gen\. (.+?)|[\u2019']s staff net)?: [\u201c"](.*)[\u201d"]$/.exec(t);
      if (m) { const hit = LINES[m[1]] && OVERHEARD.find(o => o[0].test(m[3])), plainClip = hit && m[1].toLowerCase() + '_over_' + hit[1]; return hit ? { general:m[1], clip:pieced(m[1], hit[1], m[3], m[2]) || plainClip, spare:plainClip } : null; }
      m = /^Overheard, Gen\. (.+?[\u2019']s (engineers|salvage team)): [\u201c"](?:Coming out of )?(.+?) (?:is scrubbed|heavy)\./.exec(t);
      if (!m) return null;
      const eng = m[2] === 'engineers', r = PLACES[m[3]], spare = eng ? 'crew_engineers' : 'crew_salvage';
      return { general:m[1], clip: r ? 'over:crew|' + (eng ? 'r_' + r + '|c_scrubbed' : 'c_coming|r_' + r + '|c_heavy') : spare, spare };
    },
    speak
  };
})();
