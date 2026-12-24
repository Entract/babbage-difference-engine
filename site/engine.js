// Difference Engine No. 2, three-digit adder: contact engine for the browser. Port of clean/claude/crank.py (same rules, same tolerances).
// Inputs: starting digits and one crank angle. Shafts follow their timetables. Wheels, sectors and levers move only when a traced shape would overlap another. Nothing here does arithmetic on the digits.
// What is written in and not found by contact: which part can push which, which way, and at what heights they meet; and how the sprung catch settles.
// Since 24 December 2026 every wheel is compared at its true angle, and no part may be pushed further in one step than anything here can really go (HOP). An audit showed that without these two a wrong machine could come out right.
// To save time an answer found at one tooth is used again at another, but only after the outline itself has been laid on itself at all forty places and found the same metal (alike). File one tooth and every angle is taken as it is. D.exact switches the saving off.
export class Jam extends Error { constructor(msg, where) { super(msg); this.where = where; } }
const RAD = Math.PI/180;
// ---- flat shapes: list of rings, each a flat Float64Array [x,y,x,y...]; outer rings one way, holes the other
const signed = r => { let a = 0; for (let i = 0, j = r.length-1; i < r.length; j = i++) a += r[j][0]*r[i][1]-r[i][0]*r[j][1]; return a; };
export const toShape = rs => (rs.length && signed(rs[0]) < 0 ? rs.map(r => [...r].reverse()) : rs).map(r => Float64Array.from(r.flat()));      // the first ring always runs the same way round, however it was traced
export function turn(g, a, cx = 0, cy = 0, tx = 0, ty = 0) {
  const c = Math.cos(a*RAD), s = Math.sin(a*RAD), ox = cx-c*cx+s*cy+tx, oy = cy-s*cx-c*cy+ty;
  return g.map(r => { const o = new Float64Array(r.length); for (let i = 0; i < r.length; i += 2) { o[i] = c*r[i]-s*r[i+1]+ox; o[i+1] = s*r[i]+c*r[i+1]+oy; } return o; });
}
const mirror = g => g.map(r => { const o = new Float64Array(r.length); for (let i = 0; i < r.length; i += 2) { o[r.length-2-i] = -r[i]; o[r.length-1-i] = r[i+1]; } return o; });
export const move = (g, x, y) => turn(g, 0, 0, 0, x, y);
function clipHalf(g, nx, ny, d) {                       // keep nx*x+ny*y >= d
  const out = [];
  for (const r of g) {
    const o = [], n = r.length; let px = r[n-2], py = r[n-1], pv = nx*px+ny*py-d;
    for (let i = 0; i < n; i += 2) {
      const x = r[i], y = r[i+1], v = nx*x+ny*y-d;
      if ((v >= 0) !== (pv >= 0)) { const t = pv/(pv-v); o.push(px+t*(x-px), py+t*(y-py)); }
      if (v >= 0) o.push(x, y);
      px = x; py = y; pv = v;
    }
    if (o.length >= 6) out.push(Float64Array.from(o));
  }
  return out;
}
// the wedge of metal within `half` degrees of direction a, out to 70 mm (13-point arc, as in the Python)
export function near(g, a, half = 30) {
  g = clipHalf(g, -Math.sin((a-half)*RAD), Math.cos((a-half)*RAD), 0); g = clipHalf(g, Math.sin((a+half)*RAD), -Math.cos((a+half)*RAD), 0);
  return g;
}
function box(g) { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (const r of g) for (let i = 0; i < r.length; i += 2) { const x = r[i], y = r[i+1]; if (x < a) a = x; if (x > c) c = x; if (y < b) b = y; if (y > d) d = y; } return [a,b,c,d]; }
// edges of g that reach into the window, and those that could be crossed by a leftward ray from inside it
const DX = 1.37e-7, DY = 2.11e-7;                         // mm: the second shape is read this much to one side, so two edges never lie exactly on each other
function edges(g, w, ox = 0, oy = 0) {
  const e = [];
  for (const r of g) { let n = r.length, px = r[n-2]+ox, py = r[n-1]+oy; for (let i = 0; i < n; i += 2) { const x = r[i]+ox, y = r[i+1]+oy; if (!(Math.max(py,y) < w[1] || Math.min(py,y) > w[3] || Math.min(px,x) > w[2])) e.push(px,py,x,y); px = x; py = y; } }
  return e;
}
const BINS = 24, bins = [[],[]];                         // edges sorted into horizontal strips, so each one meets only its neighbours
function sortEdges(F, B, w) {
  const k = BINS/(w[3]-w[1]); for (let i = 0; i < BINS; i++) (B[i] ||= []).length = 0;
  for (let j = 0; j < F.length; j += 4) { const a = F[j+1], b = F[j+3], lo = Math.min(BINS-1,Math.max(0,Math.floor((Math.min(a,b)-w[1])*k))), hi = Math.min(BINS-1,Math.floor((Math.max(a,b)-w[1])*k)); for (let i = lo; i <= hi; i++) B[i].push(j); }
}
const ts = [];
function half(E, F, B, w) {                               // part of the shared area's border that lies on E, inside F
  let sum = 0; const k = BINS/(w[3]-w[1]), ox = w[0], oy = w[1];
  for (let i = 0; i < E.length; i += 4) {
    const x0 = E[i], y0 = E[i+1], x1 = E[i+2], y1 = E[i+3], xl = Math.min(x0,x1), xh = Math.max(x0,x1); if (xh < w[0]) continue;
    const dx = x1-x0, dy = y1-y0, yl = Math.min(y0,y1), yh = Math.max(y0,y1), lo = Math.min(BINS-1,Math.max(0,Math.floor((yl-w[1])*k))), hi = Math.min(BINS-1,Math.floor((yh-w[1])*k)); ts.length = 0; ts.push(0,1);
    for (let n = lo; n <= hi; n++) for (const j of B[n]) {
      const ax = F[j], ay = F[j+1], bx = F[j+2], by = F[j+3]; if ((ax > xh && bx > xh) || (ax < xl && bx < xl)) continue;
      const s0 = dx*(ay-y0)-dy*(ax-x0), s1 = dx*(by-y0)-dy*(bx-x0); if ((s0 >= 0) === (s1 >= 0)) continue;
      const q = s0/(s0-s1), t = Math.abs(dx) > Math.abs(dy) ? (ax+q*(bx-ax)-x0)/dx : (ay+q*(by-ay)-y0)/dy; if (t > 0 && t < 1) ts.push(t);      // the same crossing met in two strips adds a zero-length piece
    }
    if (ts.length > 2) ts.sort((a,b) => a-b);
    for (let m = 0; m+1 < ts.length; m++) {
      if (ts[m+1] === ts[m]) continue; const h = (ts[m]+ts[m+1])/2, mx = x0+h*dx, my = y0+h*dy, n = my > w[3] ? BINS : Math.min(BINS-1,Math.floor((my-w[1])*k)); if (n < 0 || n >= BINS || mx < w[0] || mx > w[2]) continue; let inside = false;
      for (const j of B[n]) { const ay = F[j+1], by = F[j+3]; if ((ay > my) !== (by > my) && F[j]+(my-ay)/(by-ay)*(F[j+2]-F[j]) < mx) inside = !inside; }
      if (inside) sum += (x0+ts[m]*dx-ox)*(y0+ts[m+1]*dy-oy)-(x0+ts[m+1]*dx-ox)*(y0+ts[m]*dy-oy);
    }
  }
  return sum/2;
}
export const stats = { calls: 0 };
export function overlap(a, b) {                           // shared area, mm2
  stats.calls++; if (!a.length || !b.length) return 0;
  const p = box(a), q = box(b); q[0] += DX; q[1] += DY; q[2] += DX; q[3] += DY; const w = [Math.max(p[0],q[0]), Math.max(p[1],q[1]), Math.min(p[2],q[2]), Math.min(p[3],q[3])]; if (w[0] >= w[2] || w[1] >= w[3]) return 0;
  const E = edges(a,w), F = edges(b,w,DX,DY); sortEdges(E,bins[0],w); sortEdges(F,bins[1],w); return Math.abs(half(E,F,bins[1],w)+half(F,E,bins[0],w));
}
const round = (x, n) => { const k = 10**n; return Math.round(x*k)/k; };
const mod = (a, n) => ((a%n)+n)%n;
const near9 = x => 9*Math.round(x/9);                    // for the wording of a jam
const HOP = 2;                                           // degrees. The fastest things here are the carry arms, 1.73 in a step; no wheel, sector or lever is ever moved more than 1
// Where carry arm n stands round its shaft, counted from the lowest (0). Thirty arms, 22.5 degrees apart, but 45 between the 15th and 16th, so each arm of the upper run stands right above one of the lower (A/171; Swade pp. 36, 41)
export const HELIX = n => 22.5*(n+(n > 14 ? 1 : 0));
export const digits = (n, size = 3) => [...BigInt(n).toString().padStart(size,'0').slice(-size)].map(Number);      // any number of figures; long numbers as text or BigInt
export const read = (w, sign, base = 10) => w.map(x => mod(Math.round(sign*x/9),base)).join('');      // done outside the machine: which figure faces you

