import json,re,sys
P='/home/claude/deadgroundlive/index.html'
import subprocess
src=subprocess.run(['git','-C','/home/claude/deadgroundlive','show','76c9d84:index.html'],capture_output=True,check=True).stdout.decode()
L=src.split('\n'); k=max(range(len(L)),key=lambda i:len(L[i]) if L[i].startswith('"<!DOCTYPE') else 0)
t=json.loads(L[k])
def rep(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(c,a[:90]); t=t.replace(a,b)
MONO="font-family:'Courier Prime',monospace; "
BTN=MONO+"font-size:11px; letter-spacing:0.08em; text-transform:uppercase; padding:9px 14px; cursor:pointer; background:#1f2a38; color:#9fc6f2; border:1px solid #3b5670"
SM=MONO+"font-size:10.5px; letter-spacing:0.08em; text-transform:uppercase; padding:5px 10px; background:#1f2a38; color:#9fc6f2; border:1px solid #3b5670; cursor:pointer"
def play(v): return ('<sc-if value="{{ %s.clip }}" hint-placeholder-val="{{ false }}"><button type="button" onClick="{{ %s.onPlay }}" aria-label="{{ %s.playAria }}" style="flex:0 0 auto; align-self:flex-start; %s">{{ %s.playLabel }}</button></sc-if>'%(v,v,v,SM,v))
# --- officer, top of the situation report
h='01 — Situation report</h2>\n'
HEAD=MONO+"font-size:11px; letter-spacing:0.14em; text-transform:uppercase"
rep(h,h+'''
              <section aria-labelledby="brief-h" style="border:1px solid #4a3c2e; border-left:3px solid #c49b2f; background:#1a1511; padding:18px 20px; display:flex; flex-direction:column; gap:12px">
                <h3 id="brief-h" style="margin:0; '''+HEAD+'''; color:#c49b2f">Officer\u2019s briefing</h3>
                <sc-if value="{{ canBrief }}" hint-placeholder-val="{{ true }}"><button type="button" onClick="{{ onBrief }}" style="align-self:flex-start; '''+BTN+'''">{{ briefLabel }}</button></sc-if>
                <sc-if value="{{ briefMuted }}" hint-placeholder-val="{{ false }}"><p style="margin:0; font-size:14px; line-height:1.55; color:#b3a698">Voices are off. Turn them on in the sound settings to hear your briefing.</p></sc-if>
                <sc-if value="{{ hasDirect }}" hint-placeholder-val="{{ false }}">
                <h4 style="margin:4px 0 0; '''+HEAD+'''; color:#9a8d7f">Direct messages from real players</h4>
                <ul style="list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:8px">
                  <sc-for list="{{ directItems }}" as="d" hint-placeholder-count="1">
                    <li style="font-size:14px; line-height:1.55; color:#e8e0d6; overflow-wrap:anywhere"><span style="'''+MONO+'''color:#c49b2f">{{ d.head }}:</span> {{ d.text }}</li>
                  </sc-for>
                </ul>
                </sc-if>
              </section>
''')
# --- dispatches
a='''                        <span style="{{ l.style }}">{{ l.text }}</span>
'''
rep(a,a+'                        '+play('l')+'\n')
a='{{ m.head }}:</span> {{ m.text }}</li>'
rep(a,'{{ m.head }}:</span> {{ m.text }} '+play('m')+'</li>')
a='''color:#e8e0d6; text-wrap:pretty">{{ m.text }}</p>
'''
rep(a,a+'                        '+play('m')+'\n')
# --- geiger
a='''<button type="button" sc-camel-on-click="{{ x.onRun }}" aria-label="{{ x.btnLabel }}, {{ x.name }}."'''
rep(a,'''<sc-if value="{{ hasSound }}" hint-placeholder-val="{{ true }}"><button type="button" onClick="{{ x.onGeiger }}" aria-label="Geiger reading, {{ x.name }}" style="align-self:flex-start; '''+SM+'''">Geiger reading</button></sc-if>
                        '''+a)
a='''line-height:1.55; color:#b3a698; text-wrap:pretty">{{ c.state }}</p>
'''
rep(a,a+'''                        <sc-if value="{{ hasSound }}" hint-placeholder-val="{{ true }}"><button type="button" onClick="{{ c.onGeiger }}" aria-label="Geiger reading, {{ c.name }}" style="align-self:flex-start; '''+SM+'''">Geiger reading</button></sc-if>
''')
# --- settings
def row(k,label):
    return f'''
                  <div style="display:flex; flex-wrap:wrap; gap:8px 18px; align-items:center">
                    <label style="display:flex; gap:10px; align-items:center; font-size:14px; color:#e8e0d6; cursor:pointer; min-width:210px">
                      <input type="checkbox" checked="{{{{ snd_{k}On }}}}" onChange="{{{{ snd_{k}Toggle }}}}" style="width:18px; height:18px; accent-color:#c49b2f">
                      <span>{label}</span>
                    </label>
                    <label for="snd-{k}" style="font-size:13px; color:#b3a698">{label} volume</label>
                    <select id="snd-{k}" value="{{{{ snd_{k}Vol }}}}" onChange="{{{{ snd_{k}Set }}}}" style="padding:7px 9px; background:#0c0a08; color:#e8e0d6; border:1px solid #4a3c2e; {MONO}font-size:13px">
                      <sc-for list="{{{{ volumes }}}}" as="o" hint-placeholder-count="10"><option value="{{{{ o.id }}}}">{{{{ o.label }}}}</option></sc-for>
                    </select>
                  </div>'''
a='''              <section aria-labelledby="alerts-h" '''
rep(a,'''              <sc-if value="{{ hasSound }}" hint-placeholder-val="{{ true }}">
              <section aria-labelledby="sound-h" style="border:1px solid #33291f; background:#1a1613; padding:16px 18px; display:flex; flex-direction:column; gap:12px">
                <h3 id="sound-h" style="margin:0; '''+MONO+'''font-size:11px; letter-spacing:0.14em; text-transform:uppercase; color:#9a8d7f">Sound</h3>
                <button type="button" aria-expanded="{{ soundExpanded }}" aria-controls="sound-body" onClick="{{ onToggleSound }}" style="align-self:flex-start; '''+BTN+'''">{{ soundBtnLabel }}</button>
                <sc-if value="{{ soundOpen }}" hint-placeholder-val="{{ false }}">
                <div id="sound-body" style="display:flex; flex-direction:column; gap:14px">
                  <p style="margin:0; font-size:13px; line-height:1.55; color:#b3a698; text-wrap:pretty">Effects play when you give an order, when a message comes in, and when there is news from the front. Your officer calls out your orders, your attacks, your covert missions, your expeditions and how they end. The generals only speak when you press Play. The background is wind and faint radio static, and it stays off until you turn it on.</p>'''
 +row('fx','Effects')+row('voice','Voices')+row('bg','Background')+'''
                </div>
                </sc-if>
              </section>
              </sc-if>

'''+a)
# --- logic
rep("this.idOf = {}; this.nameOf = {};\n  }","this.idOf = {}; this.nameOf = {};\n    this.snd = (typeof window !== 'undefined' && window.DGSound) || null;\n  }")
rep("async run(action, body, statusKey) {","async run(action, body, statusKey, ok, hold) {")
rep("this.setState({ [statusKey]: r.status || 'Done.' }); }\n","""
      const no = this._runNo = this._runNo || {}, n = no[statusKey] = (no[statusKey] || 0) + 1, show = () => { if (n === no[statusKey]) this.setState({ [statusKey]: r.status || 'Done.' }); };
      const wait = hold && hold(r.status || ''); if (wait) wait.then(show); else show();
      if (ok) ok(); }\n""")
rep("this.run('launch', { mission:s.mission, targetId:t.id, alloc }, 'plannerStatus');","const mission = s.mission;\n    this.run('launch', { mission, targetId:t.id, alloc }, 'plannerStatus', () => this.snd && this.snd.order(mission));")
rep("order(kind, key, n) { this.run('order', { kind, item:key, n }, 'buildStatus'); }","order(kind, key, n) { this.run('order', { kind, item:key, n }, 'buildStatus', () => this.snd && this.snd.ordered(key)); }")
rep("buyFuel(n) { this.run('buyFuel', { n }, 'buildStatus'); }","buyFuel(n) { this.run('buyFuel', { n }, 'buildStatus', () => this.snd && this.snd.ordered('fuel')); }")
rep("this.run('spy', { target:this.idOf[name] }, 'intelStatus');","this.run('spy', { target:this.idOf[name] }, 'intelStatus', null, t => this.snd && this.snd.mission('spy', t));")
rep("this.run('covert', { op:id, target:mark }, 'intelStatus');","this.run('covert', { op:id, target:mark }, 'intelStatus', null, t => this.snd && this.snd.mission(id, t));")
for a,x in (('payRansom','t'),('ransom','p'),('interrogate','p')):
    rep("this.run('%s', { id:%s.id }, 'intelStatus')"%(a,x),"this.run('%s', { id:%s.id }, 'intelStatus', null, m => this.snd && this.snd.mission('%s', m))"%(a,x,a))
for a,x,st in (('decon','{ regionId:id }','deadStatus'),('demolish','{ item:key }','buildStatus'),('invite','{ target:this.idOf[name] }','blocStatus'),('breakPact','{ target:this.idOf[name] }','blocStatus')):
    rep("this.run('%s', %s, '%s');"%(a,x,st),"this.run('%s', %s, '%s', null, m => this.snd && this.snd.mission('%s', m));"%(a,x,st,a))
rep("launchExpedition(id) { this.run('expedition', { siteId:id }, 'deadStatus'); }","""launchExpedition(id) {
    const r = this.state.regions.find(x => x.id === id);
    this.run('expedition', { siteId:id }, 'deadStatus', () => this.snd && r && this.snd.expedition(this.snd.geigerLevel(this.siteTier(r))));
  }""")
rep("    const msgs = v.messages || [];\n","""    // News for the ears: whatever landed since the last visit, or since the last check while the page is open.
    const had = first ? seen : (this._topLog || 0);
    const fresh = had ? log.filter(l => l.id > had) : [];
    this._news = first ? fresh : [...fresh, ...(this._news || [])];
    if (log.length) this._topLog = Math.max(this._topLog || 0, log[0].id);
    if (fresh.length && this.snd) this.snd.news(fresh);
    const msgs = v.messages || [];
    // Direct messages that landed since the last visit are marked new for as long as the page stays open.
    let seenMsg = this._topMsg; if (first) { try { seenMsg = Number(window.localStorage.getItem('deadground.seenmsg.' + me.id) || 0); } catch (e) { seenMsg = 0; } this._newMsg = new Set(); }
    msgs.forEach(m => { if (m.id > (seenMsg || 0) && !m.mine) this._newMsg.add(m.id); });
    this._topMsg = msgs.reduce((a, m) => Math.max(a, Number(m.id) || 0), Number(seenMsg) || 0);
    try { window.localStorage.setItem('deadground.seenmsg.' + me.id, String(this._topMsg)); } catch (e) {}
""")
rep("  messageAlert(m) {\n    return;\n","  messageAlert(m) {\n    if (this.snd) this.snd.message();\n    return;\n")
rep("    this._seenLog = this.state.log;\n    this._wake","    this._seenLog = this.state.log;\n    if (this.snd) this._sndOff = this.snd.onChange(() => this.setState({ sndTick:(this.state.sndTick || 0) + 1 }));\n    this._wake")
rep("componentWillUnmount() { ","componentWillUnmount() { if (this._sndOff) this._sndOff(); ")
rep("  // ---- alerts ----\n","""  // ---- sound ----
  // The short version of the dispatches, spoken only: the last day, plus anything since the last visit. Ground, prisoners and what needs a decision.
  briefing() {
    const s = this.state, since = s.turn - this.tpd(), fresh = new Set((this._news || []).map(l => l.id));
    const news = (s.log || []).filter(l => l.turn >= since || fresh.has(l.id)).slice().reverse();
    const idOf = n => { const r = (s.regions || []).find(x => x.name === n); return r ? r.id : null; };
    const named = t => (s.regions || []).find(r => t.indexOf(r.name) >= 0);
    const ground = {}, held = [], warn = [], takers = [], clips = [];
    let caught = 0, broke = false, half = false, over = false;
    news.forEach(l => { const t = l.text; let m;
      if (l.kind === 'radio') return;
      if (m = /^Assault on (.+?) succeeded\\. Region taken/.exec(t)) { delete ground[m[1]]; ground[m[1]] = { how:'gained' }; }
      else if (m = /^(.+?) took (.+?) from you\\./.exec(t)) { delete ground[m[2]]; ground[m[2]] = { how:'lost', by:m[1] }; }
      else if ((m = /^Field report, (.+?): /.exec(t)) && /You have lost it\\./.test(t)) { delete ground[m[1]]; ground[m[1]] = { how:'dead' }; }
      else if (l.cat === 'attacked' && (m = / on (.+?) was thrown back/.exec(t))) { if (held.indexOf(m[1]) < 0) held.push(m[1]); }
      else if (/^Prisoner taken at |^Kidnap officer against .+ succeeded\\./.test(t)) caught++;
      else if (m = /^(.+?)(?:\u2019s special forces (?:lifted|kidnapped)| took) one of your officers/.exec(t)) takers.push(m[1]);
      else if (/^Treasury empty/.test(t)) broke = true;
      else if (/, which is yours/.test(t)) { const r = named(t); if (r && r.owner === 'you' && (r.contamDay || (s.spreadWarn || []).indexOf(r.id) >= 0) && warn.indexOf(r.name) < 0) warn.push(r.name); }
      else if (/^Halfway point\\./.test(t)) half = true;
      else if (l.cat === 'season' && /^Season closed/.test(t)) over = true; });
    const say = (clip, names) => { clips.push(clip); (names || []).slice(0, 4).forEach(n => { const id = idOf(n); if (id) clips.push('region_' + id); }); if ((names || []).length > 4) clips.push('brief_more'); };
    const of = how => Object.keys(ground).filter(n => ground[n].how === how).reverse();
    const lost = of('lost'), dead = of('dead'), gained = of('gained');
    if (over) { say('officer_season_over'); }
    if (lost.length) { say('brief_lost', lost); }
    if (dead.length) { say('brief_dead', dead); }
    if (gained.length) { say('brief_gained', gained); }
    if (held.length) { say('officer_held'); }
    // Only while there is still something to do about it.
    const mine = Math.min(takers.length, (s.taken || []).length), got = Math.min(caught, (s.prisoners || []).length);
    if (mine) { say(mine === 1 ? 'officer_officer_taken' : 'brief_takens'); }
    if (got) { say(got === 1 ? 'brief_caught' : 'brief_caughts'); }
    if (broke) { say('officer_treasury_empty'); }
    if (warn.length) { say('brief_contam', warn); }
    if (half) { say('officer_halfway'); }
    const cut = Date.now() - 3 * 86400000;
    const direct = (s.msgs || []).filter(m => m.toMe && !m.ai && !m.mine && new Date(m.at).getTime() > cut).slice(0, 5);
    const fresh2 = direct.filter(m => this._newMsg && this._newMsg.has(m.id)).length;
    if (fresh2) say(fresh2 === 1 ? 'brief_msg' : 'brief_msgs');
    const words = clips.length ? ['brief_open', ...clips, 'brief_rest'] : ['brief_quiet', 'brief_rest'];
    return { clips:words,
      direct:direct.map(m => ({ head:(this._newMsg && this._newMsg.has(m.id) ? 'New, ' : '') + 'Gen. ' + m.fromName + ', ' + new Date(m.at).toLocaleString('en-US', { weekday:'short', hour:'numeric', minute:'2-digit' }), text:m.text })) };
  }
  playable(id, clip, who) {
    if (!this.snd || !clip) return { clip:false };
    const on = this.snd.speaking(id);
    return { clip:true, playLabel: on ? 'Stop' : 'Play', playAria:(on ? 'Stop Gen. ' : 'Play Gen. ') + who, onPlay:() => this.snd.speak(id, [clip]) };
  }
  soundVals() {
    const snd = this.snd, s = this.state;
    const b = this.briefing(), brief = { canBrief:false, briefMuted:false, directItems:b.direct, hasDirect:b.direct.length > 0 };
    if (!snd) return { ...brief, hasSound:false, volumes:[] };
    const p = snd.prefs(), out = { ...brief,
      hasSound:true, soundOpen:!!s.soundOpen, soundExpanded: s.soundOpen ? 'true' : 'false',
      soundBtnLabel: s.soundOpen ? 'Hide sound settings' : 'Show sound settings',
      onToggleSound: () => this.setState({ soundOpen: !this.state.soundOpen }),
      canBrief:p.voiceOn, briefMuted:!p.voiceOn, briefLabel: snd.speaking('officer') ? 'Stop' : 'Hear your briefing',
      onBrief: () => snd.speak('officer', this.briefing().clips),
      volumes: [10,9,8,7,6,5,4,3,2,1].map(n => ({ id:String(n), label:String(n) })) };
    ['fx','voice','bg'].forEach(k => {
      out['snd_' + k + 'On'] = p[k + 'On']; out['snd_' + k + 'Vol'] = String(p[k]);
      out['snd_' + k + 'Toggle'] = () => snd.set(k + 'On', !snd.prefs()[k + 'On']);
      out['snd_' + k + 'Set'] = e => snd.set(k, Number(e.target.value));
    });
    return out;
  }

  // ---- alerts ----
""")
rep("      log: s.log.map(l => ({ stamp:","      ...this.soundVals(),\n      log: s.log.map((l, i) => ({ ...(() => { const r = this.snd && this.snd.radioIn(l.text); return this.playable('d' + (l.id || i), r && r.clip, r && r.general); })(), stamp:")
rep("        return { id:String(m.id),\n","        return { ...this.playable('m' + m.id, this.snd && m.ai && this.snd.lineFor(m.fromName, m.text), m.fromName), id:String(m.id),\n")
rep("latestFeed: (s.msgs || []).slice(0, 8).map(m => ({ head:","latestFeed: (s.msgs || []).slice(0, 8).map(m => ({ ...this.playable('f' + m.id, this.snd && m.ai && this.snd.lineFor(m.fromName, m.text), m.fromName), head:")
rep("          onRun:() => this.launchExpedition(r.id) };","          onGeiger:() => this.snd && this.snd.geiger(this.snd.geigerLevel(tier)),\n          onRun:() => this.launchExpedition(r.id) };")
rep("        return { name:r.name, holder: r.owner","        return { onGeiger:() => this.snd && this.snd.geiger(r.contamDay ? 'medium' : 'low'), name:r.name, holder: r.owner")
rep("if (!first && lastMsg !== null) msgs.filter(m => m.id > lastMsg &&","if (!first) msgs.filter(m => m.id > (lastMsg || 0) &&")
# --- get started guide (replaces the first-week trainer, which went by the world's day and not the player's)
a=t.index('              <sc-if value="{{ showOpening }}"'); b=t.index('              <sc-if value="{{ seasonOver }}"')
t=t[:a]+t[b:]
a=t.index("      showOpening: this.day() <= 7"); b=t.index("      hasPending: pendingCount > 0,")
t=t[:a]+t[b:]
GUIDE="""
              <sc-if value="{{ gsShow }}" hint-placeholder-val="{{ false }}">
              <section aria-labelledby="gs-h" style="border:1px solid #3b5670; border-left:3px solid #8fbdf0; background:#111a24; padding:18px 20px; display:flex; flex-direction:column; gap:14px">
                <h3 id="gs-h" style="margin:0; """+HEAD+"""; color:#8fbdf0">Get started</h3>
                <p style="margin:0; font-size:14.5px; line-height:1.6; color:#e8e0d6; text-wrap:pretty">{{ gsIntro }}</p>
                <sc-if value="{{ gsOpen }}" hint-placeholder-val="{{ true }}">
                <ol style="list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:10px">
                  <sc-for list="{{ gsSteps }}" as="g" hint-placeholder-count="5">
                    <li style="{{ g.style }}">
                      <h4 style="margin:0; font-size:15px; font-weight:600; color:{{ g.color }}">{{ g.title }}</h4>
                      <sc-if value="{{ g.now }}" hint-placeholder-val="{{ false }}">
                        <p style="margin:0; font-size:14px; line-height:1.6; color:#e8e0d6; text-wrap:pretty">{{ g.text }}</p>
                        <div style="display:flex; flex-wrap:wrap; gap:10px">
                          <sc-if value="{{ g.btn }}" hint-placeholder-val="{{ false }}"><button type="button" onClick="{{ g.onBtn }}" style=\""""+BTN+"""\">{{ g.btn }}</button></sc-if>
                          <sc-if value="{{ g.alt }}" hint-placeholder-val="{{ false }}"><button type="button" onClick="{{ g.onAlt }}" style=\""""+SM+"""\">{{ g.alt }}</button></sc-if>
                        </div>
                      </sc-if>
                    </li>
                  </sc-for>
                </ol>
                </sc-if>
                <p role="status" aria-live="polite" style="margin:0; """+MONO+"""font-size:13px; line-height:1.5; color:#c49b2f">{{ guideStatus }}</p>
                <button type="button" aria-expanded="{{ gsWordsExp }}" aria-controls="gs-words" onClick="{{ onGsWords }}" style="align-self:flex-start; """+SM+"""">Words to know</button>
                <sc-if value="{{ gsWords }}" hint-placeholder-val="{{ false }}">
                <ul id="gs-words" style="margin:0; padding:0 0 0 20px; display:flex; flex-direction:column; gap:7px">
                  <sc-for list="{{ gsWordList }}" as="w" hint-placeholder-count="6"><li style="font-size:14px; line-height:1.55; color:#b3a698">{{ w.text }}</li></sc-for>
                </ul>
                </sc-if>
                <button type="button" onClick="{{ onGsHide }}" style="align-self:flex-start; """+SM+"""">{{ gsHideLabel }}</button>
              </section>
              </sc-if>
              <sc-if value="{{ gsTucked }}" hint-placeholder-val="{{ false }}"><button type="button" onClick="{{ onGsShow }}" style="align-self:flex-start; """+BTN+"""">Show the get started guide</button></sc-if>
"""
rep(h,h+GUIDE)
a='Season rules</h2>\n'
rep(a,a+"""
              <button type="button" onClick="{{ onGsShow }}" style="align-self:flex-start; """+BTN+"""">Open the get started guide</button>
""")
rep("['buildStatus','plannerStatus',","['guideStatus','buildStatus','plannerStatus',")
rep("  playable(id, clip, who) {",r"""  // ---- get started ----
  gsLoad() { if (!this._gs) { try { this._gs = JSON.parse(window.localStorage.getItem('deadground.start.' + this.state.myId) || '{}'); } catch (e) { this._gs = {}; } } return this._gs; }
  gsSave(o) { const g = this.gsLoad(); if (!Object.keys(o).some(k => g[k] !== o[k])) return;
    Object.assign(g, o); try { window.localStorage.setItem('deadground.start.' + this.state.myId, JSON.stringify(g)); } catch (e) {} }
  // Odds the server will give this force: the same sum as the resolver preview.
  gsOdds(alloc, def) {
    const f = this.state.forces, atk = this.composition(alloc).effective * (1 + Math.min(Math.min(f.off, this.caps().officers) * 0.04, 0.24)) * (1 + this.power() * 0.02);
    return atk > 0 ? Math.max(0.03, Math.min(0.96, atk / (atk + def))) : 0;
  }
  // The best next move for a small army: attack if it is a good bet, order armour if that makes it one, or wear them down first.
  gsPlan() {
    const s = this.state, caps = this.caps(), GOOD = 0.62, ai = new Set(this.rivals().filter(r => r.ai).map(r => r.name));
    const near = this.adjacentToMe().filter(r => r.owner === 'neutral' || ai.has(r.owner)).sort((a, b) => a.def - b.def);
    if (!near.length) return { kind:'none' };
    const army = () => { const a = {}; let fuel = s.fuel;
      UNITS.forEach(u => { let n = s.forces[u.key] || 0; if (!u.cv || u.key === 'msl' || !n) return; if (u.house === 'air' && this.headcount('air') > caps.air) return;
        if (u.fuel) { n = Math.min(n, Math.floor(fuel / u.fuel)); fuel -= n * u.fuel; } if (n > 0) a[u.key] = n; }); return a; };
    const have = army(), worth = r => r.cash + r.fuel * 10, odds = (r, a, siege) => this.gsOdds(a, r.def * (siege ? 0.5 : 1));
    const good = near.filter(r => odds(r, have) >= GOOD).sort((a, b) => worth(b) - worth(a) || a.def - b.def)[0];
    if (good) return { kind:'attack', mission:'assault', r:good, alloc:have, p:odds(good, have) };
    const r = near[0], coming = {}; let bed = 0;
    (s.queue || []).forEach(q => { if (q.kind === 'unit') { coming[q.key] = (coming[q.key] || 0) + q.n; const u = UNITS.find(x => x.key === q.key); if (u && u.house === 'vehicles') bed += q.n; } });
    const plus = o => { const a = Object.assign({}, have); Object.keys(o).forEach(k => { a[k] = (a[k] || 0) + o[k]; }); return a; };
    const later = plus(coming), wait = Object.keys(coming).length ? Math.max(...s.queue.filter(q => q.kind === 'unit').map(q => q.left)) : 0;
    if (wait && (odds(r, later) >= GOOD || odds(r, later, true) >= GOOD)) return { kind:'wait', r, left:wait };
    const keep = Math.max(1000, -this.economy().net * 5), unit = UNITS.find(u => u.key === 'apc');
    const max = Math.max(0, Math.min(caps.vehicles - this.headcount('vehicles') - bed, Math.floor((s.money - keep) / this.price(unit.cost, 1))));
    for (const siege of [false, true]) {
      if (siege && odds(r, have, true) >= GOOD) return { kind:'attack', mission:'siege', r, alloc:have, p:odds(r, have, true) };
      for (let n = 1; n <= max; n++) { const p = odds(r, plus({ apc:(coming.apc || 0) + n }), siege); if (p >= GOOD + 0.02) return { kind:'buy', r, n, p, now:odds(r, have, siege), siege, cost:this.price(unit.cost, n) }; }
    }
    if (max > 0 && !wait) { const p = odds(r, plus({ apc:max }), true); if (p > 0.5) return { kind:'buy', r, n:max, p, now:odds(r, have, true), siege:true, cost:this.price(unit.cost, max) }; }
    return wait ? { kind:'wait', r, left:wait } : { kind:'save', r };
  }
  gsAttack(plan) {
    this.run('launch', { mission:plan.mission, targetId:plan.r.id, alloc:plan.alloc }, 'guideStatus', () => { this.gsSave({ attacked:true }); if (this.snd) this.snd.order(plan.mission); });
  }
  gsMove(first) {
    const s = this.state, plan = this.gsPlan(), pct = p => Math.round(p * 100) + '%', r = plan.r, who = r && (r.owner === 'neutral' ? 'Nobody owns it yet' : 'Gen. ' + r.owner + ' holds it');
    const alone = this.mine().length === 1 ? ' It is safe to send everyone. Your last region can never be taken from you.' : '';
    const self = { alt:'Set it up myself', onAlt:() => { if (r) this.setState({ targetId:r.id, mission:plan.mission || 'assault' }); this.goTab('planner'); } };
    const pays = r && (r.cash ? ' It pays ' + fmt(r.cash) + ' a day.' : r.fuel ? ' It makes ' + r.fuel + ' fuel a day.' : ' It pays nothing, but it opens the way to more ground.');
    if (plan.kind === 'attack' && plan.mission === 'assault') return { ...self, text:(first ? 'Your weakest neighbor worth taking is ' : 'Your best target right now is ') + r.name + '. ' + who + '.' + pays + ' Send your whole army and your odds are about ' + pct(plan.p) + '. The attack takes ' + this.clockWords(16) + '.' + alone,
      btn:'Attack ' + r.name + ' now', onBtn:() => this.gsAttack(plan) };
    if (plan.kind === 'attack') return { ...self, text:r.name + ' is your weakest neighbor, but it is too strong to take in one go. ' + who + '. Surround it first. A siege cuts its defenders almost in half. Your odds are about ' + pct(plan.p) + ', and it takes ' + this.clockWords(32) + '. After that, you attack and take it.' + alone,
      btn:'Lay siege to ' + r.name + ' now', onBtn:() => this.gsAttack(plan) };
    if (plan.kind === 'buy') return { text:'Your weakest neighbor is ' + r.name + (plan.siege ? '. It is too strong to take in one go, so you will surround it first, and your army is a little too small even for that. Order ' : ', and your army is a little too small for it. Order ') + plan.n + ' armoured vehicle' + (plan.n === 1 ? '' : 's') + ' first. That takes your odds from ' + pct(plan.now) + ' to about ' + pct(plan.p) + '. They are ready in ' + this.clockWords(6) + ', and then this step will have your attack ready to go.',
      btn:'Order ' + plan.n + ' armoured vehicle' + (plan.n === 1 ? '' : 's') + ', ' + fmt(plan.cost), onBtn:() => this.run('order', { kind:'unit', item:'apc', n:plan.n }, 'guideStatus', () => { this.gsSave({ ordered:true }); if (this.snd) this.snd.ordered('apc'); }) };
    if (plan.kind === 'wait') return { text:'Your new troops are on the way, about ' + this.clockWords(plan.left) + ' from now. You can close the game. When they arrive, come back here and your attack will be ready to go.' };
    if (plan.kind === 'save') return { text:'Your army needs to grow before it can take ' + r.name + ', and money is tight. Let your income build for a day, then come back here. Do not put up any buildings you are not using, because each one costs you money every day.' };
    return { text:'There is nobody next to you that you can attack right now. Check the World map.', btn:'Open the World map', onBtn:() => this.goTab('world') };
  }
  clockWords(turns) {
    const m = turns * Number(this.props.turnMinutes ?? 30);
    if (m < 60) return m + ' minutes';
    const h = Math.round(m / 30) / 2; return h < 48 ? h + (h === 1 ? ' hour' : ' hours') : Math.round(h / 24) + ' days';
  }
  gsSpend() {
    const s = this.state, u = UNITS.find(x => x.key === 'gren'), queued = (s.queue || []).filter(q => q.kind === 'unit').reduce((a, q) => { const x = UNITS.find(y => y.key === q.key); return a + (x && x.house === 'troops' ? q.n * x.size : 0); }, 0);
    const keep = Math.max(1500, -this.economy().net * 6);
    return Math.max(0, Math.min(15, Math.floor((this.caps().troops - this.headcount('troops') - queued) / u.size), Math.floor((s.money - keep) / this.price(u.cost, 1))));
  }
  gsVals() {
    const s = this.state, g = this.gsLoad(), held = this.mine().length, log = s.log || [];
    // Someone who already holds ground and never saw the guide does not need it.
    if (!g.seen && !g.done) this.gsSave(held >= 2 || s.over ? { done:true } : { seen:true });
    const fought = log.some(l => l.cat === 'battle'), op = (s.ops || [])[0];
    if (op || fought) this.gsSave({ attacked:true });
    if (fought) this.gsSave({ result:true });
    if ((s.queue || []).some(q => q.kind === 'unit') || log.some(l => l.cat === 'ready')) this.gsSave({ ordered:true });
    if (s.pushState === 'on' || (s.ntEmail && s.ntVerified)) this.gsSave({ link:true });
    const won = held >= 2, e = this.economy(), list = [], n = this.gsSpend();
    list.push({ name:'Launch your first attack', done:g.attacked || won, make:() => this.gsMove(true) });
    list.push({ name:'Order more troops while you wait', done:g.ordered || g.skipTroops, make:() => n > 0
      ? { text:'Your army is out fighting, so start building the next one. Grenadiers are a good buy early on because they are cheap and use no fuel. Keep some money back, because your army costs you money every day. Right now you make ' + fmt(e.gross) + ' a day and spend ' + fmt(e.up) + '.',
          btn:'Order ' + n + ' grenadier squad' + (n === 1 ? '' : 's') + ', ' + fmt(this.price(120, n)), onBtn:() => this.run('order', { kind:'unit', item:'gren', n }, 'guideStatus', () => { this.gsSave({ ordered:true }); if (this.snd) this.snd.ordered('gren'); }), alt:'Skip this', onAlt:() => { this.gsSave({ skipTroops:true }); this.setState({ guideStatus:'Skipped.' }); } }
      : { text:'You have no spare room or money for more troops right now, so hold on to what you have. You make ' + fmt(e.gross) + ' a day and spend ' + fmt(e.up) + '.', btn:'Got it', onBtn:() => { this.gsSave({ skipTroops:true }); this.setState({ guideStatus:'Done.' }); } } });
    list.push({ name:'Make sure you can get back', done:g.link, make:() => ({ text:'There is no password in Dead Ground. Your private return link is the only way back to your army, so copy it and save it somewhere safe. You can also turn on alerts further down this page, under Notifications, so you know when your attack is over.',
      btn:'Copy my return link', onBtn:() => { const done = ok => { this.gsSave({ link:true }); this.setState({ guideStatus: ok ? 'Your return link is copied. Paste it somewhere safe.' : 'Your link could not be copied here. Use the Return link and sign out button near the top of the page.' }); };
        if (navigator.clipboard) navigator.clipboard.writeText(this.linkFor(s.name, s.key || s.resumeKey)).then(() => done(true), () => done(false)); else done(false); },
      alt:'I already saved it', onAlt:() => { this.gsSave({ link:true }); this.setState({ guideStatus:'Good.' }); } }) });
    list.push({ name:'Come back for the result', done:g.result || won, make:() => ({ text: op
      ? 'Your attack on ' + op.targetName + ' is on its way. It will be over in about ' + this.clockWords(op.left) + this.readyAt(op.left).replace(' \u00b7 ready about ', ', around ') + '. You can close the game now, because the war keeps going without you. When you come back, press Hear your briefing on this page and your officer will tell you how it went.'
      : 'Your attack is over. Press Hear your briefing on this page, or read the dispatches further down.', btn: op ? '' : 'Got it', onBtn:() => { this.gsSave({ result:true }); this.setState({ guideStatus:'' }); } }) });
    list.push({ name:'Take your second region', done:won, make:() => { if (op) return { text:'Your attack on ' + op.targetName + ' is on its way, with about ' + this.clockWords(op.left) + ' to go. Come back when it is over.' }; const m = this.gsMove(false); return { ...m, text:(/( failed\.| came up short)/.test((log.find(l => l.cat === 'battle') || {}).text || '') ? 'Your last attack did not work, and that is normal. It often leaves them weaker, so go again. ' : 'Good work. Keep the pressure on. ') + m.text }; } });
    const cur = list.findIndex(x => !x.done), all = cur < 0;
    const steps = list.map((x, i) => { const now = i === cur, d = now ? x.make() : {};
      return { btn:'', alt:'', text:'', onBtn:() => {}, onAlt:() => {}, ...d, now, title:'Step ' + (i + 1) + (x.done ? ', done: ' : now ? ', do this now: ' : ', later: ') + x.name,
        color: now ? '#e8e0d6' : '#8f8375', style:'display:flex; flex-direction:column; gap:10px; padding:' + (now ? '14px 16px; border:1px solid #3b5670; background:#0f1620' : '2px 0') }; });
    const show = (!g.done || g.reopen) && !g.hidden && !s.over;
    return { gsShow:show, gsTucked:!g.done && !!g.hidden && !s.over, gsOpen:!all, gsSteps:steps, guideStatus: all ? '' : s.guideStatus || '', _gsQuiet:show && !g.attacked,
      gsIntro: all ? 'That is the whole game. Attack, build, come back. You hold ' + held + ' regions now, and new ground is soft for the first day, so check in tomorrow. From here, take ground that pays money, make a pact on the Alliance page so you are not fighting alone, and listen to your briefing every time you come back.'
        : 'Welcome, General. You have one region and a small army. The goal is to take more regions and hold on to them until the season ends. This is a slow war on a real clock, so orders take hours. Give a few orders, close the game, and come back later. A few minutes a visit is plenty, and nobody can knock you out of the war.',
      gsWords:!!s.gsWords, gsWordsExp:s.gsWords ? 'true' : 'false', onGsWords:() => this.setState({ gsWords:!this.state.gsWords }),
      gsWordList:['Region: a piece of ground on the map. There are 24, and most of them pay you money or fuel every day.', 'Combat value, or CV: how strong an army is. More is better, and it helps to mix soldiers and vehicles.', 'Garrison: the defenders dug in at a region. You have to beat them to take it.',
        'Assault: the only attack that takes ground. A siege wears the garrison down first. A raid grabs money and leaves.', 'Turn: half an hour of real time. A day in the game is a real day.', 'Upkeep: what your army and buildings cost you every day, even when they sit still.', 'Power level, or PL: your experience. It goes up as you fight, and it unlocks spies and other secret missions.'].map(text => ({ text })),
      gsHideLabel: all || g.done ? 'Close this guide' : 'Hide this guide',
      onGsHide:() => { this.gsSave(all || g.done ? { done:true, reopen:false } : { hidden:true }); this.setState({ guideStatus:'' }); },
      onGsShow:() => { this.gsSave({ hidden:false, reopen:true }); this.goTab('situation'); } };
  }
  playable(id, clip, who) {""")
rep("      ...this.soundVals(),\n","      ...this.soundVals(), ...this.gsVals(),\n")
# keep the advice cards out of a newcomer's way until the first attack
rep("        return out.slice(0,5);\n","        return (this.gsVals()._gsQuiet ? out.filter(a => a.tag === 'Dead ground') : out).slice(0,5);\n")
TEST='--test' in sys.argv
if TEST:
    rep("  async api(action, body) {\n","  async api(action, body) {\n    if (window.DG_TEST) return window.DG_TEST.api(action, body || {});\n")
    rep("  async notifyApi(action, body) {\n","  async notifyApi(action, body) {\n    if (window.DG_TEST) return window.DG_TEST.notify(action, body || {});\n")
    rep("this._tick = setInterval(() => this.refresh(), 60000);","this._tick = setInterval(() => this.refresh(), window.DG_TEST ? 1500 : 60000);")
L[k]=json.dumps(t,ensure_ascii=False).replace('</','<\\u002F')
o='\n'.join(L)
s='  <script src="/sound.js"></script>\n'+('  <script src="/sound-test.js"></script>\n  <meta name="robots" content="noindex">\n' if TEST else '')
assert o.count('  <noscript>\n    <style>#__bundler')==1
o=o.replace('  <noscript>\n    <style>#__bundler',s+'  <noscript>\n    <style>#__bundler')
open(P,'w').write(o); print('ok',len(t))
