// Setting the starting numbers: the release lever lifts two arms out of their bars, and then the handles can raise the toothed sectors (A/159, A/163, A/168, A/177; setup.json).
// Contact only: the lever's tips push the jaws of each sleeve, a sleeve falls by its own weight, an arm in its slot holds the bar, and the spring drops into the notches.
import { Jam, overlap, toShape, turn } from './engine.js'; import { rest, rocker, swing } from './links.js';
const RAD = Math.PI/180, rect = ([a,b,c,d]) => toShape([[[a,c],[b,c],[b,d],[a,d]]]), shift = (g, x, y) => turn(g,0,0,0,x,y), rot = (p, a) => { const c = Math.cos(a*RAD), s = Math.sin(a*RAD); return [c*p[0]-s*p[1],s*p[0]+c*p[1]]; };
export function makeSetup(S, K, D) {
  const TOL = .02, STEP = .02, [px,pz] = S.pivot, cam = toShape([S.cam]), blade = toShape([S.blade]), room = S.plate-S.top, sides = { odd: K.lifts.sz, even: K.second.lifts.sz };
  const Q = Object.fromEntries(Object.entries(sides).map(([k,C]) => { const f = D.followers[C.cams], s = S.sleeves[k]; return [k,{ C, f, s0: rest(C,f,D.step), tip: toShape([s.tip]), jaws: s.jaws.map(rect), arm: toShape(s.arm[0]), tops: C.tops.map(t => toShape(t)), slot: S.bartop+(k === 'even' ? S.hornup : 0), under: s.under }]; }));
  const lever = (g, a) => turn(g,a,px,pz), slide = (C, t) => rot(C.b,t)[0]-C.b[0];      // a: the lever pulled, degrees
  class Setup { constructor(th) { this.th = th; this.a = 0; this.bend = 0; this.h = { odd: 0, even: 0 }; this.t = {}; for (const k in Q) this.t[k] = this.cams(k); this.settle(); }
    cams(k) { return rocker(Q[k].C,swing(Q[k].f,D.step,this.th)-Q[k].s0).t; }                // where the cams would hold the rocker
    free(k) { return Q[k].under+this.h[k] >= Q[k].slot; }
    down(k) { const C = Q[k].C; return rot(C.v,this.t[k])[1]-C.v[1]; }
    // does the arm, seen from above, share space with the walls of its slot? As traced it fits tightly, so a little always does; what counts is more than where the cams put it
    walls(k, t) { const q = Q[k], C = q.C, arm = turn(q.arm,swing(q.f,D.step,this.th)-q.s0,0,0,...C.pivot), b = slide(C,t); return q.tops.reduce((s,g) => s+overlap(shift(g,b,0),arm),0); }
    pull(d) { const n = Math.max(1,Math.ceil(Math.abs(d)/.1)); for (let i = 0; i < n; i++) { this.a += d/n; for (const k in Q) { const q = Q[k], tip = lever(q.tip,this.a);
          while (overlap(tip,shift(q.jaws[1],0,this.h[k])) > TOL) { this.h[k] += STEP; if (this.h[k] > room) throw new Jam('the sleeve meets the plate above it',{ part: 'setup' }); }
          for (;;) { const h = this.h[k]-STEP; if (h < 0 || overlap(tip,shift(q.jaws[1],0,h)) > TOL) break; if (q.under+h < q.slot && this.walls(k,this.t[k]) > this.walls(k,this.cams(k))+.5) { if (overlap(tip,shift(q.jaws[0],0,this.h[k])) > TOL) throw new Jam(`the ${k} arm stands on its bar and can’t drop into the slot`,{ part: 'setup' }); break; } this.h[k] = Math.max(0,h); } } this.settle(); } return this; }
    settle() { const c = lever(cam,this.a), at = b => turn(blade,b,...S.hang), hit = b => overlap(at(b),c) > .05; let b = this.bend; while (!hit(b-.1) && b > -8) b -= .1; while (hit(b) && b < 25) b += .1; this.bend = b; }
    // lift a handle by d degrees; gives back how far it went
    lift(k, d) { const n = Math.max(1,Math.ceil(Math.abs(d)/.05)), s = d/n, was = this.t[k]; for (let i = 0; i < n; i++) { const t = this.t[k]+s; if (!this.free(k) && this.walls(k,t) > Math.max(.3,this.walls(k,this.t[k]))) break; const o = this.t[k]; this.t[k] = t; if (this.down(k) < 0) { this.t[k] = o; break; } } return this.t[k]-was; }
    get state() { return { a: this.a, bend: this.bend, h: { ...this.h }, t: { ...this.t }, down: { odd: this.down('odd'), even: this.down('even') } }; } }
  return Object.assign(Setup,{ room, Q, TURN: 14.5 }); }
