# Private messages, and giving and trading between allies. Works on the live page and on the test copy's page.
def apply(t):
    def rep(a,b,n=1):
        nonlocal t
        c=t.count(a); assert c==n,(c,a[:100]); t=t.replace(a,b)
    M="font-family:'Courier Prime',monospace; "
    LAB=M+"font-size:11px; letter-spacing:0.12em; text-transform:uppercase; color:#9a8d7f"
    FLD="max-width:100%; padding:8px 10px; background:#0c0a08; color:#e8e0d6; border:1px solid #4a3c2e; "+M+"font-size:13px"
    BTN=M+"font-size:11px; letter-spacing:0.08em; text-transform:uppercase; padding:9px 14px; cursor:pointer; background:#1f2a38; color:#9fc6f2; border:1px solid #3b5670"
    SM=M+"font-size:10.5px; letter-spacing:0.08em; text-transform:uppercase; padding:5px 10px; background:#2a1d18; color:#d4794f; border:1px solid #5a3a2c; cursor:pointer"
    H3="margin:0; "+M+"font-size:11px; letter-spacing:0.12em; text-transform:uppercase; color:#c49b2f"
    H4="margin:0; "+M+"font-size:11px; letter-spacing:0.12em; text-transform:uppercase; color:#9a8d7f"
    P="margin:0; font-size:14px; line-height:1.55; color:#b3a698; text-wrap:pretty"
    UL="list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:10px"
    # ---- messages
    rep("Every message goes on the world feed, where every general in your world can read it, including one sent to a single general. AI generals send their own, but they do not take messages.",
        "A public message goes on the world feed, where every general in your world can read it. When you write to one general, you can make it private, so only the two of you can read it. AI generals send their own messages, but they do not take any.")
    a='''                <sc-if value="{{ noHumans }}" hint-placeholder-val="{{ false }}">
                  <p style="margin:0; font-size:12.5px; color:#8f8375">No other real players'''
    rep(a,'''                <sc-if value="{{ msgOne }}" hint-placeholder-val="{{ false }}">
                <label for="msgwho" style="'''+LAB+'''">Who can read it</label>
                <select id="msgwho" value="{{ msgWho }}" onChange="{{ onMsgWho }}" style="'''+FLD+'''">
                  <option value="private">{{ msgPrivateLabel }}</option>
                  <option value="public">Public, everyone can read it</option>
                </select>
                </sc-if>
'''+a)
    rep('cursor:pointer">Send</button>\n              </form>','cursor:pointer">{{ msgSendLabel }}</button>\n              </form>')
    rep('>World feed, newest first</h3>','>Messages, newest first</h3>')
    rep("msgTo: s.msgTo || 'all', msgDraft","""msgTo: s.msgTo || 'all', msgOne: !!s.msgTo && s.msgTo !== 'all', msgWho: s.msgWho || 'private',
      msgPrivateLabel: 'Private, only you and Gen. ' + ((this.nameOf || {})[s.msgTo] || '') + ' can read it',
      msgSendLabel: !s.msgTo || s.msgTo === 'all' ? 'Send to everyone' : (s.msgWho || 'private') === 'private' ? 'Send privately' : 'Send, everyone can read it',
      onMsgWho: e => this.setState({ msgWho:e.target.value, msgStatus:'' }),
      msgDraft""")
    rep("this.api('send', { to:this.state.msgTo || 'all', text })","""const to = this.state.msgTo || 'all';
        this.api('send', { to, text, private: to !== 'all' && (this.state.msgWho || 'private') === 'private' })""")
    rep("head:'Gen. ' + m.fromName + (m.toAll ? ' to all generals' : ' to Gen. ' + (m.toMe ? s.name : m.toName)),","head:(m.private ? 'Private, Gen. ' : 'Gen. ') + m.fromName + (m.toAll ? ' to all generals' : m.private && m.toMe ? ' to you' : ' to Gen. ' + (m.toMe ? s.name : m.toName)),")
    rep("head:'Gen. ' + m.fromName + (m.toAll ? ' to all' : ' to Gen. ' + (m.toMe ? s.name : m.toName)), text:m.text,","head:(m.private ? 'Private, Gen. ' : 'Gen. ') + m.fromName + (m.toAll ? ' to all' : m.private && m.toMe ? ' to you' : ' to Gen. ' + (m.toMe ? s.name : m.toName)), text:m.text,")
    rep("'Every message goes on your world\\u2019s feed, where every general can read it. That includes a message sent to one general.'",
        "'A public message goes on your world\\u2019s feed, where every general can read it. A private message can only be read by you and the general you send it to, unless one of you reports it. The same rules cover both.'")
    rep("Say something on the Messages page. Everybody in your world can read it.","Say something on the Messages page. A message to all generals can be read by everybody in your world.")
    # ---- trading: the panel
    a='''              <div>
                <h3 style="margin:0 0 12px; font-family:'Courier Prime',monospace; font-size:11px; letter-spacing:0.14em; text-transform:uppercase; color:#9a8d7f">Open approaches</h3>'''
    offer=lambda lst,btns:'''                  <ul style="'''+UL+'''">
                    <sc-for list="{{ '''+lst+''' }}" as="o" hint-placeholder-count="1">
                      <li style="border:1px solid #33291f; background:#0c0a08; padding:12px 14px; display:flex; flex-direction:column; gap:8px">
                        <p style="margin:0; font-size:14px; line-height:1.55; color:#e8e0d6; text-wrap:pretty">{{ o.text }}</p>
                        <div style="display:flex; flex-wrap:wrap; gap:8px">'''+btns+'''</div>
                      </li>
                    </sc-for>
                  </ul>
'''
    side=lambda title,lst,has:'''                  <sc-if value="{{ '''+has+''' }}" hint-placeholder-val="{{ false }}">
                  <h4 style="'''+H4+'''">'''+title+'''</h4>
                  <ul style="'''+UL+'''">
                    <sc-for list="{{ '''+lst+''' }}" as="g" hint-placeholder-count="1">
                      <li style="display:flex; flex-wrap:wrap; gap:8px 14px; align-items:center; font-size:14px; color:#e8e0d6"><span>{{ g.text }}</span> <button type="button" onClick="{{ g.onOff }}" aria-label="{{ g.offAria }}" style="'''+SM+'''">Take it off</button></li>
                    </sc-for>
                  </ul>
                  </sc-if>
'''
    rep(a,'''              <section aria-labelledby="trade-h" style="border:1px solid #33291f; border-left:3px solid #c49b2f; background:#1a1613; padding:18px 20px; display:flex; flex-direction:column; gap:14px">
                <h3 id="trade-h" style="'''+H3+'''">Give and trade with allies</h3>
                <p style="'''+P+'''">{{ tradeIntro }}</p>
                <p role="status" aria-live="polite" style="margin:0; '''+M+'''font-size:13px; color:#c49b2f; min-height:19px">{{ tradeStatus }}</p>
                <sc-if value="{{ hasTradesIn }}" hint-placeholder-val="{{ false }}">
                  <h4 style="'''+H4+'''">Waiting for your answer</h4>
'''+offer('tradesIn','''<button type="button" onClick="{{ o.onYes }}" aria-label="{{ o.yesAria }}" style="'''+BTN+'''">{{ o.yesLabel }}</button><button type="button" onClick="{{ o.onNo }}" aria-label="{{ o.noAria }}" style="'''+SM+'''">Turn it down</button>''')+'''                </sc-if>
                <sc-if value="{{ hasTradesOut }}" hint-placeholder-val="{{ false }}">
                  <h4 style="'''+H4+'''">Waiting on your allies</h4>
'''+offer('tradesOut','''<button type="button" onClick="{{ o.onBack }}" aria-label="{{ o.backAria }}" style="'''+SM+'''">Take it back</button>''')+'''                </sc-if>
                <sc-if value="{{ canTrade }}" hint-placeholder-val="{{ false }}">
                <form onSubmit="{{ onTradeSend }}" style="display:flex; flex-direction:column; gap:10px">
                  <h4 style="'''+H4+'''">New gift, request or trade</h4>
                  <label for="tradeto" style="'''+LAB+'''">Ally</label>
                  <select id="tradeto" value="{{ tradeTo }}" onChange="{{ onTradeTo }}" style="'''+FLD+'''"><sc-for list="{{ tradeAllies }}" as="o" hint-placeholder-count="1"><option value="{{ o.id }}">{{ o.label }}</option></sc-for></select>
                  <label for="tradeitem" style="'''+LAB+'''">Item</label>
                  <select id="tradeitem" value="{{ tradeItem }}" onChange="{{ onTradeItem }}" style="'''+FLD+'''"><sc-for list="{{ tradeItems }}" as="o" hint-placeholder-count="14"><option value="{{ o.id }}">{{ o.label }}</option></sc-for></select>
                  <label for="traden" style="'''+LAB+'''">{{ tradeNLabel }}</label>
                  <input id="traden" type="text" inputMode="numeric" autoComplete="off" value="{{ tradeN }}" onChange="{{ onTradeN }}" style="'''+FLD+'''; width:140px" />
                  <div style="display:flex; flex-wrap:wrap; gap:8px"><button type="button" onClick="{{ onAddGive }}" style="'''+BTN+'''">I will give this</button><button type="button" onClick="{{ onAddWant }}" style="'''+BTN+'''">I am asking for this</button></div>
'''+side('You give','tradeGive','hasGive')+side('You ask for','tradeWant','hasWant')+'''                  <sc-if value="{{ tradeReady }}" hint-placeholder-val="{{ false }}"><button type="submit" style="align-self:flex-start; '''+BTN+'''">{{ tradeSendLabel }}</button></sc-if>
                </form>
                </sc-if>
              </section>

'''+a)
    # ---- trading: the logic
    rep("  fuelPrice() { return","""  goodsLabel(k) { return k === 'money' ? 'Cash' : k === 'fuel' ? 'Fuel' : UNITS.find(u => u.key === k).label; }
  goodsLine(g) {
    const p = Object.keys(g || {}).map(k => k === 'money' ? fmt(g[k]) : k === 'fuel' ? g[k].toLocaleString('en-US') + ' fuel' : g[k].toLocaleString('en-US') + ' \\u00d7 ' + this.goodsLabel(k));
    return p.length < 2 ? p.join('') : p.slice(0, -1).join(', ') + ' and ' + p[p.length - 1];
  }
  haveOf(k) { const s = this.state; return Math.max(0, Math.floor(k === 'money' ? s.money : k === 'fuel' ? s.fuel : (s.forces[k] || 0))); }
  tradePals() { return this.rivals().filter(r => !r.ai && this.state.allies.indexOf(r.name) >= 0); }
  tradeMark() { const l = this.tradePals(), w = this.state.tradeTo; return l.some(r => r.id === w) ? w : (l[0] ? l[0].id : ''); }
  tradeAdd(side) {
    const k = this.state.tradeItem || 'money', n = Number(String(this.state.tradeN || '').replace(/[$,\\s]/g, '')), have = this.haveOf(k), say = m => this.setState({ tradeStatus:'' }, () => this.setState({ tradeStatus:m }));
    if (!Number.isInteger(n) || n < 1) { say('Type how much first. It has to be a whole number above zero.'); return; }
    if (side === 'give' && n > have) { say('You only have ' + this.goodsLine({ [k]:have }) + (k === 'money' || k === 'fuel' ? '.' : ' at home.')); return; }
    const other = side === 'give' ? 'want' : 'give', mine = { ...(this.state[side + 'Side'] || {}), [k]:n }, theirs = { ...(this.state[other + 'Side'] || {}) };
    delete theirs[k];
    this.setState({ [side + 'Side']:mine, [other + 'Side']:theirs, tradeN:'' });
    say((side === 'give' ? 'You give ' : 'You ask for ') + this.goodsLine(mine) + '.');
  }
  tradeOff(side, k) {
    const g = { ...(this.state[side + 'Side'] || {}) }; delete g[k];
    this.setState({ [side + 'Side']:g, tradeStatus:this.goodsLabel(k) + ' taken off.' });
  }
  tradeVals() {
    const s = this.state, pals = this.tradePals(), who = this.tradeMark(), name = 'Gen. ' + ((this.nameOf || {})[who] || ''), give = s.giveSide || {}, want = s.wantSide || {};
    const g = Object.keys(give).length, w = Object.keys(want).length, item = s.tradeItem || 'money', ally = s.allies.length > 0;
    const left = o => ' This runs out in about ' + this.clock(Math.max(1, o.left)) + '.';
    const rows = (side, o) => Object.keys(o).map(k => ({ text:this.goodsLine({ [k]:o[k] }), offAria:'Take ' + this.goodsLabel(k) + ' off', onOff:() => this.tradeOff(side, k) }));
    const act = (a, b) => this.run(a, b, 'tradeStatus');
    return {
      canTrade: pals.length > 0 && !s.over, tradeStatus: s.tradeStatus || '',
      tradeIntro: pals.length ? 'Give an ally cash, fuel, troops or equipment, ask for what you are short on, or trade one thing for another. Gifts arrive right away. A request or a trade waits up to 2 days for an answer, and nothing moves until your ally says yes.'
        : (ally ? 'None of your allies are real players yet. ' : '') + 'When you have a pact with a real player, you can give each other cash, fuel, troops and equipment here, and trade back and forth. AI generals do not trade.',
      tradeTo: who, tradeAllies: pals.map(r => ({ id:r.id, label:'Gen. ' + r.name })), onTradeTo: e => this.setState({ tradeTo:e.target.value, tradeStatus:'' }),
      tradeItem: item, onTradeItem: e => this.setState({ tradeItem:e.target.value, tradeStatus:'' }),
      tradeItems: ['money', 'fuel', ...UNITS.map(u => u.key)].map(k => ({ id:k, label:this.goodsLabel(k) + ', you have ' + (k === 'money' ? fmt(this.haveOf(k)) : this.haveOf(k).toLocaleString('en-US')) })),
      tradeNLabel: item === 'money' ? 'How many dollars' : 'How many', tradeN: s.tradeN || '', onTradeN: e => this.setState({ tradeN:e.target.value.slice(0, 10) }),
      onAddGive: () => this.tradeAdd('give'), onAddWant: () => this.tradeAdd('want'),
      tradeGive: rows('give', give), tradeWant: rows('want', want), hasGive: g > 0, hasWant: w > 0, tradeReady: g + w > 0,
      tradeSendLabel: g && w ? 'Offer this trade to ' + name : g ? 'Send this gift to ' + name + ' now' : 'Ask ' + name + ' for this',
      onTradeSend: e => { if (e && e.preventDefault) e.preventDefault();
        // Enter in the amount box must never send a gift by accident. It only reminds the player what to press.
        const at = document.activeElement; if (at && at.id === 'traden') { this.setState({ tradeStatus:'Choose I will give this, or I am asking for this.' }); return; }
        if (!g && !w) return;
        this.run('trade', { target:who, give, want }, 'tradeStatus', () => this.setState({ giveSide:{}, wantSide:{} })); },
      tradesIn: (s.trades || []).map(o => { const from = 'Gen. ' + ((this.nameOf || {})[o.who] || '?'), ask = !Object.keys(o.give).length;
        return { text: (ask ? from + ' asks you for ' + this.goodsLine(o.want) + '.' : from + ' offers you ' + this.goodsLine(o.give) + ' for ' + this.goodsLine(o.want) + '.') + left(o),
          yesLabel: ask ? 'Send it' : 'Accept the trade', yesAria: ask ? 'Send ' + this.goodsLine(o.want) + ' to ' + from : 'Accept the trade from ' + from + ': you get ' + this.goodsLine(o.give) + ', you give ' + this.goodsLine(o.want), noAria:'Turn down ' + from,
          onYes:() => act('answerTrade', { id:o.id, accept:true }), onNo:() => act('answerTrade', { id:o.id, accept:false }) }; }),
      tradesOut: (s.tradesOut || []).map(o => { const to = 'Gen. ' + ((this.nameOf || {})[o.who] || '?'), ask = !Object.keys(o.give).length;
        return { text: (ask ? 'You asked ' + to + ' for ' + this.goodsLine(o.want) + '.' : 'You offered ' + to + ' ' + this.goodsLine(o.give) + ' for ' + this.goodsLine(o.want) + '.') + left(o), backAria:'Take back your offer to ' + to,
          onBack:() => act('cancelTrade', { id:o.id }) }; }),
      hasTradesIn: !!(s.trades || []).length, hasTradesOut: !!(s.tradesOut || []).length
    };
  }
  fuelPrice() { return""")
    rep("      blocStatus:s.blocStatus,\n","      ...this.tradeVals(),\n      blocStatus:s.blocStatus,\n")
    rep("      gens, log, msgs, worldNo:v.worldNo,","      trades:me.trades || [], tradesOut:me.tradesOut || [],\n      gens, log, msgs, worldNo:v.worldNo,")
    rep("s.allies.length + (s.offers || []).length : id === 'dead'","s.allies.length + (s.offers || []).length + (s.trades || []).length : id === 'dead'")
    rep("pool a quarter of their fuel, and each ally adds 12% to your home defence.","pool a quarter of their fuel, and each ally adds 12% to your home defence. Allies who are real players can also give each other cash, fuel, troops and equipment, or trade one thing for another. Only what is at home can be sent, it arrives right away, and whoever gets it needs the barracks, motor pools, hangars or depots to hold it.")
    rep("['message','A general sends me a message'],","['message','A general sends me a message'], ['trade','An ally sends, asks for or offers something'],")
    rep("ready:true, message:true, arrival:true,","ready:true, message:true, trade:true, arrival:true,")
    rep("'New, ' : '') + 'Gen. ' + m.fromName + ', ' + new Date","'New, ' : '') + (m.private ? 'Private, ' : '') + 'Gen. ' + m.fromName + ', ' + new Date")
    return t
