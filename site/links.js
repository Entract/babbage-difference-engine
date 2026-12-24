// From the cam's follower to the lock, by lengths alone: arm, bar, bell crank, link, lock. Lengths from A/159 and A/160 (links.json). Angles in degrees, + clockwise on the sheet; mm.
const RAD = Math.PI/180, rot = (p, a) => { const c = Math.cos(a*RAD), s = Math.sin(a*RAD); return [c*p[0]-s*p[1], s*p[0]+c*p[1]]; };
const root = (f, a, b) => { let fa = f(a); for (let i = 0; i < 48; i++) { const m = (a+b)/2, fm = f(m); if ((fm > 0) === (fa > 0)) { a = m; fa = fm; } else b = m; } return (a+b)/2; };
// q: how far the follower's shaft has turned from "lock shut". Out come: the bar's slide, the bell crank's turn, the link's lower pin and tilt, the lock's lift and its way out of the teeth
export function chain(C, q) {
  const bar = rot(C.p,q)[0]-C.p[0], t = root(a => rot(C.b,a)[0]-C.b[0]-bar,-30,30), o = rot(C.v,t), de = [o[0]-C.v[0], o[1]-C.v[1]], L = Math.hypot(...C.rod);
  const at = h => [C.rod[0]-C.k*h-de[0], C.rod[1]-h-de[1]], lift = root(h => Math.hypot(...at(h))-L,-de[1]-8,-de[1]+8), r = at(lift);
  return { bar, t, de, lift, out: C.k*lift, tilt: (Math.atan2(r[1],r[0])-Math.atan2(C.rod[1],C.rod[0]))/RAD };
}
export const shut = f => f.th.reduce((m,x) => Math.abs(x) > 3 ? m : Math.abs(x-far(f)) > Math.abs(m-far(f)) ? x : m, 0);      // the end of the swing at which the lock is shut
const far = f => f.th.reduce((m,x) => Math.abs(x) > Math.abs(m) ? x : m, 0);
export const swing = (f, step, th) => { const n = f.th.length, x = (((th%360)+360)%360)/step, i = Math.floor(x)%n; return f.th[i]+(f.th[(i+1)%n]-f.th[i])*(x-Math.floor(x)); };
// The same for a shaft that rises and falls: bar, rocker about H, fork. `down`: how far the shaft drops from its resting height
export function rocker(C, q) { const bar = rot(C.p,q)[0]-C.p[0], t = root(a => rot(C.b,a)[0]-C.b[0]-bar,-30,30), o = rot(C.v,t); return { bar, t, down: o[1]-C.v[1] }; }
// the same rocker held by its handle, not by the cams: t is its angle
export function held(C, t) { return { bar: rot(C.b,t)[0]-C.b[0], t, down: rot(C.v,t)[1]-C.v[1] }; }
export const rest = (C, f, step) => { const v = []; for (let a = C.rest[0]; a <= C.rest[1]; a++) v.push(swing(f,step,a)); return v.sort((x,y) => x-y)[v.length>>1]; };      // the follower's usual place while the shaft rests high
// A shaft turned by link, rack and toothed segment. The link's far pin rides on the rack's bar, which can only slide; the teeth do the rest. slide: mm along the engine; turn: degrees, + clockwise on the plan
export function turner(C, q) { const o = rot(C.p,q), d = [o[0]-C.p[0], o[1]-C.p[1]], L = Math.hypot(...C.rod), dy = C.rod[1]-d[1], slide = d[0]+Math.sign(C.rod[0])*Math.sqrt(L*L-dy*dy)-C.rod[0]; return { slide, turn: C.side*slide/C.R/RAD, pin: d, tilt: (Math.atan2(dy,C.rod[0]+slide-d[0])-Math.atan2(C.rod[1],C.rod[0]))/RAD }; }
function thin(y, tol) {                                       // straight pieces, true to within tol
  y.at(-1)[1] = y[0][1]; const keep = [0], go = (i, j) => { let w = 0, k = -1; for (let n = i+1; n < j; n++) { const e = Math.abs(y[i][1]+(y[j][1]-y[i][1])*(y[n][0]-y[i][0])/(y[j][0]-y[i][0])-y[n][1]); if (e > w) { w = e; k = n; } } if (w > tol) { go(i,k); go(k,j); } else keep.push(j); };
  go(0,y.length-1); return keep.slice(1).map((j,n) => [y[keep[n]][0],y[j][0],+y[j][1].toFixed(5)]);
}
const turnOf = (step, f) => { const y = []; for (let a = -3; a <= 357; a += step) y.push([a,f(a)]); return y; };
// The adder's timing tables, taken from the linkages: locks 0 = shut, 1 = the withdrawal drawn on A/160; shafts in mm. No table of times goes in.
export const lockTable = (C, f, step, stroke, late = 0) => { const s0 = shut(f); return thin(turnOf(step, a => chain(C,swing(f,step,a-late)-s0).out/stroke),.004); };
export const liftTable = (C, f, step) => { const s0 = rest(C,f,step); return thin(turnOf(step, a => -rocker(C,swing(f,step,a)-s0).down),.02); };
// Where the segment is keyed on its shaft: C.set.at = the shaft's angle either at rest or at the far end of the stroke. Babbage's sheets don't say; ours to choose, once, as a fitter would
export function keyed(C, f, step) { if (!C.set.far) return turner(C,rest(C,f,step)).turn-C.set.at; let far = 0; const r = turner(C,rest(C,f,step)).turn; for (let a = 0; a < 360; a += step) { const t = turner(C,swing(f,step,a)).turn-r; if (Math.abs(t) > Math.abs(far)) far = t; } return r+far-C.set.at; }
export const turnTable = (C, f, step) => { const s0 = keyed(C,f,step); return thin(turnOf(step, a => turner(C,swing(f,step,a)).turn-s0),.05); };
// Babbage's lock cams exactly as drawn, in place of ours (locks-drawn.json), with the carry setting that suited them best. A control
export const asDrawn = (D, drive, old) => [{ ...D, cams: { ...D.cams, c: old.c, late: old.late } },{ ...drive, followers: { ...drive.followers, ...Object.fromEntries(Object.entries(old.followers).map(([k,f]) => [k,{ ...drive.followers[k], ...f }])) } }];
export const linked = (D, drive, links, late = 0) => ({ ...D.cams, ...Object.fromEntries(Object.entries(links.chains).map(([n,C]) => [n, lockTable(C,drive.followers[C.cams],drive.step,D.OUT-D.SEAT,n === 'even' ? late : 0)])),
  ...Object.fromEntries(Object.entries(links.lifts).map(([n,C]) => [n, liftTable(C,drive.followers[C.cams],drive.step)])),
  ...Object.fromEntries(Object.entries(links.turns).map(([n,C]) => [n, turnTable(C,drive.followers[C.cams],drive.step)])) });
// The same for the second adder, on the clock and in the mirror that second.js uses: half a turn later, every turning motion seen the other way round. Its receiving column is locked by bar 13A, its giving column by 12A
export function linked2(D, drive, links) {
  const S = links.second, st = drive.step, F = C => drive.followers[C.cams], on = f => turnOf(st, a => f(a+180)), lock = C => { const s0 = shut(F(C)); return thin(on(a => chain(C,swing(F(C),st,a)-s0).out/(D.OUT-D.SEAT)),.004); };
  return { ...D.cams, even: lock(S.chains.odd), odd: lock(links.chains.even), ...Object.fromEntries(Object.entries(S.lifts).map(([n,C]) => { const s0 = rest(C,F(C),st); return [n, thin(on(a => -rocker(C,swing(F(C),st,a)-s0).down),.02)]; })),
    ...Object.fromEntries(Object.entries(S.turns).map(([n,C]) => { const s0 = keyed(C,F(C),st); return [n, thin(on(a => s0-turner(C,swing(F(C),st,a)).turn),.05)]; })) }; }
