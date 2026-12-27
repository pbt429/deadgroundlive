// Dead Ground pictures: the moving title screen and the short mission clips, with one switch that turns all movement off.
(function () {
  const BASE = '/art/', KEY = 'deadground.motion', AUTO = 'deadground.clips';
  const CLIPS = {
    assault: { file:'attack-assault', secs:8, name:"Assault clip", text:"Tanks grind past burning, broken towers at dusk with infantry on foot behind them. A shell bursts in the street and they keep coming." },
    raid: { file:'attack-raid', secs:7.7, name:"Raid clip", text:"Armoured trucks full of soldiers race out through a broken fence at night, kicking up dust, with an enemy depot burning behind them." },
    siege: { file:'attack-siege', secs:8, name:"Siege clip", text:"On a hill at night, a line of heavy guns fires over the sandbags, and explosions bloom in the city across the river." },
    airstrike: { file:'attack-airstrike', secs:8, name:"Air campaign clip", text:"Fighter jets and a bomber fly over a burning city at sunset. Bombs drop away and burst along the streets below." },
    helo: { file:'attack-helo', secs:4.9, name:"Helicopter raid clip", text:"A line of attack helicopters lifts off out of the smoke and flies straight overhead with a huge orange sun behind it." },
    missile: { file:'attack-missile', secs:6.3, name:"Missile launch clip", text:"A missile roars up out of its open silo on a pillar of fire and climbs into the night clouds." },
    expedition: { file:'expedition', secs:8, name:"Expedition clip", text:"Soldiers in gas masks walk off in single file into the yellow fog of the dead ground, past a wrecked factory." },
    exped_found: { file:'exped-found', secs:8, name:"Expedition home clip", text:"Your team walks out of the fog carrying heavy crates, their leader with a fist in the air, past the headlights of a waiting truck." },
    exped_lost: { file:'exped-lost', secs:8, name:"Lost expedition clip", text:"Nobody comes back. A gas mask lies in the mud and the fog closes in around it." },
    sabotage_won: { file:'sabotage-won', secs:8, name:"Sabotage clip", text:"Two of your soldiers set off their charges from behind a wall. An enemy fuel yard goes up in fireballs and they dive for cover." },
    sabotage_lost: { file:'sabotage-lost', secs:8, name:"Failed sabotage clip", text:"Your team is pinned behind a wall in the rain. A searchlight finds them, and guards with dogs are closing in." },
    rescue_won: { file:'rescue-won', secs:7, name:"Rescue clip", text:"A cell door swings open and light pours into a prison corridor. Two of your soldiers walk your captured officer out between them." },
    rescue_lost: { file:'rescue-lost', secs:8, name:"Failed rescue clip", text:"A red alarm light turns in a prison corridor. The cell is empty. Your soldiers run for the way out." },
    disrupt_won: { file:'disrupt-won', secs:8, name:"Jamming clip", text:"In an enemy control room the screens fill with static and go dark, one after another." },
    disrupt_lost: { file:'disrupt-lost', secs:8, name:"Failed jamming clip", text:"The jamming gear blows out in a shower of sparks on a windy hill. Headlights are coming up the road and your team runs." },
    kidnap_won: { file:'kidnap-won', secs:7, name:"Kidnapping clip", text:"Night in the courtyard of a ruined headquarters. Your soldiers rush a captured enemy officer to a black helicopter and haul him aboard as the dust starts to fly." },
    kidnap_lost: { file:'kidnap-lost', secs:5.5, name:"Failed kidnapping clip", text:"Your soldiers hide in the rubble outside an enemy headquarters at night. The officer is hurried inside, the steel doors shut, and a searchlight catches your team in the open. They run for cover as smoke fills the courtyard." },
    spy: { file:'spy', secs:4.8, name:"Spy clip", text:"A hooded spy in a dark doorway takes pictures of trucks rolling through an enemy checkpoint in the rain." },
    interrogate: { file:'interrogate', secs:8, name:"Interrogation clip", text:"One lamp over a steel table. A folder slides across it, a tape machine turns, and the captured officer starts to give in." },
    minefield: { file:'minefield', secs:6.5, name:"Minefield clip", text:"Tanks roll across a muddy field at dusk. The ground blows up under them and black smoke pours into the sky." },
    mines_laid: { file:'mines-laid', secs:8, name:"Mine laying clip", text:"Your engineers close off a muddy border at sunset with stakes and coils of barbed wire." },
    demolish: { file:'demolish', secs:8, name:"Demolition clip", text:"An engineer pushes the plunger and an empty tower drops straight down into a rolling cloud of dust." },
    decon: { file:'decon', secs:8, name:"Cleanup clip", text:"A crew in yellow protective suits sprays down a street and pushes the poison fog back." },
    pact: { file:'pact', secs:4.2, name:"Pact signed clip", text:"Two generals shake hands over a signed paper in a ruined hall as sunlight comes through the roof." },
    pact_broken: { file:'pact-broken', secs:8, name:"Broken pact clip", text:"A gloved hand holds a treaty over a candle. It burns, falls, and turns to ash beside a spilled glass of wine." },
    region_dead: { file:'region-dead', secs:6.8, name:"Region lost to the dead ground clip", text:"A wall of yellow fog rolls down over a green valley while army trucks drive away from it." },
    lost_ground: { file:'lost-ground', secs:8, name:"Ground lost clip", text:"Shells land around your last trench as enemy tanks roll up to the sandbags and your soldiers fall back." },
    victory: { file:'victory', secs:8, name:"Victory clip", text:"Soldiers haul a torn flag up over a captured wall at sunset while a crowd of troops below cheers with fists and helmets in the air." },
    defeat: { file:'defeat', secs:6, name:"Attack failed clip", text:"In the rain, a beaten soldier looks back over his shoulder, then trudges after the trucks and the rest of the column, past a burned out tank." },
    season_end: { file:'season-end', secs:8, name:"Season over clip", text:"A general stands alone above a ruined city with his cap in his hand as the sun comes up." }
  };
  // The eight AI generals, for the small portrait that shows while one of them is talking.
  const FACES = { Vashenko:"a grey haired man with cold eyes and a thin smile, snow on his fur collar.", Adeyemi:"a big man with a grey beard and a heavy stare, an oil refinery burning off gas behind him.", Kaur:"a woman in her sixties with iron grey hair and a burn scar, looking down at you, her army behind her.", Lindqvist:"a tired old man with a white beard and glasses, molten steel pouring behind him.", Moreau:"a freckled woman with wild red hair and a crooked smirk, trucks waiting in the dust behind her.", Ishikawa:"a calm woman in black standing in the rain, a warship and harbour cranes behind her.", Brandt:"a bald man with a grey moustache and a hard frown in front of a massive concrete wall.", Okafor:"a man with a neat moustache, a red coat and a silk scarf, smiling in a warehouse full of crates." };
  const TITLE = 'A lone general in a long coat stands on a broken rooftop with his back to you, looking out over a ruined city at dusk. A torn flag blows beside him, fires burn below, and a searchlight sweeps the ruins.';
  let pref = null, listeners = [], host = null, showing = null, ready = null;
  try { pref = localStorage.getItem(KEY); } catch (e) {}
  // Reduced movement, or a phone set to save data.
  const calm = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) || !!(navigator.connection && navigator.connection.saveData);
  let auto = 'on'; try { auto = localStorage.getItem(AUTO) || 'on'; } catch (e) {}
  function setAuto(v) { auto = v ? 'on' : 'off'; try { localStorage.setItem(AUTO, auto); } catch (e) {} listeners.slice().forEach(f => f()); }
  // Off until asked for on a device that is set to reduce movement or save data. On everywhere else.
  const motion = () => pref ? pref === 'on' : !calm();
  function setMotion(v) { pref = v ? 'on' : 'off'; try { localStorage.setItem(KEY, pref); } catch (e) {} listeners.slice().forEach(f => f()); }
  const src = f => BASE + f + (Math.min(innerWidth, 1400) * Math.min(devicePixelRatio || 1, 2) > 1300 ? '-1080' : '-720') + '.mp4';
  const BTN = "font-family:'Courier Prime',monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;padding:9px 14px;cursor:pointer;background:#1f2a38;color:#9fc6f2;border:1px solid #3b5670";
  function make(tag, css, text, parent) { const e = document.createElement(tag); if (css) e.style.cssText = css; if (text) e.textContent = text; if (parent) parent.appendChild(e); return e; }
  const has = n => Object.prototype.hasOwnProperty.call(FACES, n);
  function drop(v) { v.pause(); v.removeAttribute('src'); v.load(); v.remove(); }
  function movie(file, css, loop, url) {
    const v = make('video', css); v.muted = true; v.defaultMuted = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('muted', '');
    v.loop = !!loop; v.preload = 'auto'; v.disablePictureInPicture = true; v.setAttribute('aria-hidden', 'true'); v.tabIndex = -1; v.src = url || src(file); return v;
  }
  const FOCUS = ':host{display:block}button:focus-visible,input:focus-visible{outline:2px solid #8fbdf0;outline-offset:2px}';
  function root(el) { const r = el.shadowRoot || el.attachShadow({ mode:'open' }); r.textContent = ''; make('style', '', FOCUS, r); return r; }

  class Title extends HTMLElement {
    connectedCallback() {
      const r = root(this), FILL = 'position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:78% 40%;display:block';
      const img = make('img', FILL, '', r); img.alt = TITLE; img.src = BASE + 'title.jpg';
      make('div', 'position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,13,11,.5) 0%,rgba(15,13,11,.12) 45%,rgba(15,13,11,0) 65%,#0f0d0b 100%);z-index:1', '', r);
      const b = make('button', BTN + ';position:absolute;right:16px;bottom:16px;z-index:2', '', r); b.type = 'button';
      let v = null;
      const draw = () => { const on = motion(); b.textContent = on ? 'Stop the movement' : 'Play the movement';
        if (on && !v) { v = movie('title', FILL, true); v.style.opacity = '0'; v.addEventListener('playing', () => { if (v) v.style.opacity = '1'; }); img.after(v); const p = v.play(); if (p) p.catch(() => {}); }
        if (!on && v) { v.pause(); v.removeAttribute('src'); v.load(); v.remove(); v = null; } };
      b.onclick = () => setMotion(!motion());
      this._draw = draw; listeners.push(draw); draw();
      this._stop = () => { if (v) { v.pause(); v = null; } };
    }
    disconnectedCallback() { listeners = listeners.filter(f => f !== this._draw); if (this._stop) this._stop(); }
  }

  class Clip extends HTMLElement {
    connectedCallback() { this._r = root(this); host = this; this.idle(this._last); }
    disconnectedCallback() { if (host === this) { host = null; if (showing) showing.end(); } }
    idle(c) {
      this._last = c; this._r.querySelectorAll('[data-x]').forEach(e => e.remove()); if (!c) return null;
      const box = make('div', 'display:flex;flex-direction:column;gap:10px;border:1px solid #33291f;background:#171310;padding:14px 16px;margin:12px 0', '', this._r); box.dataset.x = 1;
      make('p', 'margin:0;font-size:13.5px;line-height:1.55;color:#b3a698', 'What the last clip showed: ' + c.text, box);
      const b = make('button', BTN + ';align-self:flex-start', 'Watch the clip again', box); b.type = 'button'; b.onclick = () => { api.play(c.id, null, true); };
      return b;
    }
  }

  // A strip of scenery at the top of a section. Only for looks, so screen readers skip it, and it rests when it is out of sight.
  class Scene extends HTMLElement {
    static get observedAttributes() { return ['name']; }
    attributeChangedCallback() { if (this.isConnected) this.build(); }
    connectedCallback() { this.setAttribute('aria-hidden', 'true'); this.build(); }
    build() {
      this.clear(); const n = this.getAttribute('name'); if (!n) return;
      const r = root(this), FILL = 'position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 58%;display:block';
      const box = make('div', 'position:relative;height:clamp(110px,19vw,250px);overflow:hidden;background:#14100d;border:1px solid #33291f', '', r), img = make('img', FILL, '', box);
      img.alt = ''; img.src = BASE + 'bg-' + n + '.jpg'; make('div', 'position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,13,11,0) 55%,rgba(15,13,11,.85) 100%);z-index:1', '', box);
      let v = null, seen = false;
      const draw = () => { const on = motion() && seen && !document.hidden;
        if (on && !v) { v = movie('bg-' + n, FILL, true); v.style.opacity = '0'; v.style.transition = 'opacity .6s'; const mine = v; v.addEventListener('playing', () => { mine.style.opacity = '1'; }); v.addEventListener('error', () => mine.remove()); img.after(v); }
        if (on) { const p = v.play(); if (p) p.catch(() => {}); } else if (v && motion()) v.pause(); else if (v) { drop(v); v = null; } };
      const io = window.IntersectionObserver ? new IntersectionObserver(e => { seen = e[e.length - 1].isIntersecting; draw(); }) : null;
      if (io) io.observe(this); else seen = true;
      listeners.push(draw); document.addEventListener('visibilitychange', draw); draw();
      this._off = () => { if (io) io.disconnect(); listeners = listeners.filter(f => f !== draw); document.removeEventListener('visibilitychange', draw); if (v) { drop(v); v = null; } };
    }
    clear() { if (this._off) this._off(); this._off = null; if (this.shadowRoot) this.shadowRoot.textContent = ''; }
    disconnectedCallback() { this.clear(); }
  }

  // A general's picture in a list. Real players have none.
  class Face extends HTMLElement {
    static get observedAttributes() { return ['who']; }
    attributeChangedCallback() { this.build(); }
    connectedCallback() { this.build(); }
    build() {
      const n = (this.getAttribute('who') || '').replace(/^Gen\. /, ''), r = root(this); if (!has(n)) { this.style.display = 'none'; return; } this.style.display = '';
      const i = make('img', 'display:block;width:64px;height:64px;object-fit:cover;border:1px solid #4a3c2e', '', r); i.alt = 'Portrait of Gen. ' + n + ': ' + FACES[n]; i.loading = 'lazy'; i.src = BASE + 'face-' + n.toLowerCase() + '.jpg';
    }
  }

  class Motion extends HTMLElement {
    connectedCallback() {
      const r = root(this); make('style', '', 'label{display:flex;gap:10px;align-items:center;font-size:14px;color:#e8e0d6;cursor:pointer}input{width:18px;height:18px;flex:0 0 auto;accent-color:#c49b2f}p{margin:6px 0 0;font-size:13px;line-height:1.55;color:#b3a698}div+div{margin-top:14px}', r);
      const row = (id, name, note, get, set) => { const d = make('div', '', '', r), l = make('label', '', '', d), i = make('input', '', '', l); i.type = 'checkbox'; make('span', '', name, l); const p = make('p', '', note, d); p.id = id; i.setAttribute('aria-describedby', id); i.onchange = () => set(i.checked); return () => { i.checked = get(); }; };
      const a = row('n1', 'Moving pictures', 'Turn this off to see still pictures in place of anything that moves.', motion, setMotion);
      const b = row('n2', 'Show a clip when something happens', 'A short clip for your attacks, missions, expeditions and big news. Press Escape or Skip the clip to close one early. With this off, you can still watch clips from your briefing.', () => auto === 'on', setAuto);
      this._draw = () => { a(); b(); }; listeners.push(this._draw); this._draw();
    }
    disconnectedCallback() { listeners = listeners.filter(f => f !== this._draw); }
  }

  // The portrait in the corner while a general is talking.
  let talk = null, talkTimer = 0;
  function face(n) {
    clearTimeout(talkTimer); if (talk && talk.who === n) return;
    if (talk) { const t = talk; talk = null; if (t.v) drop(t.v); t.el.remove(); }
    if (!has(n)) return;
    const el = make('div', 'position:fixed;right:14px;bottom:14px;z-index:55;width:clamp(130px,30vw,220px);background:#0c0a08;border:1px solid #4a3c2e;box-shadow:0 6px 24px rgba(0,0,0,.6);pointer-events:none', '', document.body), PIC = 'display:block;width:100%;aspect-ratio:1;object-fit:cover', f = 'face-' + n.toLowerCase();
    el.setAttribute('aria-hidden', 'true'); const box = make('div', 'position:relative;aspect-ratio:1;overflow:hidden', '', el), i = make('img', PIC, '', box); i.alt = ''; i.src = BASE + f + '.jpg';
    make('p', "margin:0;padding:7px 10px;font-family:'Courier Prime',monospace;font-size:12px;letter-spacing:.06em;color:#e8e0d6", 'Gen. ' + n, el);
    let v = null; if (motion()) { v = movie(f, PIC + ';position:absolute;inset:0;height:100%', true, BASE + f + '.mp4'); v.addEventListener('error', () => v.remove()); box.appendChild(v); const p = v.play(); if (p) p.catch(() => v.remove()); }
    talk = { who:n, el, v };
  }

  const api = {
    motion, setMotion, onChange: f => { listeners.push(f); },
    has: id => !!CLIPS[id] && !!host,
    name: id => CLIPS[id].name, ids: () => Object.keys(CLIPS),
    face: n => { if (n) face(n); else { clearTimeout(talkTimer); talkTimer = setTimeout(() => face(null), 400); } },
    // Fetch a clip ahead of time, so it starts on cue.
    warm(id) { const c = CLIPS[id]; if (!c || auto !== 'on' || !host || !motion() || (ready && ready.id === id)) return; if (ready) drop(ready.v); ready = { id, v:movie(c.file, '') }; ready.v.load(); },
    // A clip the game starts by itself. The player can turn these off.
    auto(id) { if (auto === 'on' && !document.hidden) return api.play(id); },
    // Shows a clip over the page. It never takes the keyboard away from where the player is. Resolves when it ends or is skipped.
    play(id, onSkip, again) {
      const c = CLIPS[id]; if (!c || !host) return Promise.resolve();
      if (showing) showing.end();
      const at = host, r = at._r; r.querySelectorAll('[data-x]').forEach(e => e.remove());
      return new Promise(done => {
        const wrap = make('div', 'position:fixed;inset:0;z-index:60;display:flex;align-items:center;justify-content:center;background:rgba(8,6,5,.72);pointer-events:none', '', r); wrap.dataset.x = 1;
        const box = make('div', 'pointer-events:auto;width:min(94vw,1080px,150vh);background:#0c0a08;border:1px solid #4a3c2e;display:flex;flex-direction:column', '', wrap);
        box.setAttribute('role', 'group'); box.setAttribute('aria-label', c.name);
        const pic = make('div', 'position:relative;aspect-ratio:16/9;background:#000;overflow:hidden', '', box), FILL = 'position:absolute;inset:0;width:100%;height:100%;object-fit:cover';
        const still = () => { const i = make('img', FILL, '', pic); i.alt = ''; i.src = BASE + c.file + '.jpg'; };
        let v = null, t = 0, over = false;
        const bar = make('div', 'display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;padding:11px 14px', '', box);
        make('p', 'margin:0;flex:1 1 260px;font-size:13.5px;line-height:1.5;color:#e8e0d6', c.text, bar);
        const b = make('button', BTN, 'Skip the clip', bar); b.type = 'button';
        const end = skipped => { if (over) return; over = true; clearTimeout(t); document.removeEventListener('keydown', esc, true); if (v) { v.pause(); v.removeAttribute('src'); v.load(); }
          const had = r.activeElement && box.contains(r.activeElement); showing = null; const w = at.idle(Object.assign({ id }, c)); if ((had || again) && w && at.isConnected) w.focus({ preventScroll:true });
          if (skipped && onSkip) onSkip(); done(); };
        const esc = e => { if (e.key === 'Escape') { e.preventDefault(); end(true); } };
        document.addEventListener('keydown', esc, true); b.onclick = () => end(true); showing = { end:() => end(false) };
        if (again) b.focus({ preventScroll:true });
        if (motion()) { if (ready && ready.id === id) { v = ready.v; v.style.cssText = FILL; ready = null; } else v = movie(c.file, FILL); v.onended = () => end(false); v.onerror = () => { if (!over) still(); }; pic.appendChild(v); const p = v.play(); if (p) p.catch(() => { if (!over) still(); }); }
        else still();
        // A slow connection must never hold the game up.
        t = setTimeout(() => end(false), (c.secs + (motion() ? 1.5 : 0)) * 1000);
      });
    }
  };
  customElements.define('dg-title', Title); customElements.define('dg-clip', Clip); customElements.define('dg-motion', Motion); customElements.define('dg-scene', Scene); customElements.define('dg-face', Face);
  window.DGArt = api;
})();
