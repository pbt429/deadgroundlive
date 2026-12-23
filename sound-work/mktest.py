import json
R=json.load(open('/home/claude/regions.json'));L=json.load(open('/home/claude/lines.json'))
own={'ashlands':'me','northern_reach':'me','atlantic_rim':'me','pacific_marches':'me','anatolian_gate':'me',
'gulf_corridor':'neutral','iron_marches':'g3','the_meridian':'g4','maghreb_line':'g2','han_basin':'g5','siberian_waste':'g6','tessarine_plain':'g7','sand_sea':'g8','steppe_khanate':'g3',
'andine_shelf':'g4','verdant_basin':'g4','boreal_watch':'g7','indus_delta':'g8','monsoon_arch':'g5','southern_continent':'g5','equatorial_green':'g2',
'southern_cone':'dead','sahel_dust':'dead','cape_reserve':'dead'}
fell={'cape_reserve':(44,3,'g6'),'sahel_dust':(35,2,'neutral'),'southern_cone':(24,3,'g4')}
regs=[]
for r in R:
    o=own[r['id']]; q={k:r[k] for k in('id','name','resource','cash','fuel','def','adj')}; q['owner']=o; q['def']=min(r['def'],900) if o not in('me','dead') else (0 if o=='dead' else 900); q['grace']=0
    if o=='dead': q['fellDay'],q['finds'],q['prevOwner']=fell[r['id']]
    regs.append(q)
