import json,re,sys
P='/home/claude/deadgroundlive/index.html'
import subprocess
src=subprocess.run(['git','-C','/home/claude/deadgroundlive','show','origin/main:index.html'],capture_output=True,check=True).stdout.decode()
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
                <sc-if value="{{ hasSound }}" hint-placeholder-val="{{ true }}"><button type="button" onClick="{{ onBrief }}" style="align-self:flex-start; '''+BTN+'''">{{ briefLabel }}</button></sc-if>
                <sc-if value="{{ hasBrief }}" hint-placeholder-val="{{ true }}">
                <ul style="list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:7px">
                  <sc-for list="{{ briefItems }}" as="b" hint-placeholder-count="3">
                    <li style="font-size:14px; line-height:1.55; color:#e8e0d6; text-wrap:pretty">{{ b.text }}</li>
                  </sc-for>
                </ul>
                </sc-if>
                <sc-if value="{{ noBrief }}" hint-placeholder-val="{{ false }}"><p style="margin:0; font-size:14px; line-height:1.55; color:#b3a698">Nothing urgent. The rest is in your dispatches.</p></sc-if>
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
  // The short version of the dispatches: the last day, plus anything since the last visit. Ground, prisoners and what needs a decision.
  briefing() {
    const s = this.state, since = s.turn - this.tpd(), fresh = new Set((this._news || []).map(l => l.id));
    const news = (s.log || []).filter(l => l.turn >= since || fresh.has(l.id)).slice().reverse();
    const idOf = n => { const r = (s.regions || []).find(x => x.name === n); return r ? r.id : null; };
    const named = t => (s.regions || []).find(r => t.indexOf(r.name) >= 0);
    const ground = {}, held = [], warn = [], takers = [], out = [], clips = [];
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
    if (over) { out.push('The season is closed.'); say('officer_season_over'); }
    if (lost.length) { out.push('Ground lost: ' + lost.map(n => n + ' to ' + ground[n].by).join(', ') + '.'); say('brief_lost', lost); }
    if (dead.length) { out.push('Lost to the dead ground: ' + dead.join(', ') + '.'); say('brief_dead', dead); }
    if (gained.length) { out.push('Ground gained: ' + gained.join(', ') + '.'); say('brief_gained', gained); }
    if (held.length) { out.push('Attacks we held off: ' + held.join(', ') + '.'); say('officer_held'); }
    // Only while there is still something to do about it.
    const mine = Math.min(takers.length, (s.taken || []).length), got = Math.min(caught, (s.prisoners || []).length);
    if (mine) { out.push((mine === 1 ? 'One of our officers has been taken by ' : mine + ' of our officers have been taken, by ') + Array.from(new Set(takers.slice(-mine))).join(' and ') + '. See Intelligence.'); say(mine === 1 ? 'officer_officer_taken' : 'brief_takens'); }
    if (got) { out.push(got === 1 ? 'We captured an enemy officer. See Intelligence.' : 'We captured ' + got + ' enemy officers. See Intelligence.'); say(got === 1 ? 'brief_caught' : 'brief_caughts'); }
    if (broke) { out.push('The treasury ran dry and equipment was sold.'); say('officer_treasury_empty'); }
    if (warn.length) { out.push('Contamination warning: ' + warn.join(', ') + '. See Dead ground.'); say('brief_contam', warn); }
    if (half) { out.push('The halfway report is in your dispatches.'); say('officer_halfway'); }
    const cut = Date.now() - 3 * 86400000;
    const direct = (s.msgs || []).filter(m => m.toMe && !m.ai && !m.mine && new Date(m.at).getTime() > cut).slice(0, 5);
    const fresh2 = direct.filter(m => this._newMsg && this._newMsg.has(m.id)).length;
    if (fresh2) say(fresh2 === 1 ? 'brief_msg' : 'brief_msgs');
    const words = clips.length ? ['brief_open', ...clips, 'brief_rest'] : ['brief_quiet', 'brief_rest'];
    return { items:out.map(text => ({ text })), clips:words,
      direct:direct.map(m => ({ head:(this._newMsg && this._newMsg.has(m.id) ? 'New, ' : '') + 'Gen. ' + m.fromName + ', ' + new Date(m.at).toLocaleString('en-US', { weekday:'short', hour:'numeric', minute:'2-digit' }), text:m.text })) };
  }
  playable(id, clip, who) {
    if (!this.snd || !clip) return { clip:false };
    const on = this.snd.speaking(id);
    return { clip:true, playLabel: on ? 'Stop' : 'Play', playAria:(on ? 'Stop Gen. ' : 'Play Gen. ') + who, onPlay:() => this.snd.speak(id, [clip]) };
  }
  soundVals() {
    const snd = this.snd, s = this.state;
    const b = this.briefing(), brief = { briefItems:b.items, hasBrief:b.items.length > 0, noBrief:!b.items.length, directItems:b.direct, hasDirect:b.direct.length > 0 };
    if (!snd) return { ...brief, hasSound:false, volumes:[] };
    const p = snd.prefs(), out = { ...brief,
      hasSound:true, soundOpen:!!s.soundOpen, soundExpanded: s.soundOpen ? 'true' : 'false',
      soundBtnLabel: s.soundOpen ? 'Hide sound settings' : 'Show sound settings',
      onToggleSound: () => this.setState({ soundOpen: !this.state.soundOpen }),
      briefLabel: snd.speaking('officer') ? 'Stop' : 'Hear your briefing',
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