export function makeEngine(D) {
  const G = Object.fromEntries(Object.entries(D.shapes).map(([k,v]) => [k, toShape(v)])), { W, C, SC, RC, LD, TH, A_SL, A_SR, TOL, SEAT, OUT, HALF, C1, E, V_, D_ } = D, TG = D.TG ?? 180-TH;      // TG: the giving wheel's side that faces the sector
  // Answers are remembered. Angles are first rounded to a millionth of a degree, or the same place reached by two routes would count as two
  const memo = f => { const m = new Map(); return (...a) => { for (let i = 0; i < a.length; i++) if (typeof a[i] === 'number') a[i] = Math.round(a[i]*1e6)/1e6; const k = a.join(); let v = m.get(k); if (v === undefined) { v = f(...a); if (m.size > 60000) m.clear(); m.set(k, v); } return v; }; };
  // rotating parts are cut once near the working place, so only a few teeth are ever compared
  const pieces = new Map();
  const nearRot = (name, a, pa, h = 16) => { const b = Math.round((pa-a)/3)*3, k = name+mod(b,360)+'/'+h; let p = pieces.get(k); if (!p) pieces.set(k, p = near(G[name], b, h+4)); return near(turn(p,a), pa, h); };
  const nearWide = (name, a, pa) => { const b = Math.round((pa-a)/3)*3, k = name+mod(b,360)+'w'; let p = pieces.get(k); if (!p) pieces.set(k, p = near(G[name], b, 34)); return near(turn(p,a), pa, 30); };
  const push = (fixed, part, c, a, sign, limit) => { let n = 0; while (overlap(fixed, turn(part,a,c[0],c[1])) > TOL) { a += sign*.05; if (++n*.05 > limit) return null; } return a; };
  const pushp = (fixed, part, a, sign) => push(fixed, part, [0,0], a, sign, 9);
  const meshFree = (dn, dang, dc, da, part, pc, pa, a) => {
    const d = move(nearWide(dn,dang,da),dc[0],dc[1]), hit = q => overlap(d, move(nearRot(part,q,pa),pc[0],pc[1])) > .03; return [d,hit,a]; };
  const mesh = memo((dn, dang, dc, da, part, pc, pa, a, sign) => {      // one search for where two sets of teeth clear each other
    const [,hit] = meshFree(dn,dang,dc,da,part,pc,pa,a); if (!hit(a)) return a;
    for (let n = 1; n < 41; n++) for (const q of [a+sign*.05*n, a-sign*.05*n]) if (!hit(q)) return q;
    return null; });
  // the locks stand still, so every column's real rim is needed there: in the second adder, which is seen in a mirror, the wheels are turned back round first
  const area = g => overlap(g, g), alike = g => { const a = area(g), P = 9; for (let k = 1; k < 360/P; k++) if (a-overlap(g, turn(g, k*P)) > .06) return false; return true; }, same = !D.exact && alike(G.teeth), at0 = x => same ? x-9*Math.round(x/9) : x;
  const f = D.flip ? -1 : 1, back = g => D.flip ? mirror(g) : g, LA = Math.atan2(-LD[1],-LD[0])/RAD; G.rim_even = back(G.teeth); G.rim_odd = back(G.g_teeth); const rim = (n, x) => nearRot('rim_'+n, f*x, LA, 14);
  const lockAt = s => move(G.lock, -s*LD[0], -s*LD[1]);
  const lockStep = memo((n, r, s) => { const g = lockAt(s), hit = q => overlap(g, rim(n,q)); const h0 = hit(r); if (h0 <= .012) return r;
    for (let i = 1; i < 36; i++) for (const q of [i*.01,-i*.01]) if (hit(r+q) <= .012) return r+q;
    if (!(s < .12 && h0 < .06)) return null;
    let b = null; for (let i = -10; i < 11; i++) { const q = i*.01, h = hit(r+q); if (!b || h < b[0] || (h === b[0] && Math.abs(q) < b[1])) b = [h,Math.abs(q),r+q]; } return b[2]; });
  const lockClear = memo((n, r, s) => overlap(lockAt(s), rim(n,r)) <= .06);
  const lockHit = memo((n, r, s) => overlap(lockAt(s), rim(n,r)));
  // the wedge moves in small bites, so it can turn a wheel further than one search (0.35 deg) in a quarter degree of crank
  const lockSlide = (m, r0, s0, s1) => { let r = at0(r0); const o = r0-r; const n = Math.max(1, Math.ceil(Math.abs(s0-s1)/.1)); for (let i = 1; i <= n; i++) { r = lockStep(m, round(r,4), round(s0+(s1-s0)*i/n,4)); if (r === null) return null; } return r+o; };
  const hold = memo((v, r) => push(turn(G.horns,v,...W), G.teethNear(r), [0,0], r, -1, 12));
  const nudge = memo((v, w) => push(turn(G.nibNear(w),w), G.claw, W, v, 1, 12));
  const wheel = (sector, l, sign) => { const r = at0(l), x = mesh('s_all',sector,SC,A_SL,'teeth',[0,0],TH,r,sign); return x === null ? null : x+(l-r); };      // the receiving wheel, pushed by a sector until its teeth are clear
  const restoreLug = memo((T, s) => pushp(turn(G.s_T,T), G.s_lug, s, -1));
  const armPush = memo((arm, g) => pushp(turn(G.g_arm,arm), G.g_inner, g, -1));
  const follow = memo((s, g, l, sz) => {
    const w = []; if (sz < -1) w.push([move(nearWide('g_teeth',g,TG),...RC),A_SR]); if (sz < -HALF-1) w.push([nearWide('teeth',l,TH),A_SL]); if (!w.length) return s;
    const cost = e => w.reduce((t,[d,a]) => t+overlap(d, move(nearRot('s_all',e,a),...SC)), 0); let b = null;
    for (let i = 0; i <= 48; i++) { const q = (i%2 ? -1 : 1)*Math.ceil(i/2)*.05, c = cost(s+q); if (!b || c < b[0] || (c === b[0] && Math.abs(q) < b[1])) b = [c,Math.abs(q),s+q]; if (c <= .012) return s+q; }
    return b[2]; });
  const ha = Math.atan2(centre(G.horns)[1], centre(G.horns)[0])/RAD, sides = new Map();      // the horns only ever reach this side of the wheel, whichever teeth stand there
  G.teethNear = r => { const b = Math.round((ha-r)/9)*9, k = mod(b,360); let p = sides.get(k); if (!p) sides.set(k, p = near(G.teeth,b,60)); return p; };
  const ca = Math.atan2(centre(G.claw)[1], centre(G.claw)[0])/RAD, nibs = new Map();      // likewise the claw only meets this part of the nib ring
  G.nibNear = w => { const b = Math.round((ca-w)/3)*3, k = mod(b,360); let p = nibs.get(k); if (!p) nibs.set(k, p = near(G.nib,b,45)); return p; };
  function centre(g) { const b = box(g); return [(b[0]+b[2])/2,(b[1]+b[3])/2]; }
  const settle = v0 => { let i = 0; for (let j = 1; j < V_.length; j++) if (Math.abs(V_[j]-v0) < Math.abs(V_[i]-v0)) i = j;
    for (;;) { const n = [i-1,i+1].filter(j => j >= 0 && j < V_.length && D_[j] > D_[i]+1e-4); if (!n.length) return V_[i]; i = n.length > 1 && D_[n[1]] > D_[n[0]] ? n[1] : n[0]; } };
  const limit = (a, v) => { while (overlap(turn(G.limb,a+v,...W), G.tip) > .02) v -= .05; return v; };
  const value = (k, th, tab) => { const n = Math.floor((th+3)/360), r = th+3-360*n-3, t = tab[k]; let last = k === 'c' ? 0 : t[t.length-1][2], v = last;
    for (const [a,b,to] of t) { if (r >= b) v = to; else if (r > a) return v+(to-v)*(r-a)/(b-a); else break; } return v; };
  const KEYS = ['sz','gz','arm','T','dz','a','c','even','odd'];

  class Machine {
    constructor(left, right, { timing = D.museum, size = 3, levers = [...Array(size-1).keys()], late = timing.late ?? 36, start = 0, helix = HELIX } = {}) {
      Object.assign(this, { tab: timing, levers, late, helix, moved: false, i: start, prev: null, turns: 0, jam: null, size, l: digits(left,size).map(d => -9*d || 0), g: digits(right,size).map(d => 9*d), s: Array(size).fill(0), v: Array(size-1).fill(0) }); this.step(true); }
    get crank() { return -3+this.i*.25; }
    at(th) { return Object.fromEntries([...KEYS.map(k => [k, round(value(k,th,this.tab),5)]),['late',this.late]]); }
    step(first) {                                           // one quarter degree of crank
      if (this.jam) throw this.jam; if (!first) this.i++;
      const now = this.at(this.crank);  if (now.a < 0) now.a = 0;      // the reset arm may park a little clear of the levers; from there it touches nothing
      const P = this.prev || now, { l, g, s, v } = this, ph = round(mod(this.crank+3,360)-3,2);
      if (this.prev && !this.moved && KEYS.every(k => now[k] === P[k])) { this.now = now; return; }
      this.moved = false; this.now = now; const slide = n => round(OUT+(SEAT-OUT)*(1-now[n]),4), was = n => round(OUT+(SEAT-OUT)*(1-P[n]),4);
      const go = (x, was, level, part) => { if (x !== null && Math.abs(x-was) > HOP) J('a part would have to pass through another', level, part); return x; };
      const J = (m, level, part) => { this.jam = new Jam(m, { level, part, crank: ph }); throw this.jam; };
      // A driven wheel jams on its lock only if the drive pushes it further INTO the lock. A push of one search step (0.05 deg, about 0.04 mm) is
      // below what the drawings can tell: the wheel then stays put, and the next push is measured from the same place, so it cannot creep.
      const free = (n, x, j, was) => { if (lockClear(n,round(at0(x),4),slide(n))) return x; const at = q => lockHit(n,round(at0(q),4),slide(n)); if (at(x) <= at(was)+1e-6) return x; if (Math.abs(x-was) < .0501) return was;
        J(`the ${n === 'odd' ? 'right' : 'left'} wheel is driven while its lock is still in`, j, n+' lock'); };
      for (let j = 0; j < this.size; j++) {
        if (now.arm < P.arm && now.gz < E.ARM) {            // giving off
          let x = go(armPush(now.arm, g[j]), g[j], j, 'arm'); if (x === null) J('the drive arm is stuck', j, 'arm'); if (Math.abs(x-g[j]) > 1e-6) x = free('odd', x, j, g[j]); g[j] = x;
          if (now.sz < E.GIVE) {
            const s2 = mesh('g_teeth',g[j],RC,TG,'s_all',SC,A_SR,s[j],1); if (s2 === null) J('the sector is stuck', j, 'sector'); s[j] = s2;
            if (now.sz < E.TAKE) { x = wheel(s[j],l[j],-1); if (x === null) J('the receiving wheel is stuck', j, 'left wheel'); l[j] = Math.abs(x-l[j]) > 1e-6 ? free('even', x, j, l[j]) : x; }
          }
        }
        if (now.T < P.T) {                                  // restoring
          const q = go(restoreLug(now.T, s[j]), s[j], j, 'restoring arm'); if (q === null) J('the restoring arm is stuck', j, 'restoring arm'); s[j] = q;
          if (now.sz < E.GIVE) { const x = mesh('s_all',s[j],SC,A_SR,'g_teeth',RC,TG,g[j],1); if (x === null) J('the giving wheel is stuck', j, 'right wheel'); g[j] = Math.abs(x-g[j]) > 1e-6 ? free('odd', x, j, g[j]) : x; }
          if (now.sz < E.TAKE) { const x = wheel(s[j],l[j],1); if (x === null) J('the sector drags the receiving wheel', j, 'left wheel'); l[j] = Math.abs(x-l[j]) > 1e-6 ? free('even', x, j, l[j]) : x; }
        }
        for (const [n,w] of [['even',l],['odd',g]]) {        // locks
          const x = lockSlide(n, w[j], was(n), slide(n)); if (x === null) J(`the ${n === 'odd' ? 'right' : 'left'} lock meets a wheel ${Math.abs(w[j]-near9(w[j])).toFixed(1)} degrees out of place`, j, n+' lock');
          if (Math.abs(x-w[j]) > 2e-4) { w[j] = x;
            if (now.sz < E.GIVE) { s[j] = follow(s[j], g[j], round(at0(l[j]),4), n === 'even' ? now.sz : -HALF);
              if (n === 'odd' && now.sz < E.TAKE) { const q = wheel(s[j],l[j],-1); if (q === null) J('the sector is squeezed between two wheels', j, 'sector'); l[j] = q; } } }
        }
      }
      for (let i = this.size-2; i >= 0; i--) {
        if (!this.levers.includes(i)) continue; const z = v[i];
        if (now.a === 0) {
          v[i] = go(nudge(v[i], round(mod(l[i+1],360),4)), z, i, 'lever'); if (v[i] === null) { v[i] = z; J('the warning claw is stuck', i+1, 'lever'); }
          const arm = x => now.dz < E.PAD ? push(turn(G.blk,C1+this.late+this.helix(this.size-2-i)+now.c,...C), G.pad, W, x, 1, 25) : x;
          const m = go(arm(v[i]), v[i], i, 'carry arm'); if (m === null) J('the carry arm is stuck', i, 'carry arm'); v[i] = m; if (v[i] === z) v[i] = arm(settle(z)) ?? J('the carry arm is stuck', i, 'carry arm');
          if (now.dz < E.HORN) { const r = at0(l[i]), h = hold(v[i], round(r,4)), x = h === null ? null : go(h+(l[i]-r), l[i], i, 'lever'); if (x === null) J('the carry lever is stuck in the wheel', i, 'lever');
            if (Math.abs(x-l[i]) > 2e-4 && !lockClear('even',round(at0(x),4),slide('even'))) J('a carry pushes a wheel the lock still holds', i, 'even lock');
            if (l[i]-x > .3 && now.sz < E.TAKE) J('a carry pushes a wheel still joined to the sectors', i, 'left wheel'); l[i] = x; }
        } else v[i] = limit(now.a, v[i]);
      }
      if (now.a === 0 && P.a > 0) for (let i = 0; i < v.length; i++) v[i] = settle(v[i]);
      this.prev = now;
    }
    turnTo(n) { while (this.i < n*1440) this.step(); return [read(this.l,-1), read(this.g,1)]; }
  }
  return { Machine, G, D, value, same };
}
