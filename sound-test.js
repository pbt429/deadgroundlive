// Practice world for the sound test copy. Everything here lives in this browser tab. It never talks to the real game.
(function () {
  const REGIONS = [{"id": "northern_reach", "name": "Northern Reach", "resource": "Deep-core copper", "cash": 450, "fuel": 0, "def": 900, "adj": ["ashlands"], "owner": "me", "grace": 0}, {"id": "ashlands", "name": "The Ashlands", "resource": "Salvage yards", "cash": 900, "fuel": 0, "def": 900, "adj": ["northern_reach", "gulf_corridor", "pacific_marches", "atlantic_rim"], "owner": "me", "grace": 0}, {"id": "gulf_corridor", "name": "Gulf Corridor", "resource": "None", "cash": 0, "fuel": 0, "def": 150, "adj": ["ashlands", "andine_shelf"], "owner": "neutral", "grace": 0}, {"id": "andine_shelf", "name": "Andine Shelf", "resource": "Copper mine", "cash": 600, "fuel": 0, "def": 900, "adj": ["gulf_corridor", "verdant_basin", "southern_cone"], "owner": "g4", "grace": 0}, {"id": "verdant_basin", "name": "Verdant Basin", "resource": "Water and timber", "cash": 550, "fuel": 0, "def": 900, "adj": ["andine_shelf", "southern_cone", "sahel_dust"], "owner": "g4", "grace": 0}, {"id": "southern_cone", "name": "Southern Cone", "resource": "Grain reserve", "cash": 450, "fuel": 0, "def": 0, "adj": ["andine_shelf", "verdant_basin", "cape_reserve"], "owner": "dead", "grace": 0, "fellDay": 24, "finds": 3, "prevOwner": "g4"}, {"id": "atlantic_rim", "name": "Atlantic Rim", "resource": "Port tariffs", "cash": 450, "fuel": 0, "def": 900, "adj": ["ashlands", "iron_marches", "the_meridian", "maghreb_line"], "owner": "me", "grace": 0}, {"id": "iron_marches", "name": "Iron Marches", "resource": "Foundry complex", "cash": 750, "fuel": 0, "def": 900, "adj": ["atlantic_rim", "boreal_watch", "tessarine_plain", "the_meridian"], "owner": "g3", "grace": 0}, {"id": "boreal_watch", "name": "Boreal Watch", "resource": "Hydro station", "cash": 550, "fuel": 0, "def": 900, "adj": ["iron_marches", "tessarine_plain", "siberian_waste"], "owner": "g7", "grace": 0}, {"id": "tessarine_plain", "name": "Tessarine Plain", "resource": "Grain reserve", "cash": 450, "fuel": 0, "def": 900, "adj": ["iron_marches", "boreal_watch", "siberian_waste", "the_meridian", "anatolian_gate"], "owner": "g7", "grace": 0}, {"id": "the_meridian", "name": "The Meridian", "resource": "None", "cash": 0, "fuel": 0, "def": 820, "adj": ["atlantic_rim", "iron_marches", "tessarine_plain", "anatolian_gate", "maghreb_line"], "owner": "g4", "grace": 0}, {"id": "siberian_waste", "name": "Siberian Waste", "resource": "Oil wells", "cash": 0, "fuel": 45, "def": 900, "adj": ["boreal_watch", "tessarine_plain", "steppe_khanate", "han_basin", "pacific_marches"], "owner": "g6", "grace": 0}, {"id": "anatolian_gate", "name": "Anatolian Gate", "resource": "Refinery", "cash": 300, "fuel": 25, "def": 900, "adj": ["the_meridian", "tessarine_plain", "sand_sea", "maghreb_line", "steppe_khanate"], "owner": "me", "grace": 0}, {"id": "sand_sea", "name": "Sand Sea Dominion", "resource": "Oil wells", "cash": 0, "fuel": 60, "def": 900, "adj": ["anatolian_gate", "maghreb_line", "equatorial_green", "indus_delta"], "owner": "g8", "grace": 0}, {"id": "maghreb_line", "name": "Maghreb Line", "resource": "Solar array", "cash": 700, "fuel": 0, "def": 900, "adj": ["atlantic_rim", "the_meridian", "anatolian_gate", "sand_sea", "sahel_dust"], "owner": "g2", "grace": 0}, {"id": "sahel_dust", "name": "Sahel Dust Belt", "resource": "None", "cash": 0, "fuel": 0, "def": 0, "adj": ["maghreb_line", "equatorial_green", "verdant_basin"], "owner": "dead", "grace": 0, "fellDay": 35, "finds": 2, "prevOwner": "neutral"}, {"id": "equatorial_green", "name": "Equatorial Green", "resource": "Cobalt mine", "cash": 850, "fuel": 0, "def": 900, "adj": ["sahel_dust", "sand_sea", "cape_reserve"], "owner": "g2", "grace": 0}, {"id": "cape_reserve", "name": "Cape Reserve", "resource": "Deep-core copper", "cash": 600, "fuel": 0, "def": 0, "adj": ["equatorial_green", "southern_cone"], "owner": "dead", "grace": 0, "fellDay": 44, "finds": 3, "prevOwner": "g6"}, {"id": "steppe_khanate", "name": "Steppe Khanate", "resource": "Uranium seam", "cash": 750, "fuel": 0, "def": 900, "adj": ["siberian_waste", "anatolian_gate", "han_basin", "indus_delta"], "owner": "g3", "grace": 0}, {"id": "han_basin", "name": "Han Basin", "resource": "Munitions works", "cash": 900, "fuel": 0, "def": 900, "adj": ["siberian_waste", "steppe_khanate", "indus_delta", "monsoon_arch", "pacific_marches"], "owner": "g5", "grace": 0}, {"id": "indus_delta", "name": "Indus Delta", "resource": "None", "cash": 0, "fuel": 0, "def": 900, "adj": ["steppe_khanate", "han_basin", "sand_sea", "monsoon_arch"], "owner": "g8", "grace": 0}, {"id": "monsoon_arch", "name": "Monsoon Archipelago", "resource": "Port tariffs", "cash": 450, "fuel": 0, "def": 900, "adj": ["indus_delta", "han_basin", "southern_continent"], "owner": "g5", "grace": 0}, {"id": "pacific_marches", "name": "Pacific Marches", "resource": "Fabrication plant", "cash": 850, "fuel": 0, "def": 900, "adj": ["han_basin", "siberian_waste", "ashlands"], "owner": "me", "grace": 0}, {"id": "southern_continent", "name": "Southern Continent", "resource": "Oil wells", "cash": 0, "fuel": 40, "def": 900, "adj": ["monsoon_arch"], "owner": "g5", "grace": 0}];
  const LINES = {"Vashenko": {"took": ["You left the door open at {r}. I walked through it.", "Weakness is an invitation, General. You keep sending them.", "I take what people cannot hold. Today that was {r}."], "held": ["You came at {r} with that? I almost felt sorry for you.", "Try again when you have learned to count.", "My door is closed, General. Find a weaker one, as I do."], "lost": ["Fine. Keep {r}. There is always something softer.", "You are stronger than you look. Perhaps we should talk.", "Enjoy today, General. I am patient when I have to be."]}, "Adeyemi": {"took": ["Patience wins, General. {r} is mine.", "I told you I measure in seasons. {r} was only a matter of time.", "You cannot hold ground you cannot fuel."], "held": ["{r} stays where it belongs. Go home and count your drums.", "You burned a week of fuel to learn what I already knew.", "Patience, General. I have more fuel than you have time."], "lost": ["A setback. I measure in seasons, not days.", "Enjoy {r} while the trucks still run on my diesel.", "Keep your little victory. I still hold the fuel."]}, "Kaur": {"took": ["This is what the largest army on the board looks like from below.", "{r} is mine. Add it to the list.", "Stay small, General. It suits you."], "held": ["I do not negotiate with people I am beating. That is you.", "You threw men at {r}. I barely noticed.", "Come back when you have an army."], "lost": ["A scratch. I hold more ground than you can count.", "Write {r} down. It will not happen twice.", "You have made an enemy. I had none to spare until now."]}, "Lindqvist": {"took": ["Nothing personal. My factories need the ground.", "I needed {r} for the plants. My offer of terms still stands.", "I would rather trade with you than bury your men. Think on it."], "held": ["{r} holds. My offer of terms still stands.", "Thin borders are not weak ones, General.", "Talk to me before Kaur finds us both."], "lost": ["I cannot hold every border. You knew that.", "You found the thin line at {r}. Now talk to me before Kaur finds us both.", "The plants keep running. I will rebuild."]}, "Moreau": {"took": ["In and out before you finished your coffee. {r} is mine.", "You guard the front door, General. I came in the back at {r}.", "Speed is the only armour I need."], "held": ["You were slow at {r}. You are always slow.", "I saw you coming three days off. So did {r}.", "Next time bring something that can keep up."], "lost": ["Lucky. I will be gone before you can find me again.", "Take {r}. I travel light.", "You hit hard. I hit first, usually. Remember that."]}, "Ishikawa": {"took": ["{r} was a business decision. Nothing more.", "The tide turned, General. {r} turned with it.", "Every port has a price. {r} paid mine."], "held": ["{r} has a harbour and a long memory.", "You cannot blockade what you cannot reach.", "I will still trade with you. At a higher rate."], "lost": ["The sea gives, the sea takes. Keep {r} for now.", "A poor trade on my part. I will not repeat it.", "Perhaps we should talk terms. I always do eventually."]}, "Brandt": {"took": ["You built your walls too thin at {r}. I build mine thick.", "{r} is behind my line now. Come and see how long it holds.", "I waited. You blinked. {r} is mine."], "held": ["{r} held. My walls usually do.", "You hit a wall at {r}. That is what walls are for.", "Bring a bigger army next time. Or a smaller ego."], "lost": ["You got through at {r}. Enjoy it. I am already digging the next line.", "A breach, not a defeat. I have been here before.", "Take {r}. You will spend the season holding it."]}, "Okafor": {"took": ["{r} was a bargain. Thank you for the discount.", "I made you an offer for {r}. You should have taken it.", "Every border has a price. Yours was cheap."], "held": ["{r} is not for sale at that price.", "You paid a lot to learn {r} is mine.", "Come back with a better offer."], "lost": ["A bad trade on my part. I will make it back.", "Keep {r}. I know what it cost you.", "Markets go down. Markets come back up."]}};
  const AI = [['g2','Adeyemi'],['g3','Lindqvist'],['g4','Vashenko'],['g5','Kaur'],['g6','Ishikawa'],['g7','Brandt'],['g8','Moreau'],['g9','Okafor']];
  const NAME = Object.fromEntries(AI), clone = x => JSON.parse(JSON.stringify(x));
  const pick = a => a[Math.floor(Math.random() * a.length)];
  const STORE = 'deadground.soundtest4';
  const start = () => ({ turn:2137, day:45, id:100, mid:10, money:60000, fuel:2400, wins:0, regions:clone(REGIONS), warn:['pacific_marches'], ops:[], exps:[], log:[], msgs:[], closed:false, human:true,
    forces:{ inf:60, gren:40, snip:10, sf:6, off:6, apc:10, tank:10, drone:4, heli:4, fjet:3, bomb:1, msl:3 },
    buildings:{ barracks:2, hangar:1, motorpool:1, hq:1, depot:4, synth:1, radio:1, flak:1, silo:1 } });
  let w = null; try { w = JSON.parse(localStorage.getItem(STORE)); } catch (e) {}
  const save = () => { try { localStorage.setItem(STORE, JSON.stringify(w)); } catch (e) {} };
  const add = (text, kind, cat) => w.log.unshift({ id:++w.id, turn:w.turn, day:w.day, text, kind:kind || 'info', cat:cat || null });
  const radio = (name, mood, region) => add('Radio, Gen. ' + name + ': \u201c' + pick(LINES[name][mood]).replace('{r}', region) + '\u201d', 'radio');
  const direct = (name, text) => w.msgs.unshift({ id:++w.mid, fromName:name, text, ai:false, mine:false, toAll:false, toMe:true, toName:'Flavius Silva', at:new Date().toISOString() });
  const msg = (from, name, ai, text) => w.msgs.unshift({ id:++w.mid, fromName:name, text, ai, mine:false, toAll:!ai, toMe:ai, toName:'Flavius Silva', at:new Date().toISOString() });
  function fill() {
    w = start();
    AI.forEach(([id, n], i) => ['took','held','lost'].forEach((m, j) => { if ((i + j) % 3 === 0) radio(n, m, 'Gulf Corridor'); }));
    add('This is the practice world.', 'info');
    save();
  }
  let sample = false;
  // A brand new player: real starting army, real starting map, day 9 of the world, orders done in 20 seconds.
  const HOMES = ['ashlands','iron_marches','maghreb_line','equatorial_green','siberian_waste','monsoon_arch','andine_shelf','southern_cone'];
  const WILD = { northern_reach:170, gulf_corridor:150, verdant_basin:1500, atlantic_rim:480, boreal_watch:1100, tessarine_plain:1750, the_meridian:820, anatolian_gate:1800, sand_sea:2500, sahel_dust:650, cape_reserve:1250, steppe_khanate:2350, han_basin:3400, indus_delta:1030, pacific_marches:1900, southern_continent:920 };
  function newcomer(home) {
    w = start(); let k = 0; w.fresh = true; w.turn = 48 * 8 + 3; w.day = 9; w.money = 10000; w.fuel = 200; w.warn = [];
    w.taken = []; w.prisoners = []; w.spied = {}; w.runs = {};
    w.forces = { inf:72, gren:12, snip:2, sf:0, off:2, apc:5, tank:0, drone:0, heli:0, fjet:0, bomb:0, msl:0 };
    w.buildings = { barracks:1, hangar:0, motorpool:1, hq:1, depot:0, synth:0, radio:0, flak:0, silo:0 };
    w.regions.forEach(r => { const h = HOMES.indexOf(r.id); delete r.fellDay; delete r.finds; delete r.prevOwner; if (r.id === home) { r.owner = 'me'; r.def = 520; } else if (h >= 0) { r.owner = AI[k++ % 8][0]; r.def = 520; } else { r.owner = 'neutral'; r.def = WILD[r.id]; } });
    add('You took command of a new seat. The clock is already running.', 'info');
    Object.keys(localStorage).filter(x => /^deadground\.(seen|start)/.test(x)).forEach(x => localStorage.removeItem(x)); save();
  }
  window.DG_NEWCOMER = newcomer;
  if (!w || !w.regions) { try { Object.keys(localStorage).filter(k => /^deadground\.(seen|start)/.test(k)).forEach(k => localStorage.removeItem(k)); } catch (e) {}
    let old = false; try { old = localStorage.getItem('deadground.testold') === '1'; localStorage.removeItem('deadground.testold'); } catch (e) {}
    if (old) { fill(); sample = true; } else newcomer('ashlands'); }
  const mine = r => r.owner === 'me';
  const officer = (by, label) => w.taken.push({ id:'t' + (++w.id), label:label || 'One of your officers', by, ransom:2400, day:w.day });
  if (!w.taken) { w.taken = []; w.prisoners = []; w.spied = {}; w.runs = {}; officer('g6', 'Colonel Reyes'); save(); }
  const SCENES = {
    lost:['We lost ground', () => { add('Gen. Kaur took Gulf Corridor from you.', 'bad', 'attacked'); radio('Kaur', 'took', 'Gulf Corridor'); }],
    held:['They attacked and we held', () => { add('Gen. Vashenko\u2019s attack on Atlantic Rim was thrown back. Your garrison took casualties.', 'info', 'attacked'); radio('Vashenko', 'lost', 'Atlantic Rim'); }],
    win:['Our attack won', () => { add('Assault on Iron Marches succeeded. Region taken, 310 CV detached as garrison. Loot $1,900. Losses 6 infantry.', 'good', 'battle'); radio('Lindqvist', 'lost', 'Iron Marches'); }],
    fail:['Our attack failed', () => { add('Ground assault on Tessarine Plain failed. Losses 14 infantry. Garrison holds at 700 CV.', 'bad', 'battle'); radio('Brandt', 'held', 'Tessarine Plain'); }],
    strike:['Air campaign results', () => add('Air campaign over Sand Sea Dominion cut the garrison to 610 CV. Losses 1 drones.', 'good', 'battle')],
    ready:['New troops ready', () => add('10 \u00d7 Infantry entered service.', 'good', 'ready')],
    exp:['Expedition comes back', () => add('Expedition debrief, Sahel Dust Belt: $1,500 in bullion and hard currency out of a bank vault. Team is home. 1 find(s) left on the site. +4 power points.', 'good', 'expedition')],
    empty:['Expedition finds nothing', () => add('Expedition debrief, Southern Cone: nothing worth carrying out. Team is home and clean. Odds were 60%.', 'info', 'expedition')],
    lostexp:['Expedition is lost', () => add('Expedition debrief, Cape Reserve: nothing worth carrying out. The team did not come back. Contamination, or something else out there. Odds were 40%.', 'bad', 'expedition')],
    broke:['Treasury runs dry', () => add('Treasury empty. 3 element(s) sold for scrap to cover upkeep.', 'bad', 'treasury')],
    wind:['Contamination heading for us', () => { if (w.warn.indexOf('pacific_marches') < 0) w.warn.push('pacific_marches'); add('Wind shift reported over Pacific Marches, which is yours. Contamination expected by the end of tomorrow.', 'bad', 'ground'); }],
    dead:['Region lost to the dead ground', () => add('Field report, Cape Reserve: The furnaces at Cape Reserve went cold at dawn. You have lost it. It is dead ground now, and a site your special forces can search.', 'bad', 'ground')],
    taken:['Officer captured', () => { add('Gen. Ishikawa\u2019s special forces lifted one of your officers out of headquarters overnight \u2014 a colonel. Demand: $2,400.', 'bad', 'attacked'); officer('g6', 'A colonel'); }],
    half:['Halfway report', () => add('Halfway point. Day 60 of 120. Most ground held: 1. Gen. Flavius Silva, 5 regions. You are in 1st place with 5 regions, out in front.', 'info')],
    lots:['A lot at once', () => ['ready','exp','win','held','lost'].forEach(k => SCENES[k][1]())],
    aimsg:['Taunt from Gen. Moreau', () => msg('g8', 'Moreau', true, pick(LINES.Moreau.took).replace('{r}', 'Gulf Corridor'))],
    okafor:['Taunt from Gen. Okafor', () => msg('g9', 'Okafor', true, pick(LINES.Okafor.took).replace('{r}', 'Andine Shelf'))],
    human:['Message from a real player', () => msg('h', 'Test Player', false, 'I am coming for your border. Sleep well.')],
    direct:['Direct message from a real player', () => direct('Test Player', 'Want to team up against Kaur? I can hit Han Basin tonight.')],
    prisoner:['We capture an enemy officer', () => { w.prisoners.push({ id:'p' + (++w.id), label:'Captured officer, Iron Marches', from:'g3', ransom:2450 }); add('Prisoner taken at Iron Marches. An officer off Gen. Lindqvist\u2019s staff, worth $2,450 in ransom. ' + w.prisoners.length + ' now in custody.', 'good', 'battle'); }],
    quiet:['Quiet night, clears the news', () => { w.log.forEach(l => { l.turn = Math.min(l.turn, w.turn - 60); }); w.quiet = true; }],
    over:['Season ends', () => add('Season closed. Rankings published, holdings wiped.', 'info', 'season')]
  };
  // A busy day to start with, so the briefing has something to say.
  if (sample) {
    const own = (id, who) => { w.regions.find(r => r.id === id).owner = who; };
    own('iron_marches', 'me'); own('the_meridian', 'me'); own('gulf_corridor', 'g5');
    add('Assault on Iron Marches succeeded. Region taken, 310 CV detached as garrison. Loot $1,900. Losses 6 infantry.', 'good', 'battle');
    SCENES.prisoner[1](); SCENES.lost[1](); SCENES.held[1](); SCENES.wind[1]();
    add('Assault on The Meridian succeeded. Region taken, 220 CV detached as garrison. Loot $1,100. Losses 3 infantry.', 'good', 'battle');
    add('Gen. Ishikawa\u2019s special forces lifted one of your officers out of headquarters overnight \u2014 a colonel. Demand: $2,400.', 'bad', 'attacked');
    SCENES.direct[1](); save();
  }
  function resolve() {
    const now = Date.now(); let any = false;
    w.ops = w.ops.filter(o => { if (o.done > now) return true; any = true;
      const win = o.mission !== 'assault' || w.wins++ % 2 === 0, r = w.regions.find(x => x.id === o.targetId), foe = NAME[r.owner];
      if (w.fresh && win) { if (o.mission === 'assault') { r.owner = 'me'; r.def = 90; } if (o.mission === 'siege') r.def = Math.round(r.def * .55); }
      if (o.mission === 'assault' && win) add('Assault on ' + r.name + ' succeeded. Region taken, 200 CV detached as garrison. Loot $1,200. Losses 4 infantry.', 'good', 'battle');
      else if (o.mission === 'assault') add('Ground assault on ' + r.name + ' failed. Losses 9 infantry. Garrison holds at ' + r.def + ' CV.', 'bad', 'battle');
      else if (o.mission === 'missile') add(o.rounds + ' round(s) on ' + r.name + '. Garrison ' + r.def + ' to ' + Math.round(r.def * .6) + ' CV. Rounds expended.', 'good', 'battle');
      else add({ raid:'Raid on ', airstrike:'Air campaign over ', siege:'Siege of ', helo:'Helicopter raid on ' }[o.mission] + r.name + ' went to plan. Losses 1 infantry.', 'good', 'battle');
      if (foe) radio(foe, win ? 'lost' : 'held', r.name);
      return false; });
    w.exps = w.exps.filter(x => { if (x.done > now) return true; any = true; w.forces.sf++; const n = w.trips = (w.trips || 0) + 1; // found, empty, lost, in turn
      if (n % 3 === 1) add('Expedition debrief, ' + x.siteName + ': $1,500 in bullion and hard currency out of a bank vault. Team is home. 1 find(s) left on the site. +4 power points.', 'good', 'expedition');
      else add('Expedition debrief, ' + x.siteName + ': nothing worth carrying out. ' + (n % 3 === 2 ? 'Team is home and clean.' : 'The team did not come back. Contamination, or something else out there.') + ' Odds were 70%.', n % 3 === 2 ? 'info' : 'bad', 'expedition');
      return false; });
    w.queue = (w.queue || []).filter(q => { if (q.done > now) return true; any = true;
      if (q.kind === 'unit') w.forces[q.key] += q.n; else w.buildings[q.key]++;
      add((q.n > 1 ? q.n + ' \u00d7 ' : '') + (LABEL[q.key] || q.key) + ' entered service.', 'good', 'ready'); return false; });
    if (any) save();
  }
  const LABEL = { inf:'Infantry', gren:'Grenadiers', snip:'Sniper teams', sf:'Special forces', off:'Officers', apc:'Armoured vehicles', tank:'Tanks', drone:'Drones', heli:'Attack helicopters', fjet:'Fighter jets', bomb:'Bombers', msl:'Ballistic missiles',
    barracks:'Barracks', hangar:'Hangar', motorpool:'Motor pool', hq:'Headquarters', depot:'Fuel depot', synth:'Synthesis plant', radio:'Radio post', flak:'Anti-air battery', silo:'Missile silo' };
  const fail = t => { const e = new Error(t); e.status = 400; throw e; };
  window.DG_TEST = {
    async notify() { return { prefs:{}, email:'', verified:false, status:'Notifications are not part of the sound test.' }; },
    async api(action, b) {
      resolve();
      if (action === 'state') return clone({ turn:w.turn, day:w.day, turnsPerDay:48, seasonDays:120, turnMinutes:30, closed:false, worldNo:0,
        startedAt:new Date(Date.now() - (w.turn - 1) * 1800000 - 600000).toISOString(),
        me:{ id:'me', name:'Flavius Silva', seat:1, money:w.money, fuel:w.fuel, points:w.fresh ? (w.pts || 0) : 260, spent:0, forces:w.forces, buildings:w.buildings, queue:w.queue || [], ops:w.ops, exps:w.exps, prisoners:w.prisoners, taken:w.taken, spied:w.spied, allies:w.allies || [], broken:w.broken || [], offers:[] },
        regions:w.regions, spreadWarn:w.warn, nextSpread:50,
        generals:[{ id:'me', seat:1, name:'Flavius Silva', ai:false }, ...AI.map(([id, name], i) => ({ id, seat:i + 2, name, ai:true, temper:'Practice opponent.' }))].map(g => ({ ...g, regions:w.regions.filter(r => r.owner === g.id).length, score:200 })),
        dispatches:w.log.slice(0, 120), messages:w.msgs.slice(0, 60) });
      // Money never runs down here, so every order can be tried.
      if (action === 'order') { const n = b.kind === 'unit' ? Number(b.n) || 1 : 1; if (w.fresh) { const c = { inf:50, gren:120, snip:400, sf:3600, off:1200, apc:300, tank:500, drone:200, heli:700, fjet:900, bomb:2500, barracks:1000, hangar:2000, motorpool:1500, hq:2600, depot:1200, synth:3500, radio:2500, flak:1800 }[b.item] * n; if (c > w.money) fail('Insufficient funds.'); w.money -= c; } (w.queue = w.queue || []).push({ id:'q' + Date.now(), kind:b.kind, key:b.item, n, left:1, done:Date.now() + 20000 }); save(); return { status:(n > 1 ? n + ' \u00d7 ' : '') + LABEL[b.item] + ' ordered. In this practice world it is ready in 20 seconds.' }; }
      // Covert work takes turns going right and going wrong, so every line can be heard. Rescue goes wrong first.
      if (action === 'spy') { w.spied[b.target] = true; save(); return { status:'Network reporting from Gen. ' + NAME[b.target] + '\u2019s ground. 15% on the resolver against that general for the rest of the season.' }; }
      if (action === 'covert') {
        const label = { sabotage:'Sabotage', disrupt:'Disruption', rescue:'Rescue', kidnap:'Kidnap officer' }[b.op];
        if (b.op === 'rescue' && !w.taken.length) fail('No officers of yours are in enemy hands. Press Officer captured in the test controls first.');
        const n = w.runs[b.op] = (w.runs[b.op] || 0) + 1, won = (n % 2 === 1) !== (b.op === 'rescue'), foe = b.op === 'rescue' ? w.taken[0].by : b.target; let t = '';
        if (won && b.op === 'rescue') t = w.taken.shift().label + ' is back in headquarters.';
        if (won && b.op === 'sabotage') { const r = w.regions.filter(x => x.owner === foe).sort((x, y) => y.def - x.def)[0], was = r.def; r.def = Math.round(was * .77); t = 'The garrison at ' + r.name + ' is down from ' + was + ' to ' + r.def + ' CV.'; }
        if (won && b.op === 'disrupt') t = 'No attack from that general for 2 days.';
        if (won && b.op === 'kidnap') { w.prisoners.push({ id:'p' + Date.now(), label:'Kidnapped officer, Gen. ' + NAME[foe] + '\u2019s staff', from:foe, ransom:2750 }); t = 'Prisoner taken, $2,750 in ransom.'; }
        if (!won) w.runs.lost = (w.runs.lost || 0) + 1;
        const text = label + ' against Gen. ' + NAME[foe] + (won ? ' succeeded. ' + t : ' was compromised.' + (w.runs.lost % 2 ? ' The detachment got out intact.' : ' The detachment did not come back.'));
        add(text, won ? 'good' : 'bad'); save(); return { status:text };
      }
      if (action === 'payRansom') { const a = w.taken.find(x => x.id === b.id); if (!a) fail('No such officer in enemy hands.'); w.taken = w.taken.filter(x => x !== a); save(); return { status:'Ransom of $2,400 paid. ' + a.label + ' is back and seated.' }; }
      if (action === 'ransom' || action === 'interrogate') { const a = w.prisoners.find(x => x.id === b.id); if (!a) fail('No such prisoner.'); w.prisoners = w.prisoners.filter(x => x !== a);
        if (action === 'interrogate') w.spied[a.from] = true; save(); return { status: action === 'ransom' ? 'Ransom of $2,750 collected. Prisoner released.' : 'Interrogated. +4 power points.' }; }
      if (action === 'demolish') { if (!(w.buildings[b.item] > 0)) fail('Nothing to demolish.'); w.buildings[b.item]--; save(); return { status:LABEL[b.item] + ' demolished, in the practice world only.' }; }
      if (action === 'decon') { const r = w.regions.find(x => x.id === b.regionId); w.warn = w.warn.filter(x => x !== b.regionId); save(); return { status:r.name + ' is clean. In the practice world it costs nothing.' }; }
      // Pact offers take turns: the first signs, the next declines.
      if (action === 'invite') { const al = w.allies = w.allies || [], g = 'Gen. ' + NAME[b.target];
        if (al.length >= 3) fail('A bloc holds four generals at most.'); if (al.indexOf(b.target) >= 0) fail('Already allied.'); if ((w.broken || []).indexOf(b.target) >= 0) fail(g + ' will not sit down with you again this season.');
        w.runs.pact = (w.runs.pact || 0) + 1; const yes = w.runs.pact % 2 === 1; if (yes) al.push(b.target); save();
        return { status:g + (yes ? ' has signed. Shared intelligence, mutual defence and pooled fuel are in effect.' : ' declined.') }; }
      if (action === 'breakPact') { w.allies = (w.allies || []).filter(x => x !== b.target); (w.broken = w.broken || []).push(b.target); save(); return { status:'Pact with Gen. ' + NAME[b.target] + ' broken. In the real game this costs 30% of your power points.' }; }
      if (action === 'join') return { key:'soundtest' };
      if (action === 'buyFuel') return { status:b.n + ' fuel ordered, in the practice world only.' };
      if (action === 'launch') {
        const r = w.regions.find(x => x.id === b.targetId), a = {}; let n = 0;
        Object.keys(b.alloc || {}).forEach(k => { const v = Math.floor(Number(b.alloc[k])) || 0; if (v > 0) { if (v > (w.forces[k] || 0)) fail('You do not have that many at home.'); a[k] = v; n += v; } });
        if (!n) fail('No forces committed.');
        w.ops.push({ id:'o' + Date.now(), left:1, done:Date.now() + 20000, mission:b.mission, targetId:r.id, targetName:r.name, p:.6, raw:400, def:r.def, alloc:{}, rounds:a.msl || 0 }); save();
        return { status:'Order given against ' + r.name + '. In this practice world it finishes in 20 seconds.' };
      }
      if (action === 'expedition') { const r = w.regions.find(x => x.id === b.siteId); if (w.forces.sf < 1) fail('No detachment at home.'); w.forces.sf--; w.exps.push({ id:'e' + Date.now(), siteId:r.id, siteName:r.name, left:1, done:Date.now() + 20000, odds:.7, tier:0 }); save(); return { status:'Expedition sent into ' + r.name + '. In this practice world it is back in 20 seconds.' }; }
      if (action === 'send') { w.msgs.unshift({ id:++w.mid, fromName:'Flavius Silva', text:b.text, ai:false, mine:true, toAll:true, at:new Date().toISOString() }); save(); return { status:'Sent, in the practice world only.' }; }
      return { status:'That order is switched off in the sound test.' };
    }
  };
  // One look at the title screen: the page opens as if nobody had signed up here.
  let title = false; try { title = sessionStorage.getItem('dg.title') === '1'; sessionStorage.removeItem('dg.title'); } catch (e) {}
  try { if (title) localStorage.removeItem('deadground.key'); else localStorage.setItem('deadground.key', 'soundtest'); } catch (e) {}
  if (title) setTimeout(function bar() { if (document.getElementById('st-bar') || !document.querySelector('dg-title')) { if (!document.getElementById('st-bar')) setTimeout(bar, 300); return; }
    const d = document.createElement('div'); d.id = 'st-bar'; d.style.cssText = 'background:#10202c;padding:10px 20px'; const b = document.createElement('button'); b.type = 'button'; b.textContent = 'Test copy: go back to the practice world';
    b.style.cssText = 'padding:9px 13px;font:13px sans-serif;background:#1f2a38;color:#cfe3fb;border:1px solid #5f9fe8;cursor:pointer'; b.onclick = () => location.reload(); d.appendChild(b); document.body.appendChild(d); document.title = 'Dead Ground title screen test'; }, 300);

  // The test controls sit above the game.
  function panel() {
    if (document.getElementById('st-panel') || !document.getElementById('console-body')) return;
    const p = document.createElement('section'); p.id = 'st-panel'; p.setAttribute('aria-labelledby', 'st-h');
    p.style.cssText = 'background:#10202c;color:#e8e0d6;padding:16px 20px;border-bottom:2px solid #5f9fe8;font:14px/1.55 sans-serif';
    const el = (t, txt, parent) => { const e = document.createElement(t); if (txt) e.textContent = txt; (parent || p).appendChild(e); return e; };
    const btn = (label, fn, parent) => { const b = el('button', label, parent); b.type = 'button'; b.style.cssText = 'margin:4px 8px 4px 0;padding:9px 13px;font:13px sans-serif;background:#1f2a38;color:#cfe3fb;border:1px solid #5f9fe8;cursor:pointer'; b.onclick = fn; return b; };
    const h = el('h2', 'Test controls'); h.id = 'st-h'; h.style.cssText = 'font-size:17px;margin:0 0 6px';
    el('p', 'This is a practice world, and it starts you off as a brand new player. Nothing here touches World 1 or your real army. Press a button to make something happen, and the game reacts within about two seconds.').style.margin = '0 0 8px';
    const pics = el('div'); pics.style.cssText = 'margin:0 0 6px'; el('h3', 'New pictures', pics).style.cssText = 'font-size:15px;margin:0';
    btn('See the title screen', () => { sessionStorage.setItem('dg.title', '1'); location.reload(); }, pics);
    if (window.DGArt && DGArt.ids) { const l = el('label', 'Pick a clip to watch ', pics); l.htmlFor = 'st-clip'; l.style.cssText = 'display:block;margin:8px 0 4px';
      const sel = el('select', '', pics); sel.id = 'st-clip'; sel.style.cssText = 'margin:4px 8px 4px 0;padding:9px;font:13px sans-serif;background:#0c0a08;color:#e8e0d6;border:1px solid #5f9fe8;max-width:100%';
      DGArt.ids().forEach(i => { const o = el('option', DGArt.name(i).replace(/ clip$/, ''), sel); o.value = i; });
      btn('Watch it', () => DGArt.play(sel.value, null, false), pics);
      const l2 = el('label', 'Pick a general to hear and see ', pics); l2.htmlFor = 'st-gen'; l2.style.cssText = 'display:block;margin:8px 0 4px';
      const sg = el('select', '', pics); sg.id = 'st-gen'; sg.style.cssText = sel.style.cssText; AI.forEach(x => { const o = el('option', 'Gen. ' + x[1], sg); o.value = x[1]; });
      btn('Play the general', () => window.DGSound.speak('st', [sg.value.toLowerCase() + '_took1']), pics); }
    const ul = el('ul'); ul.style.cssText = 'list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap';
    const st = document.createElement('p'); st.setAttribute('role', 'status'); st.style.cssText = 'margin:8px 0 0;min-height:21px;color:#c49b2f';
    Object.keys(SCENES).forEach(k => btn(SCENES[k][0], () => { SCENES[k][1](); save(); st.textContent = ''; setTimeout(() => { st.textContent = k === 'quiet' ? 'News cleared.' : 'Done.'; if (k === 'quiet') location.reload(); }, 50); }, el('li', '', ul)));
    btn('Come back tomorrow: reload with fresh news', () => { SCENES.lots[1](); save(); location.reload(); }, el('li', '', ul));
    btn('Start the practice world over', () => { localStorage.removeItem(STORE); Object.keys(localStorage).filter(k => /^deadground\.(seen|start)/.test(k)).forEach(k => localStorage.removeItem(k)); location.reload(); }, el('li', '', ul));
    btn('Be a brand new player, easy start', () => { newcomer('ashlands'); location.reload(); }, el('li', '', ul));
    btn('Be a brand new player, hard start', () => { newcomer('siberian_waste'); location.reload(); }, el('li', '', ul));
    btn('Be an established general with a busy day', () => { localStorage.setItem('deadground.testold', '1'); localStorage.removeItem(STORE); location.reload(); }, el('li', '', ul));
    btn('Skip ahead one day', () => { w.turn += 48; w.day += 1; if (w.fresh) { const inc = w.regions.filter(mine).reduce((a, r) => a + r.cash, 0); w.money = Math.max(0, w.money + inc - 500); w.pts = (w.pts || 0) + 9; } save(); location.reload(); }, el('li', '', ul));
    p.appendChild(st);
    document.body.insertBefore(p, document.body.firstChild);
    document.title = 'Dead Ground sound test';
  }
  setInterval(panel, 500);
})();