js='''// Practice world for the sound test copy. Everything here lives in this browser tab. It never talks to the real game.
(function () {
  const REGIONS = %s;
  const LINES = %s;
  const AI = [['g2','Adeyemi'],['g3','Lindqvist'],['g4','Vashenko'],['g5','Kaur'],['g6','Ishikawa'],['g7','Brandt'],['g8','Moreau'],['g9','Okafor']];
  const NAME = Object.fromEntries(AI), clone = x => JSON.parse(JSON.stringify(x));
  const pick = a => a[Math.floor(Math.random() * a.length)];
  const STORE = 'deadground.soundtest';
  const start = () => ({ turn:2137, day:45, id:100, mid:10, money:60000, fuel:2400, wins:0, regions:clone(REGIONS), warn:['pacific_marches'], ops:[], exps:[], log:[], msgs:[], closed:false, human:true,
    forces:{ inf:60, gren:40, snip:10, sf:6, off:6, apc:10, tank:10, drone:4, heli:4, fjet:3, bomb:1, msl:3 },
    buildings:{ barracks:2, hangar:1, motorpool:1, hq:1, depot:4, synth:1, radio:1, flak:1, silo:1 } });
  let w = null; try { w = JSON.parse(localStorage.getItem(STORE)); } catch (e) {}
  const save = () => { try { localStorage.setItem(STORE, JSON.stringify(w)); } catch (e) {} };
  const add = (text, kind, cat) => w.log.unshift({ id:++w.id, turn:w.turn, day:w.day, text, kind:kind || 'info', cat:cat || null });
  const radio = (name, mood, region) => add('Radio, Gen. ' + name + ': \\u201c' + pick(LINES[name][mood]).replace('{r}', region) + '\\u201d', 'radio');
  const msg = (from, name, ai, text) => w.msgs.unshift({ id:++w.mid, fromName:name, text, ai, mine:false, toAll:!ai, toMe:ai, toName:'Flavius Silva', at:new Date().toISOString() });
  function fill() {
    w = start();
    AI.forEach(([id, n], i) => ['took','held','lost'].forEach((m, j) => { if ((i + j) %% 3 === 0) radio(n, m, 'Gulf Corridor'); }));
    add('You took command of seat 1. This is the practice world for the sound test.', 'info');
    save();
  }
  if (!w || !w.regions) fill();
  const mine = r => r.owner === 'me';
  const SCENES = {
    lost:['We lost ground', () => { add('Gen. Kaur took Gulf Corridor from you.', 'bad', 'attacked'); radio('Kaur', 'took', 'Gulf Corridor'); }],
    held:['They attacked and we held', () => { add('Gen. Vashenko\\u2019s attack on Atlantic Rim was thrown back. Your garrison took casualties.', 'info', 'attacked'); radio('Vashenko', 'lost', 'Atlantic Rim'); }],
    win:['Our attack won', () => { add('Assault on Iron Marches succeeded. Region taken, 310 CV detached as garrison. Loot $1,900. Losses 6 infantry.', 'good', 'battle'); radio('Lindqvist', 'lost', 'Iron Marches'); }],
    fail:['Our attack failed', () => { add('Ground assault on Tessarine Plain failed. Losses 14 infantry. Garrison holds at 700 CV.', 'bad', 'battle'); radio('Brandt', 'held', 'Tessarine Plain'); }],
    strike:['Air campaign results', () => add('Air campaign over Sand Sea Dominion cut the garrison to 610 CV. Losses 1 drones.', 'good', 'battle')],
    ready:['New troops ready', () => add('10 \\u00d7 Infantry entered service.', 'good', 'ready')],
    exp:['Expedition comes back', () => add('Expedition debrief, Sahel Dust Belt: $1,500 in bullion and hard currency out of a bank vault. Team is home. 1 find(s) left on the site. +4 power points.', 'good', 'expedition')],
    broke:['Treasury runs dry', () => add('Treasury empty. 3 element(s) sold for scrap to cover upkeep.', 'bad', 'treasury')],
    wind:['Contamination heading for us', () => add('Wind shift reported over Pacific Marches, which is yours. Contamination expected by the end of tomorrow.', 'bad', 'ground')],
    dead:['Region lost to the dead ground', () => add('Field report, Cape Reserve: The furnaces at Cape Reserve went cold at dawn. You have lost it. It is dead ground now, and a site your special forces can search.', 'bad', 'ground')],
    taken:['Officer captured', () => add('Gen. Ishikawa\\u2019s special forces lifted one of your officers out of headquarters overnight \\u2014 a colonel. Demand: $2,400.', 'bad', 'attacked')],
    half:['Halfway report', () => add('Halfway point. Day 60 of 120. Most ground held: 1. Gen. Flavius Silva, 5 regions. You are in 1st place with 5 regions, out in front.', 'info')],
    lots:['A lot at once', () => ['ready','exp','win','held','lost'].forEach(k => SCENES[k][1]())],
    aimsg:['Taunt from Gen. Moreau', () => msg('g8', 'Moreau', true, pick(LINES.Moreau.took).replace('{r}', 'Gulf Corridor'))],
    okafor:['Taunt from Gen. Okafor', () => msg('g9', 'Okafor', true, pick(LINES.Okafor.took).replace('{r}', 'Andine Shelf'))],
    human:['Message from a real player', () => msg('h', 'Test Player', false, 'I am coming for your border. Sleep well.')],
    quiet:['Quiet night, clears the news', () => { w.log.forEach(l => { l.turn = Math.min(l.turn, w.turn - 60); }); w.quiet = true; }],
    over:['Season ends', () => add('Season closed. Rankings published, holdings wiped.', 'info', 'season')]
  };
  function resolve() {
    const now = Date.now(); let any = false;
    w.ops = w.ops.filter(o => { if (o.done > now) return true; any = true;
      const win = o.mission !== 'assault' || w.wins++ %% 2 === 0, r = w.regions.find(x => x.id === o.targetId), foe = NAME[r.owner];
      if (o.mission === 'assault' && win) add('Assault on ' + r.name + ' succeeded. Region taken, 200 CV detached as garrison. Loot $1,200. Losses 4 infantry.', 'good', 'battle');
      else if (o.mission === 'assault') add('Ground assault on ' + r.name + ' failed. Losses 9 infantry. Garrison holds at ' + r.def + ' CV.', 'bad', 'battle');
      else if (o.mission === 'missile') add(o.rounds + ' round(s) on ' + r.name + '. Garrison ' + r.def + ' to ' + Math.round(r.def * .6) + ' CV. Rounds expended.', 'good', 'battle');
      else add({ raid:'Raid on ', airstrike:'Air campaign over ', siege:'Siege of ', helo:'Helicopter raid on ' }[o.mission] + r.name + ' went to plan. Losses 1 infantry.', 'good', 'battle');
      if (foe) radio(foe, win ? 'lost' : 'held', r.name);
      return false; });
    w.exps = w.exps.filter(x => { if (x.done > now) return true; any = true; w.forces.sf++; SCENES.exp[1](); return false; });
    if (any) save();
  }
  const fail = t => { const e = new Error(t); e.status = 400; throw e; };
  window.DG_TEST = {
    async notify() { return { prefs:{}, email:'', verified:false, status:'Notifications are not part of the sound test.' }; },
    async api(action, b) {
      resolve();
      if (action === 'state') return clone({ turn:w.turn, day:w.day, turnsPerDay:48, seasonDays:120, turnMinutes:30, closed:false, worldNo:0,
        startedAt:new Date(Date.now() - (w.turn - 1) * 1800000 - 600000).toISOString(),
        me:{ id:'me', name:'Flavius Silva', seat:1, money:w.money, fuel:w.fuel, points:260, spent:0, forces:w.forces, buildings:w.buildings, queue:[], ops:w.ops, exps:w.exps, prisoners:[], taken:[], spied:{}, allies:[], broken:[], offers:[] },
        regions:w.regions, spreadWarn:w.warn, nextSpread:50,
        generals:[{ id:'me', seat:1, name:'Flavius Silva', ai:false }, ...AI.map(([id, name], i) => ({ id, seat:i + 2, name, ai:true, temper:'Practice opponent.' }))].map(g => ({ ...g, regions:w.regions.filter(r => r.owner === g.id).length, score:200 })),
        dispatches:w.log.slice(0, 120), messages:w.msgs.slice(0, 60) });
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
  try { localStorage.setItem('deadground.key', 'soundtest'); } catch (e) {}

  // The test controls sit above the game.
  function panel() {
    if (document.getElementById('st-panel') || !document.getElementById('console-body')) return;
    const p = document.createElement('section'); p.id = 'st-panel'; p.setAttribute('aria-labelledby', 'st-h');
    p.style.cssText = 'background:#10202c;color:#e8e0d6;padding:16px 20px;border-bottom:2px solid #5f9fe8;font:14px/1.55 sans-serif';
    const el = (t, txt, parent) => { const e = document.createElement(t); if (txt) e.textContent = txt; (parent || p).appendChild(e); return e; };
    const btn = (label, fn, parent) => { const b = el('button', label, parent); b.type = 'button'; b.style.cssText = 'margin:4px 8px 4px 0;padding:9px 13px;font:13px sans-serif;background:#1f2a38;color:#cfe3fb;border:1px solid #5f9fe8;cursor:pointer'; b.onclick = fn; return b; };
    const h = el('h2', 'Sound test controls'); h.id = 'st-h'; h.style.cssText = 'font-size:17px;margin:0 0 6px';
    el('p', 'This is a practice world. Nothing here touches World 1 or your real army. Press a button to make something happen, and the game reacts within about two seconds.').style.margin = '0 0 8px';
    const ul = el('ul'); ul.style.cssText = 'list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap';
    const st = document.createElement('p'); st.setAttribute('role', 'status'); st.style.cssText = 'margin:8px 0 0;min-height:21px;color:#c49b2f';
    Object.keys(SCENES).forEach(k => btn(SCENES[k][0], () => { SCENES[k][1](); save(); st.textContent = ''; setTimeout(() => { st.textContent = k === 'quiet' ? 'News cleared.' : 'Done.'; if (k === 'quiet') location.reload(); }, 50); }, el('li', '', ul)));
    btn('Come back tomorrow: reload with fresh news', () => { SCENES.lots[1](); save(); location.reload(); }, el('li', '', ul));
    btn('Start the practice world over', () => { localStorage.removeItem(STORE); Object.keys(localStorage).filter(k => /^deadground\\.seen/.test(k)).forEach(k => localStorage.removeItem(k)); location.reload(); }, el('li', '', ul));
    p.appendChild(st);
    document.body.insertBefore(p, document.body.firstChild);
    document.title = 'Dead Ground sound test';
  }
  setInterval(panel, 500);
})();
''' % (json.dumps(regs),json.dumps(L,ensure_ascii=False))
open('/home/claude/deadgroundlive/sound-test.js','w').write(js)
