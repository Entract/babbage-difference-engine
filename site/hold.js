// What carries the small stops of every column (t-160), and the collar the zero stops' yoke rides in: hold.json, made by plan/sources/de2/clean/claude/hold_parts.py from Babbage's sheets A/160, A/161, A/171 and A/176. It only draws.
import * as T from 'three';
export const holdData = async () => (await fetch('hold.json')).json();
// several flat pieces as one shape. p: outline and holes; d: from where to where it is thick; u: which way across, up and thick run; o: its place
export function solidOf(list) { const pos = []; for (const q of list) { const [ring,...holes] = q.p.map(r => r.map(([x,y]) => new T.Vector2(x,y))), s = new T.Shape(ring); s.holes = holes.map(h => new T.Path(h)); const [u,v,w] = q.u ?? [[1,0,0],[0,1,0],[0,0,1]], o = q.o ?? [0,0,0], g = new T.ExtrudeGeometry(s,{ depth: q.d[1]-q.d[0], bevelEnabled: false }).translate(0,0,q.d[0]).applyMatrix4(new T.Matrix4().set(u[0],v[0],w[0],o[0], u[1],v[1],w[1],o[1], u[2],v[2],w[2],o[2], 0,0,0,1)); for (const x of g.attributes.position.array) pos.push(x); }
  const g = new T.BufferGeometry(); g.setAttribute('position',new T.Float32BufferAttribute(pos,3)); g.computeVertexNormals(); return g; }
// the collar 2B under the figure wheels: a sleeve below the toothed segment, and above it a groove between two flanges, in which the yoke 7K sits
export const collar = (C, r, m) => new T.Mesh(new T.LatheGeometry([[r,C.bottom],[C.sleeve,C.bottom],[C.sleeve,-8],[18,-8],[18,8],[C.flange,8],[C.flange,C.groove[0]],[C.neck,C.groove[0]],[C.neck,C.groove[1]],[C.flange,C.groove[1]],[C.flange,C.top],[r,C.top],[r,C.bottom]].map(q => new T.Vector2(...q)),48).rotateX(Math.PI/2),m);
// the lock of an odd column: its point is taken off below cut, where the segment's teeth pass (ours; hold_parts.py says why)
export const shortened = (H, low, high) => solidOf([{ p: [H.lock.blade], d: [low,H.lock.cut] },{ p: [H.lock.full], d: [H.lock.cut,high] }]);
// a shaft with the seat of its key: one long seat, or one on each of n levels an inch apart
export const keyed = (s, n = 1) => { const list = []; let z = s.low; for (let j = 0; j < (s.single ? n : 1); j++) { const [a,b] = s.seat.map(v => v+j*25.4); list.push({ p: s.full, d: [z,a] },{ p: s.cut, d: [a,b] }); z = b; } list.push({ p: s.full, d: [z,s.high] }); return list; };
export const levels = (list, n) => [...Array(n).keys()].flatMap(j => list.map(q => ({ ...q, d: q.d.map(v => v+j*25.4) })));
// the spring in the box of a carry latch: it lies along x, from its closed end at 0 to the latch's stud at -long
export const sprung = Q => coil(Q.r,Q.wire,Q.turns,Q.long,12,5).rotateZ(-Math.PI/2).translate(0,0,Q.z);
// how many millimetres the latch presses that spring when it is tipped by so many degrees
export const squeeze = (Q, deg) => { const a = deg*Math.PI/180, c = Math.cos(a), s = Math.sin(a), [x,y] = Q.arm; return (x*c-y*s-x)*Q.ax[0]+(x*s+y*c-y)*Q.ax[1]; };
export function coil(r, w, turns, L, per = 14, sides = 6) {      // a coil spring along y, from 0 down to -L, closed at both ends: r to the middle of its wire, w the wire's radius
  const n = Math.round(turns*per), P = [], U = 2*Math.PI*turns, ring = [...Array(n+1).keys()].map(i => { const t = i/n, a = U*t, c = [r*Math.cos(a),-w-(L-2*w)*t,r*Math.sin(a)], g = [-r*Math.sin(a)*U,-(L-2*w),r*Math.cos(a)*U], l = Math.hypot(...g), h = g.map(v => v/l), e = [Math.cos(a),0,Math.sin(a)], f = [h[1]*e[2]-h[2]*e[1],h[2]*e[0]-h[0]*e[2],h[0]*e[1]-h[1]*e[0]]; return { c, q: [...Array(sides).keys()].map(k => { const b = 2*Math.PI*k/sides; return c.map((v,m) => v+w*(Math.cos(b)*e[m]+Math.sin(b)*f[m])); }) }; }), tri = (a, b, c) => P.push(...a,...b,...c);
  for (let i = 0; i < n; i++) for (let k = 0; k < sides; k++) { const j = (k+1)%sides, A = ring[i].q, B = ring[i+1].q; tri(A[k],A[j],B[j]); tri(A[k],B[j],B[k]); }
  for (let k = 0; k < sides; k++) { const j = (k+1)%sides; tri(ring[0].c,ring[0].q[j],ring[0].q[k]); tri(ring[n].c,ring[n].q[k],ring[n].q[j]); }
  const g = new T.BufferGeometry(); g.setAttribute('position',new T.Float32BufferAttribute(P,3)); g.computeVertexNormals(); return g; }
