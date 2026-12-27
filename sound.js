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
  // Older recordings that came out too loud or too quiet, evened out when they play.
  const GAIN = {"assault":0.85,"raid":0.76,"air_campaign":0.95,"siege":1.12,"helicopter":1.14,"win":0.84,"attacked":0.92,"message":0.79,"brief_dead":0.91,"brief_lost":1.13,"brief_quiet":0.9,"intel_invite_lost":1.13,"officer_attack_failed":1.09,"officer_expedition_back":0.91,"officer_failed":1.13,"officer_season_over":1.11,"officer_victory":0.9,"ordered_apc":0.9,"ordered_barracks":0.89,"ordered_bomb":0.83,"ordered_depot":0.9,"ordered_drone":0.89,"ordered_fjet":0.91,"ordered_flak":0.92,"ordered_fuel":0.89,"ordered_gren":0.9,"ordered_hq":0.9,"ordered_motorpool":0.9,"ordered_msl":0.89,"ordered_off":0.9,"ordered_sf":0.9,"ordered_snip":0.92,"ordered_tank":0.92,"region_ashlands":1.12,"region_boreal_watch":0.92,"region_northern_reach":0.89,"region_verdant_basin":0.91,"adeyemi_held3":1.14,"adeyemi_lost2":1.16,"adeyemi_lost3":1.2,"adeyemi_over_more":1.16,"adeyemi_over_shells":1.14,"adeyemi_took3":1.33,"brandt_lost2":0.86,"brandt_took3":0.85,"crew_salvage":1.13,"ishikawa_lost1":0.65,"ishikawa_took1":0.83,"ishikawa_took3":0.82,"kaur_held3":1.18,"kaur_over_bounced":0.89,"kaur_over_more":1.15,"kaur_took2":1.26,"kaur_took3":0.89,"lindqvist_held3":1.22,"lindqvist_over_mine":1.16,"lindqvist_over_more":1.16,"lindqvist_over_shells":1.4,"moreau_held1":1.13,"moreau_lost2":1.31,"moreau_over_mine":1.14,"moreau_over_more":1.19,"moreau_over_shells":1.21,"moreau_took2":1.36,"moreau_took3":1.23,"okafor_held3":1.17,"okafor_lost1":1.12,"okafor_over_more":1.17,"okafor_over_shells":1.25,"vashenko_held1":1.13,"vashenko_held2":1.26,"vashenko_lost2":1.35,"vashenko_over_mine":1.23,"vashenko_over_more":1.13,"vashenko_over_shells":1.23};
  // What the officer calls back when an order goes through: units, buildings and fuel.
  const ORDERED = ['inf','gren','snip','sf','off','apc','tank','drone','heli','fjet','bomb','msl',
    'barracks','hangar','motorpool','hq','depot','synth','radio','flak','silo','fuel'];
  // Mines are news of their own. Running into them, or a clearing team coming home, is not a victory.
  const MINED = l => /^Your force ran into a minefield/.test(l.text), SWEPT = l => l.cat === 'battle' && /^Your mine clearing team is back/.test(l.text);
  const WON = l => l.cat === 'battle' && !FAILED(l) && !MINED(l) && !SWEPT(l) && !/^Prisoner taken/.test(l.text);
  const COMING = l => /^Your network on .+ reports a force moving on /.test(l.text), RAIDERS = l => l.cat === 'attacked' && /^(Saboteurs hit|Your signals were jammed|Special forces broke out)/.test(l.text);
  const OUR_MINES = l => l.cat === 'attacked' && /^Your mines at .+ went off under /.test(l.text), TRADED = l => l.cat === 'trade' && / (took your trade|said yes and sent you|sent you) ?/.test(l.text);
  const JILTED = l => / broke your pact\. Every general/.test(l.text), PACT = l => / accepted your pact\./.test(l.text);
  const FAILED = l => l.cat === 'battle' && /( failed\.| came up short)/.test(l.text);
  const LOST_TEAM = l => l.cat === 'expedition' && /team did not come back/.test(l.text);
  const EMPTY = l => l.cat === 'expedition' && /nothing worth carrying out|was stripped before the team/.test(l.text) && !LOST_TEAM(l);
  const FOUND = l => l.cat === 'expedition' && !LOST_TEAM(l) && !EMPTY(l);
  // Most serious first. The third item is the effect that goes with it, if any.
  const EVENTS = [
    ['season_over', l => l.cat === 'season' && /^Season closed/.test(l.text), 'season_end'],
    ['lost_ground', l => / from you\./.test(l.text), 'attacked'],
    ['incoming', COMING, 'warning'],
    ['region_dead', l => /You have lost it\./.test(l.text), 'loss'],
    ['officer_taken', l => /(lifted|kidnapped) one of your officers/.test(l.text), 'attacked'],
    ['pact_broken', JILTED, 'pact_broken'],
    ['raiders', RAIDERS, 'sabotage'],
    ['treasury_empty', l => /^Treasury empty/.test(l.text), 'loss'],
    ['contamination', l => /which is yours/.test(l.text), 'gas_alarm'],
    ['held', l => l.cat === 'attacked' && !OUR_MINES(l) && !/^Your (network on|people caught)|broke your pact|(lifted|kidnapped) one of|^The officer /.test(l.text), 'attacked'],
    ['our_mines', OUR_MINES, 'minefield'],
    ['attack_failed', FAILED, 'loss'],
    ['mined', MINED, 'minefield'],
    ['expedition_lost', LOST_TEAM, null],
    ['took_ground', l => l.cat === 'battle' && /succeeded\. Region taken/.test(l.text), 'win'],
    ['strike_done', WON, 'win'],
    ['caught', l => /^Your people caught an enemy special forces/.test(l.text), 'caught'],
    ['swept', SWEPT, 'sweep'],
    ['pact', PACT, 'pact'],
    ['trade', TRADED, 'trade'],
    ['halfway', l => /^Halfway point\./.test(l.text), null],
    ['arrival', l => l.cat === 'arrival', 'arrival'],
    ['expedition_back', l => l.cat === 'expedition', null],
    ['mines_laid', l => /^Mine package laid/.test(l.text), 'minelay'],
    ['units_ready', l => l.cat === 'ready' && / entered service\./.test(l.text) && !/Barracks|Hangar|Motor pool|Headquarters|Depot|Synth|Radio|Flak|Silo|plant|battery/i.test(l.text), 'units_ready']
  ];
  // The clip for each kind of news.
  const NEWS_CLIP = { season_over:'season_end', lost_ground:'lost_ground', region_dead:'region_dead', pact_broken:'pact_broken', our_mines:'minefield', attack_failed:'defeat', mined:'minefield',
    expedition_lost:'exped_lost', took_ground:'victory', strike_done:'victory', pact:'pact' };
  function pictures(items) {
    const out = worst(items).map(e => e[0] === 'expedition_back' ? (items.some(FOUND) ? 'exped_found' : null) : NEWS_CLIP[e[0]]).filter(Boolean);
    return out.filter((x, i) => out.indexOf(x) === i);
  }
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const plain = s => s.replace(/[\u2018\u2019]/g, '\'').trim();
  // What an AI general writes to you. {p} is you, spoken as General.
  const TAUNTS = ['I can see your border from my headquarters, General {p}. It looks thin from here.','Your garrison at {r} is sleeping. I would wake it up if I were you.','Every season someone thinks they are the one who lasts. Every season they are wrong.','Count your men tonight, {p}. Count them again in the morning.','I have nothing against you. I just need {r} more than you do.','The wind is turning, General. Ask yourself which way your ground is facing.'];
  const OWN = {
    Vashenko:['You look tired, {p}. Tired generals leave doors open.','I could use {r}. I will be polite about it, at first.'],
    Adeyemi:['How much fuel did that last attack cost you, {p}? I know exactly how much I have.','I measure in seasons. You measure in afternoons.'],
    Kaur:['Stay small, {p}. It suits you.','I have more men on leave than you have under arms.'],
    Lindqvist:['My offer of terms is open, {p}. It will not stay open forever.','I would rather trade with you than bury your men.'],
    Moreau:['You will not see me coming, {p}. Nobody does.','Lock {r} at night. I am only saying.'],
    Ishikawa:['Every port has a price, {p}. So does {r}.','I trade with everyone. Even you, if you ask nicely.'],
    Brandt:['My walls are thicker than your patience, {p}.','Come and try {r} on my side of the line. I have been waiting.'],
    Okafor:['Everything is for sale, {p}. Including your borders.','I bought low and I will sell {r} high. Make me an offer.'] };
  // A few ways of saying the same thing, so the officer does not repeat himself.
  const VARY = { officer_victory:3, officer_failed:3, officer_held:2 }, lastSaid = {};
  function vary(n) {
    const c = VARY[n]; if (!c) return n;
    let i; do i = 1 + Math.floor(Math.random() * c); while (i === lastSaid[n]);
    lastSaid[n] = i; return i > 1 ? n + i : n;
  }
  const MATCH = {};
  Object.keys(LINES).forEach(g => { MATCH[g] = [];
    const add = (t, piece, whole) => MATCH[g].push({ re:new RegExp('^' + plain(t).split('{r}').map(x => x.split('{p}').map(esc).join('.{1,40}')).join('(.{2,40})') + '$'),
      parts:t.split('{r}').map((x, i, all) => /\w/.test(x) ? piece + (all.length > 1 || !whole ? 'ab'[i] : '') : null), region:t.indexOf('{r}') >= 0, whole });
    ['took','held','lost'].forEach(k => LINES[g][k].forEach((t, i) => add(t, k + (i + 1), g.toLowerCase() + '_' + k + (i + 1))));
    TAUNTS.concat(OWN[g] || []).forEach((t, i) => add(t, 't' + (i + 1), null)); });
  const SPARE = {};   // the plain recording to fall back on when a line can't be put together

  // What the generals say about each other when we listen in. The names and regions stay in the written line.
  const OVERHEARD = [[/^(.+) is mine now\. Do not send boys after it\.$/, 'mine'], [/^Tell (.+) to stop wasting shells on (.+)\.$/, 'shells'],
    [/^(.+) hit us at (.+) and bounced\. Log it and move on\.$/, 'bounced'], [/^You will need more than that for (.+)\.$/, 'more']];

  // Overheard messages are put together from pieces in the general's own voice, so the names and regions are spoken.
  // If a piece is missing, the plain recording of the line is used instead.
  const PIECED = Object.keys(LINES), PLACES = {"your border":"your_border","Northern Reach":"northern_reach","The Ashlands":"ashlands","Gulf Corridor":"gulf_corridor","Andine Shelf":"andine_shelf","Verdant Basin":"verdant_basin","Southern Cone":"southern_cone","Atlantic Rim":"atlantic_rim","Iron Marches":"iron_marches","Boreal Watch":"boreal_watch","Tessarine Plain":"tessarine_plain","The Meridian":"the_meridian","Siberian Waste":"siberian_waste","Anatolian Gate":"anatolian_gate","Sand Sea Dominion":"sand_sea","Maghreb Line":"maghreb_line","Sahel Dust Belt":"sahel_dust","Equatorial Green":"equatorial_green","Cape Reserve":"cape_reserve","Steppe Khanate":"steppe_khanate","Han Basin":"han_basin","Indus Delta":"indus_delta","Monsoon Archipelago":"monsoon_arch","Pacific Marches":"pacific_marches","Southern Continent":"southern_continent"};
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
      .then(b => new Promise((ok, no) => ctx().decodeAudioData(b, ok, no))).then(b => { b.dgGain = GAIN[name] || 1; return b; })
      .catch(e => { delete cache[name]; throw e; });
    return cache[name];
  }
  function start(buf, group, at, dur) {
    const s = ac.createBufferSource(); s.buffer = buf;
    if (buf.dgGain && buf.dgGain !== 1) { const g = ac.createGain(); g.gain.value = buf.dgGain; s.connect(g); g.connect(out[group]); } else s.connect(out[group]);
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
  // The title theme. It only plays when asked, and gives way to everything else so it never covers speech from the game.
  let theme = null;
  // On the title screen it starts by itself. Browsers may hold it back until the visitor presses or taps something, so it tries again then.
  // Escape stops it, and once stopped it stays stopped.
  let pending = null;
  function disarm() { if (!pending) return; const t = pending; pending = null; document.removeEventListener('keydown', nudge, true); document.removeEventListener('click', nudge, true); return t; }
  function nudge(e) {
    if (!pending) return;
    if (e && (e.key === 'Escape' || (e.target && e.target.closest && e.target.closest('[data-theme]')))) { disarm(); return; }
    if (document.hidden) return;
    const t = pending, p = t.play();
    if (p) p.then(() => {
      if (theme === t) return;
      if (pending !== t || document.hidden) { t.pause(); return; }
      disarm(); theme = t; log('theme'); changed();
    }, () => {});
  }
  function autoTheme() {
    if (theme || pending || !(prefs.fxOn || prefs.voiceOn)) return;
    const t = pending = new Audio(BASE + 'theme.mp3'); t.volume = 0.4;
    t.addEventListener('ended', () => { if (theme === t) { theme = null; changed(); } });
    document.addEventListener('keydown', nudge, true); document.addEventListener('click', nudge, true);
    nudge();
  }
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && theme) stopTheme(); }, true);
  function stopTheme() { const held = disarm(); if (held) try { held.pause(); } catch (e) {}
    if (!theme) return; const t = theme; theme = null; try { t.pause(); t.removeAttribute('src'); t.load(); } catch (e) {} changed(); }
  function playTheme() {
    if (theme) { stopTheme(); return; }
    stopVoice(); stopCall(); queue = []; waiting = null;
    const t = theme = new Audio(BASE + 'theme.mp3'); t.volume = 0.6;
    const end = () => { if (theme === t) { theme = null; changed(); } };
    t.addEventListener('ended', end); t.addEventListener('error', end);
    changed(); const p = t.play(); if (p) p.then(() => log('theme'), end);
  }
  document.addEventListener('visibilitychange', () => { if (document.hidden) stopTheme(); });
  function stopVoice() {
    voiceRun++;
    if (voice) { voice.src.forEach(s => { try { s.stop(); } catch (e) {} }); }
    const was = voice; voice = null; face(null); levels(); if (was) { changed(); setTimeout(nextCall, 0); }
  }
  // Plays one or more clips in a row: a name is a voice recording, 'fx:name' is a sound effect. Pressing the same button again stops it.
  // spare: a recording to use if the first can't be put together.
  const face = n => { if (window.DGArt) window.DGArt.face(n); };
  const talker = n => Object.keys(LINES).find(g => n.indexOf('over:' + g.toLowerCase() + '|') === 0 || n.indexOf(g.toLowerCase() + '_') === 0) || null;
  function speak(id, names, spare) {
    if (voice && voice.id === id) { stopVoice(); return; }
    stopVoice(); stopCall(); stopTheme(); queue = []; waiting = null;
    const c = ctx(); if (!c) return;
    names = names.filter(n => prefs.fxOn || !/^fx:/.test(n)).map(vary);
    const run = voiceRun;
    // Hold the floor from the moment it is asked for, so nothing else starts while the recordings load.
    voice = { id, src:[] }; levels(); changed();
    if (playing) { try { playing.stop(); } catch (e) {} playing = null; }
    Promise.all([c.resume(), ...names.map(n => /^fx:/.test(n) ? load(n.slice(3)).catch(() => null) : load(n).catch(e => { const s = spare || SPARE[n]; if (!s) throw e; return load(s); }))]).then(r => {
      if (run !== voiceRun) return;
      let at = c.currentTime + 0.05; const src = [];
      r.slice(1).forEach((b, i) => { if (!b) return; const isFx = /^fx:/.test(names[i]); src.push(start(b, isFx ? 'fx' : 'voice', at)); at += b.duration + (isFx ? 0.1 : 0.25); });
      voice = { id, src }; face(talker(names[0] || '')); log(names.join('+')); levels(); changed();
      src[src.length - 1].onended = () => { if (run === voiceRun) { voice = null; face(null); levels(); changed(); nextCall(); } };
    }).catch(() => { if (run === voiceRun) stopVoice(); });
  }
  // Call-outs: the officer and the effects one after another, never on top of each other.
  // An order speaks right away. News waits for whatever is being said to finish.
  let queue = [], call = null;
  function stopCall() {
    if (call) { const c = call; call = null; clearTimeout(c.timer); clearTimeout(c.picTimer); if (c.cue) c.cue(); c.src.forEach(s => { s.onended = null; try { s.stop(); } catch (e) {} }); }
  }
  // cue: called when the last step starts, so the page can hold a result back until the officer says it.
  // show: the clip that goes with it. It starts with the effect, so the picture and the sound arrive together.
  function callOut(steps, wait, cue, show) {
    const pic = window.DGArt && show ? () => window.DGArt.auto(show) : null;
    if (pic) window.DGArt.warm(show);
    steps = steps.filter(x => x[1] && (x[0] === 'fx' ? prefs.fxOn : prefs.voiceOn)).map(x => [x[0], vary(x[1]), x[2], x[3]]);
    if (!steps.length) { if (pic) pic(); return; }
    const c = ctx(); if (!c) { if (pic) pic(); return; }
    if (c.state !== 'running') { waiting = { steps, at:Date.now() }; if (pic) pic(); return; }
    const showAt = Math.max(0, steps.findIndex(x => x[0] === 'fx'));
    if (!wait) { stopVoice(); if (call && call.order) stopCall(); queue.unshift({ steps, order:true, pic, showAt, cue, cueAt:Math.max(0, steps.findIndex(x => x[3])) }); if (call) { if (!call.cue) queue.push({ steps:call.steps, order:false }); stopCall(); } }
    else queue.push({ steps, order:false, pic, showAt });
    nextCall();
  }
  function nextCall() {
    if (call || voice || !queue.length) return;
    stopTheme();
    const q = queue.shift(), mine = call = { steps:q.steps, order:q.order, cue:q.cue, pic:q.pic, src:[] };
    const done = () => { if (call === mine) { if (mine.cue) mine.cue(); if (mine.pic) mine.pic(); call = null; nextCall(); } };
    if (mine.pic) mine.picTimer = setTimeout(() => { const p = mine.pic; mine.pic = null; if (p) p(); }, 5000);
    Promise.all(q.steps.map(x => load(x[1]).catch(() => null))).then(bufs => {
      if (call !== mine) return;
      clearTimeout(mine.picTimer);
      if (playing) { try { playing.stop(); } catch (e) {} playing = null; }
      let at = ac.currentTime + 0.03;
      bufs.forEach((b, i) => { if (mine.pic && i === q.showAt) { const p = mine.pic; mine.pic = null; mine.picTimer = setTimeout(p, (at - ac.currentTime) * 1000); } if (b) { const len = /^geiger/.test(q.steps[i][1]) ? Math.min(4, b.duration) : 0; mine.src.push(start(b, q.steps[i][0], at, len)); if (mine.cue && i === q.cueAt) mine.timer = setTimeout(mine.cue, (at - ac.currentTime) * 1000); at += (len || b.duration) + (q.steps[i][2] || 0.1); } });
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
    order(mission) {
      if (mission === 'sweep') return callOut([['voice', 'officer_commence2'], ['fx', 'sweep']]);
      const say = ['officer_commence','officer_commence3'].concat(['assault','raid','siege'].indexOf(mission) >= 0 ? 'officer_commence2' : []).filter(n => n !== lastSaid.order);
      callOut([['voice', lastSaid.order = say[Math.floor(Math.random() * say.length)]], ['fx', ORDER_SOUND[mission]]], false, null, ORDER_SOUND[mission] && mission);
    },
    mines: () => callOut([['voice', 'ordered_mines'], ['fx', 'minelay']], false, null, 'mines_laid'),
    // Trades: what was sent, answered or offered, going by what the server said.
    trade(status) {
      if (/^(Trade offered to|You asked )/.test(status)) callOut([['voice', 'officer_tradesent'], ['fx', 'trade']]);
      else if (/^(Trade done with|You sent )/.test(status)) callOut([['voice', 'officer_tradedone'], ['fx', 'trade']]);
    },
    ordered: key => { if (ORDERED.indexOf(key) >= 0) callOut([['voice', 'ordered_' + key]]); },
    theme: playTheme, themeAuto: autoTheme, themeOff: stopTheme, themeOn: () => !!theme,
    message: () => fx('message'),
    geigerLevel: tier => tier >= 2 ? 'high' : tier === 1 ? 'medium' : 'low',
    geiger: level => fx('geiger_' + level),
    expedition: level => callOut([['voice', 'officer_expedition_start'], ['fx', 'geiger_' + level]], false, null, 'expedition'),
    // Covert work, prisoners, demolition, cleanup and pacts: the start line, the sound of it happening, then how it went. Resolves when the result is being spoken.
    mission(op, status) {
      const covert = ['sabotage','disrupt','rescue','kidnap'].indexOf(op) >= 0, line = k => ['voice', 'intel_' + op + '_' + k, 0.3];
      const FX = { sabotage:'sabotage', disrupt:'jamming', rescue:'cell_door', kidnap:'kidnap', spy:'morse', interrogate:'interrogate', ransom:'money', payRansom:'money', demolish:'demolish', decon:'decon', invite:'pact', breakPact:'pact_broken' };
      // With effects off there is still a breath between the two lines.
      const tell = (k, sound) => [['voice', 'intel_' + op + '_start', sound && prefs.fxOn ? 0.2 : 1.4], ['fx', sound, 0.2], ['voice', 'intel_' + op + '_' + k, 0.3, true]];
      const ONE = { spy:'spy', interrogate:'interrogate', demolish:'demolish', decon:'decon', breakPact:'pact_broken' };
      let steps, pic = ONE[op];
      if (covert) {
        const won = / succeeded\./.test(status);
        if (!won && !/ was compromised\./.test(status)) return Promise.resolve();
        pic = op + (won ? '_won' : '_lost');
        steps = tell(won ? 'won' : 'lost', won ? FX[op] : 'caught');
        if (!won) steps.push(['voice', /did not come back/.test(status) ? 'intel_team_lost' : 'intel_team_out']);
      } else if (op === 'invite') {
        // A real player answers later, and signing an offer already made to you needs no opening line.
        steps = /^Offer sent/.test(status) ? [line('sent')] : /^Pact signed/.test(status) ? [['fx', 'pact', 0.2], ['voice', 'intel_invite_won', 0, true]]
          : / has signed\./.test(status) ? tell('won', 'pact') : / declined\./.test(status) ? tell('lost') : null;
        if (!steps) return Promise.resolve();
        if (/^Pact signed| has signed\./.test(status)) pic = 'pact';
      } else steps = tell('won', FX[op]);
      if (!prefs.voiceOn || !ctx() || ac.state !== 'running') { callOut(steps, false, null, pic); return Promise.resolve(); }
      return new Promise(go => { const t = setTimeout(go, 12000); callOut(steps, false, () => { clearTimeout(t); go(); }, pic); });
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
      if (!opening) {
        const has = f => items.some(f), say = [];
        const to = items.filter(COMING).map(l => PLACES[(/ moving on (.+?)\. Arrival/.exec(l.text) || [])[1]]).filter(Boolean);
        if (has(COMING)) { say.push('officer_incoming'); to.slice(0, 2).forEach(p => say.push('region_' + p)); }
        const gone = items.map(l => PLACES[(/^.+? took (.+?) from you\./.exec(l.text) || [])[1]]).filter(Boolean);
        if (gone.length) { say.push('officer_lost_ground'); gone.slice(0, 2).forEach(p => say.push('region_' + p)); }
        if (has(l => /(lifted|kidnapped|took) one of your officers/.test(l.text))) say.push('officer_officer_taken');
        if (has(JILTED)) say.push('officer_pactbroken');
        if (has(RAIDERS)) say.push('officer_sfhit');
        if (has(l => l.cat === 'attacked' && /garrison broke from | missile round\(s\) into /.test(l.text))) say.push('officer_weakened');
        if (has(l => l.cat === 'attacked' && / was thrown back[. ]/.test(l.text) && !/but your garrison broke/.test(l.text))) say.push('officer_held');
        if (has(OUR_MINES)) say.push('officer_ourmines');
        if (has(MINED)) say.push('officer_minehit');
        r.war.concat(r.teams).forEach(n => say.push(n));
        if (has(SWEPT)) say.push('officer_sweepback');
        if (has(l => / men deserted in the last day/.test(l.text))) say.push('officer_deserted');
        if (has(l => /^Your network on .+ reports a minefield/.test(l.text))) say.push('officer_minesfound');
        if (has(l => /^Mine package laid/.test(l.text))) say.push('officer_mineslaid');
        if (has(PACT)) say.push('officer_pactaccepted');
        if (has(l => / has offered you a pact\./.test(l.text))) say.push('officer_pactoffer');
        if (has(l => l.cat === 'trade' && / (offers you|is asking you for) /.test(l.text))) say.push('officer_tradeoffer');
        if (has(TRADED)) say.push('officer_tradedone');
        if (has(l => l.cat === 'arrival')) say.push('officer_arrival');
        // A big batch would go on too long. The most pressing come first, and the rest is in the dispatches.
        say.slice(0, 6).forEach(n => steps.push(['voice', n]));
      }
      callOut(steps, true, null, opening ? null : pictures(items)[0]);
    },
    pictures,
    // The recording for a general's line, with the region spoken, or null if there isn't one.
    lineFor(general, text) {
      const t = plain(text || ''); let hit = null;
      const m = (MATCH[general] || []).find(x => hit = x.re.exec(t)); if (!m) return null;
      const place = m.region ? PLACES[hit[1]] : null;
      if (m.whole && !place) return m.whole;
      if (m.region && !place) return null;
      const say = m.region ? [m.parts[0], 'r_' + place, m.parts[1]] : [m.parts[0]];
      const clip = 'over:' + general.toLowerCase() + '|' + say.filter(Boolean).join('|');
      if (m.whole) SPARE[clip] = m.whole;
      return clip;
    },
    radioIn(text) {
      const t = text || '';
      let m = /^Radio, Gen\. ([A-Za-z]+): [\u201c"](.*)[\u201d"]$/.exec(t);
      if (m) { const clip = this.lineFor(m[1], m[2]); return clip ? { general:m[1], clip, spare:SPARE[clip] } : null; }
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
