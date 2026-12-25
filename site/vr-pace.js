// How sharp the headset's picture may be, and a small display of how long each picture takes.
// A headset wants a new picture 72 times a second, so there are 13.9 milliseconds for each. The browser does not say how much of that is left over. So this tries it out: one step sharper after some seconds in which every picture came in time, a step back as soon as pictures come late, and a longer wait each time before a step that was too much is tried again.
import * as T from 'three';
// size of the picture (1 is what the browser would choose, a Quest 3 shows more than that), blur toward the edges (1 is the most), and how near the finest shapes begin
export const STEPS = [[.80,1,.35],[.88,1,.5],[.95,1,.7],[1,.7,.85],[1.1,.5,1],[1.2,.3,1],[1.3,.1,1],[1.4,0,1]], FIRST = 4, FULL = STEPS.at(-1)[0];

export function pace(gl) {
  const g = gl.getContext(), clock = g.getExtension('EXT_disjoint_timer_query_webgl2'), wait = STEPS.map(() => 0), again = STEPS.map(() => 20), late = new Uint8Array(720), gaps = new Float32Array(144); let k = FIRST, rate = 72, n = 0, since = 0, now = 0, on = false, scales = false, session = null, cpu = 0, most = 0, gpu = 0, query = null, asked = [], whole = 0, given = FULL;
  const put = to => { k = Math.max(0,Math.min(STEPS.length-1,to)); since = now; gl.xr.setFoveation(STEPS[k][1]); };
  const P = { get step() { return k; }, get near() { return STEPS[k][2]; }, get rate() { return rate; }, set rate(v) { rate = v; }, hold: false, measure: false,      // measure: also ask how long the graphics chip takes. Only while the display is on, because asking costs a little too
   
    // before the session is given to three.js: the largest picture that will be asked for has to be known now. Where a browser can't draw into a part of it, a middle size is taken; a browser that only says it can is found out in the first pictures, and remembered
    before() { let no = null; try { no = localStorage.getItem('whole-picture'); } catch {} scales = !no && 'XRView' in window && 'requestViewportScale' in XRView.prototype; given = scales ? FULL : 1.15; gl.xr.setFramebufferScaleFactor(given); },
    // 72 pictures a second leave more time for each than 90 do
    begin(s) { session = s; on = true; n = 0; now = 0; most = 0; wait.fill(0); again.fill(20); s.updateTargetFrameRate?.(72)?.catch?.(() => {}); rate = s.frameRate || 72; s.addEventListener('frameratechange',() => { rate = s.frameRate || rate; }); put(FIRST); }, end() { on = false; session = null; },
    // once for every picture, before anything is drawn: dt is the time since the last one
    start(dt, frame) { if (!on) return; now += dt; gaps[n%gaps.length] = dt; late[n%late.length] = dt > 1.5/rate ? 1 : 0; n++; P.t0 = performance.now();
      if (scales) { const wide = gl.xr.getCamera().cameras[0]?.viewport.z ?? 0; if (n === 12) whole = wide; if (n === 24 && wide > whole*.9) { scales = false; try { localStorage.setItem('whole-picture','1'); } catch {} } for (const v of frame?.getViewerPose(gl.xr.getReferenceSpace())?.views ?? []) v.requestViewportScale?.(n < 12 ? 1 : n < 24 ? .7 : STEPS[k][0]/FULL); }
      if (clock && P.measure && !query && asked.length < 4) { query = g.createQuery(); g.beginQuery(clock.TIME_ELAPSED_EXT,query); }
      if (P.hold || n < rate*2 || now-since < 1 || session.visibilityState !== 'visible') return; const m = Math.round(rate); let bad = 0; for (let i = 1; i <= m; i++) bad += late[(n-i+late.length)%late.length];
      if (bad > m*.12) { wait[k] = now+again[k]; again[k] = Math.min(600,again[k]*2.5); put(k-(bad > m*.5 ? 2 : 1)); } else if (now-since > 5 && k+1 < STEPS.length && now > wait[k+1]) { let few = 0; for (let i = 1; i <= m*4; i++) few += late[(n-i+late.length)%late.length]; if (few <= m*4*.02) put(k+1); } },
    // when everything for this picture has been handed over
    stop() { if (!on) return; const t = performance.now()-P.t0; cpu += (t-cpu)*.05; most = Math.max(most*.995,t); if (query) { g.endQuery(clock.TIME_ELAPSED_EXT); asked.push(query); query = null; } if (asked.length && g.getQueryParameter(asked[0],g.QUERY_RESULT_AVAILABLE)) { const q = asked.shift(); if (!g.getParameter(clock.GPU_DISJOINT_EXT)) gpu += (g.getQueryParameter(q,g.QUERY_RESULT)/1e6-gpu)*.08; g.deleteQuery(q); } },
    // what the display says
    get told() { const m = Math.min(n,gaps.length); let s = 0; for (let i = 0; i < m; i++) s += gaps[i]; const w = Math.min(n,late.length); let l = 0; for (let i = 0; i < w; i++) l += late[i]; const v = gl.xr.getCamera().cameras[0]?.viewport; return { rate, budget: 1000/rate, gap: m ? 1000*s/m : 0, late: w ? 100*l/w : 0, cpu, most, gpu: clock && gpu > .05 ? gpu : null, step: k, size: scales ? STEPS[k][0] : given, wide: v?.z ?? 0, high: v?.w ?? 0, blur: STEPS[k][1], tris: gl.info.render.triangles, calls: gl.info.render.calls, scales }; } };
  return P;
}

