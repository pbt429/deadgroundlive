// Dead Ground pictures: the moving title screen and the short mission clips, with one switch that turns all movement off.
(function () {
  const BASE = '/art/', KEY = 'deadground.motion';
  const CLIPS = {
    kidnap_won: { file:'kidnap-won', secs:7, name:'Kidnapping clip', text:'Night in the courtyard of a ruined headquarters. Your soldiers rush a captured enemy officer to a black helicopter and haul him aboard as the dust starts to fly.' },
    kidnap_lost: { file:'kidnap-lost', secs:5.5, name:'Failed kidnapping clip', text:'Your soldiers hide in the rubble outside an enemy headquarters at night. The officer is hurried inside, the steel doors shut, and a searchlight catches your team in the open. They run for cover as smoke fills the courtyard.' }
  };
  const TITLE = 'A lone general in a long coat stands on a broken rooftop with his back to you, looking out over a ruined city at dusk. A torn flag blows beside him, fires burn below, and a searchlight sweeps the ruins.';
  let pref = null, listeners = [], host = null, showing = null;
  try { pref = localStorage.getItem(KEY); } catch (e) {}
  const calm = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // Off until asked for on a device that is set to reduce movement. On everywhere else.
  const motion = () => pref ? pref === 'on' : !calm();
  function setMotion(v) { pref = v ? 'on' : 'off'; try { localStorage.setItem(KEY, pref); } catch (e) {} listeners.slice().forEach(f => f()); }
  const src = f => BASE + f + (Math.min(innerWidth, 1400) * Math.min(devicePixelRatio || 1, 2) > 1300 ? '-1080' : '-720') + '.mp4';
  const BTN = "font-family:'Courier Prime',monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;padding:9px 14px;cursor:pointer;background:#1f2a38;color:#9fc6f2;border:1px solid #3b5670";
  function make(tag, css, text, parent) { const e = document.createElement(tag); if (css) e.style.cssText = css; if (text) e.textContent = text; if (parent) parent.appendChild(e); return e; }
  function movie(file, css, loop) {
    const v = make('video', css); v.muted = true; v.defaultMuted = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('muted', '');
    v.loop = !!loop; v.preload = 'auto'; v.disablePictureInPicture = true; v.setAttribute('aria-hidden', 'true'); v.tabIndex = -1; v.src = src(file); return v;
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
      make('p', 'margin:0;font-size:13.5px;line-height:1.55;color:#b3a698', 'What the clip showed: ' + c.text, box);
      const b = make('button', BTN + ';align-self:flex-start', 'Watch the clip again', box); b.type = 'button'; b.onclick = () => { api.play(c.id, null, true); };
      return b;
    }
  }

  class Motion extends HTMLElement {
    connectedCallback() {
      const r = root(this), l = make('label', 'display:flex;gap:10px;align-items:center;font-size:14px;color:#e8e0d6;cursor:pointer', '', r), i = make('input', 'width:18px;height:18px;accent-color:#c49b2f', '', l);
      i.type = 'checkbox'; make('span', '', 'Moving pictures', l); const p = make('p', 'margin:8px 0 0;font-size:13px;line-height:1.55;color:#b3a698', 'The title screen and the mission clips move. Turn this off to see still pictures instead.', r); p.id = 'note'; i.setAttribute('aria-describedby', 'note');
      this._draw = () => { i.checked = motion(); }; i.onchange = () => setMotion(i.checked); listeners.push(this._draw); this._draw();
    }
    disconnectedCallback() { listeners = listeners.filter(f => f !== this._draw); }
  }

  const api = {
    motion, setMotion, onChange: f => { listeners.push(f); },
    has: id => !!CLIPS[id] && !!host,
    seconds: id => CLIPS[id].secs,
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
        if (motion()) { v = movie(c.file, FILL); v.onended = () => end(false); v.onerror = () => { if (!over) still(); }; pic.appendChild(v); const p = v.play(); if (p) p.catch(() => { if (!over) still(); }); }
        else still();
        // A slow connection must never hold the game up.
        t = setTimeout(() => end(false), (c.secs + (motion() ? 1.5 : 0)) * 1000);
      });
    }
  };
  customElements.define('dg-title', Title); customElements.define('dg-clip', Clip); customElements.define('dg-motion', Motion);
  window.DGArt = api;
})();