// a small board above the left hand, switched on and off with a press on a thumbstick
export function display(P) {
  const c = document.createElement('canvas'), x = c.getContext('2d'); c.width = 720; c.height = 460; const tex = new T.CanvasTexture(c); tex.colorSpace = T.SRGBColorSpace; tex.anisotropy = 4; const m = new T.Mesh(new T.PlaneGeometry(.18,.115),new T.MeshBasicMaterial({ map: tex })); m.visible = false; let next = 0; const at = new T.Vector3(), one = v => v.toFixed(1), many = v => v > 1e6 ? (v/1e6).toFixed(2)+' million' : Math.round(v/1000)+' thousand';
  const write = () => { const t = P.told, good = t.late < 2; x.fillStyle = '#1d2433'; x.fillRect(0,0,720,460); x.fillStyle = good ? '#9cc48d' : '#e0a24c'; x.fillRect(0,0,720,10); x.textBaseline = 'alphabetic'; x.textAlign = 'left'; x.fillStyle = '#f0e8d6'; x.font = '600 64px Besley,Georgia,serif'; x.fillText(`${one(t.gap)} ms a picture`,32,92); x.font = '400 32px Besley,Georgia,serif'; x.fillStyle = '#c9c4b4'; const L = [`${one(t.budget)} ms allowed (${Math.round(t.rate)} a second)`,`Late in the last ten seconds: ${one(t.late)} %`,`Processor ${one(t.cpu)} ms, at most ${one(t.most)}`,t.gpu === null ? null : `Graphics chip ${one(t.gpu)} ms`,`Sharpness ${t.size.toFixed(2)}: ${t.wide} × ${t.high} points`,t.blur ? `Edges softer: ${Math.round(t.blur*100)} %` : 'Edges as sharp as the middle',`${many(t.tris)} triangles, ${t.calls} pieces`].filter(Boolean); L.forEach((l,i) => x.fillText(l,32,146+i*46)); tex.needsUpdate = true; };
  return { mesh: m, get on() { return m.visible; }, set on(v) { m.visible = v; next = 0; }, frame(dt, eye, hand, ahead) { if (!m.visible) return; if ((next -= dt) < 0) { next = .5; write(); } if (hand) at.set(hand.x,hand.y+.15,hand.z); else at.copy(eye).addScaledVector(ahead,.6).add(new T.Vector3(0,-.16,0)); m.position.lerp(at,1-Math.exp(-dt*14)); m.lookAt(eye); } };
}
