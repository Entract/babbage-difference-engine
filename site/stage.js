// The picture, shared by the story (index.html) and the workshop (workshop.html): the traced adder, the cams and links, their two ways of being painted, and how a worked-out frame is shown.
// It draws what the engine in worker.js has found; it works nothing out itself.
import * as T from 'three'; import { RoomEnvironment } from './vendor/RoomEnvironment.js'; import { makeDrive, SRC, paintAs } from './drive.js'; import { METAL } from './metal.js'; import { HELIX } from './engine.js'; import { holdData, solidOf, sprung, squeeze } from './hold.js';
export { T, SRC, METAL, paintAs }; const RAD = Math.PI/180;
export const gl = new T.WebGLRenderer({ antialias: true, alpha: true }); gl.setPixelRatio(Math.min(devicePixelRatio,2)); gl.toneMapping = T.ACESFilmicToneMapping; gl.xr.enabled = true;
export const scene = new T.Scene(), cam = new T.PerspectiveCamera(32,1,.01,20), rig = new T.Group(), M = new T.Group(); scene.add(rig); rig.add(M); M.scale.setScalar(.001); M.rotation.x = -Math.PI/2; M.position.set(-.088,0,.03);
scene.environmentIntensity = .62; scene.environment = new T.PMREMGenerator(gl).fromScene(new RoomEnvironment(),.04).texture; const sun = new T.DirectionalLight(0xffffff,.9); sun.position.set(-.5,1,.6); scene.add(sun);
const mat = (c,m,r) => new T.MeshStandardMaterial({ color: c, metalness: m, roughness: r }), KIND = { l:[0xc98a45,.85,.34], g:[0xb39a4e,.85,.34], s:[0x2f8f98,.6,.36], lever:[0xe07b1f,.55,.35], support:[0x6d7376,.8,.45], box:[0x8a7a52,.8,.42], detent:[0x3f9a55,.4,.4], arm:[0x3a68b4,.6,.34], lock:[0x9a4a94,.4,.4], drive_g:[0x3a68b4,.6,.34], restorer:[0xb9a832,.55,.4], stop:[0xb84436,.4,.45], steel:[0xa7acb0,.9,.32] };
// two ways to paint: by the job each part does, or as the metals Babbage would have used (gunmetal wheels, iron and steel for the rest)
let real = false; const REAL = { l: 0xb58a48, g: 0xb58a48, s: 0xa87d40, lever: 0x9ba1a3, support: 0x5d6467, box: 0xa98a52, detent: 0x7d8487, arm: 0xa9aeb0, drive_g: 0xa9aeb0, restorer: 0xa9aeb0, lock: 0x8a9194 };
export function dress(as) { real = as; paintAs(as); glow([]); }
export const kindOf = n => /^[lgs]\d+$/.test(n) ? n[0] : n.replace(/\d+$/,''), paint = k => mat(...(KIND[k] || (k.startsWith('lock') ? KIND.lock : /stop|zero/.test(k) ? KIND.stop : KIND.steel)));
export const body = {}; export let info, drive; let H; const here = () => info; let K; export const setup = k => K = k;
export function prism(tris, z0, z1, px, py) {                     // flat triangles top and bottom, walls along the edges used once
  const p = [], e = new Map(), key = (x,y) => x.toFixed(3)+','+y.toFixed(3);
  for (let i = 0; i < tris.length; i += 6) { let [a,b,c,d,f,g] = tris.slice(i,i+6); if ((c-a)*(g-b)-(f-a)*(d-b) < 0) [c,d,f,g] = [f,g,c,d];
    p.push(a-px,b-py,z1, c-px,d-py,z1, f-px,g-py,z1, a-px,b-py,z0, f-px,g-py,z0, c-px,d-py,z0);
    for (const [x,y,u,v] of [[a,b,c,d],[c,d,f,g],[f,g,a,b]]) { const r = key(u,v)+'|'+key(x,y); if (e.has(r)) e.delete(r); else e.set(key(x,y)+'|'+key(u,v),[x-px,y-py,u-px,v-py]); } }
  for (const [x,y,u,v] of e.values()) p.push(x,y,z0,u,v,z0,u,v,z1, x,y,z0,u,v,z1,x,y,z1);
  return p;
}
export function digits(sign, at, base = 10, mirror = false) {                                // forty digits round the wheel; the lettering is ours
  const c = document.createElement('canvas'); c.width = 4096; c.height = 120; const x = c.getContext('2d'); x.font = '700 104px "Segoe UI",sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#120b04';
  for (let k = 0; k < 40; k++) { const u = ((((at-sign*9*k+90)%360)+360)%360)/360*4096; if (mirror) { x.setTransform(-1,0,0,1,2*u,0); x.fillText(k%base,u,64); x.resetTransform(); } else x.fillText(k%base,u,64); } const t = new T.CanvasTexture(c); t.anisotropy = 8; t.colorSpace = T.SRGBColorSpace; return t; }
export function solid(n, id = '', prisms = null, info = here()) {                              // one part's metal, with the chosen change made to it
  const b = info.bodies[n], x = METAL[id], hit = x.body?.test(n), pos = [], c = Math.cos((x.turn || 0)*RAD), s = Math.sin((x.turn || 0)*RAD);
  (prisms || b.prisms).forEach(([i,z0,z1],k) => { if (!hit || !x.prisms.includes(k)) { for (const q of prism(info.tris[i],z0,z1,...b.pivot)) pos.push(q); return; }
    if (x.copies) { const t = info.tris[i], per = t.length/4, one = [0,1,2,3].map(q => t.slice(q*per,(q+1)*per)).sort((a,b) => b[1]-a[1]).find(q => q[0] < b.pivot[0]); for (let q = 0; q < x.copies; q++) { const c = Math.cos(2*Math.PI*q/x.copies), s = Math.sin(2*Math.PI*q/x.copies), w = one.slice(); for (let j = 0; j < w.length; j += 2) { const u = one[j]-b.pivot[0], v = one[j+1]-b.pivot[1]; w[j] = b.pivot[0]+u*c-v*s; w[j+1] = b.pivot[1]+u*s+v*c; } for (const y of prism(w,z0,z1,...b.pivot)) pos.push(y); } return; }
    if (!x.turn) return;
    const t = info.tris[i].slice(); for (let j = 0; j < t.length; j += 2) { const u = t[j]-b.pivot[0], v = t[j+1]-b.pivot[1]; t[j] = b.pivot[0]+u*c-v*s; t[j+1] = b.pivot[1]+u*s+v*c; } for (const q of prism(t,z0,z1,...b.pivot)) pos.push(q); });
  const g = new T.BufferGeometry(); g.setAttribute('position',new T.Float32BufferAttribute(pos,3)); g.computeVertexNormals(); return g;
}
const faces = []; let cut = ''; export function file(id) { for (const n of Object.keys(info.bodies)) if (METAL[id].body?.test(n) || METAL[cut].body?.test(n)) { const m = body[n].userData.mesh; m.geometry.dispose(); m.geometry = solid(n,id); } const base = METAL[id].base || 10; for (const [m,f] of faces) m.material.map = f[base] ??= digits(...f.of,base); cut = id; }
// How many figures a column has. The solids are stored for three; more are the same parts repeated upward, one inch apart, and the shafts, combs and locks made longer. The lowest three stay where they were, so the drive below still fits
export const upto = n => [...Array(n).keys()]; export let size = 3; const PITCH = 25.4, LEVEL = /^(l|g|s|lever|support|detent|arm)\d+$/, same = new Map();
function grow(d, n) {
  const H = (n-3)*PITCH, B = {}; if (n === 3) return;
  for (const [k,b] of Object.entries(d.bodies)) { if (LEVEL.test(k)) { const [,kind,j] = k.match(/^(\D+)(\d+)$/); if (j !== '0') continue; const count = /^[lgs]$/.test(kind) ? n : n-1; for (let i = 0; i < count; i++) B[kind+i] = { pivot: b.pivot, prisms: b.prisms.map(([q,a,c]) => [q,a+H-i*PITCH,c+H-i*PITCH]), first: kind, up: H-i*PITCH, plain: b.prisms }; continue; }
    const top = new Map(); for (const p of b.prisms) if (!top.has(p[0]) || p[1] > top.get(p[0])[1]) top.set(p[0],p); const out = [];
    for (const p of b.prisms) { const [q,a,c] = p; if (c-a > 40) { out.push([q,a,c+H]); continue; } out.push(p); if (top.get(q) === p) for (let i = 1; i <= n-3; i++) out.push([q,a+i*PITCH,c+i*PITCH]); }
    B[k] = { pivot: b.pivot, prisms: out }; }
  d.bodies = B; }
export const deepened = ([p,q,r,s]) => [p,[q[0],r[1],r[2]],[r[0],q[1],q[2]],s];      // the sectors' double-depth teeth always face the giving, right-hand wheel (Swade pp. 28, 56), so in the mirrored column the two runs change depth
function metalOf(n, k) {                                   // one part as a mesh. Repeated parts share one shape and are only set at their own height
  const b = info.bodies[n]; if (!b.first) return new T.Mesh(solid(n),paint(k)); if (!same.has(b.first)) same.set(b.first,solid(n,'',b.plain)); const m = new T.Mesh(same.get(b.first),paint(k)); m.position.z = b.up; return m; }
// the solids and the drive only, for columns.js, which sets out its own columns. Kept apart from the small engine above, so that a page can hold both
export async function parts(n, root = M) { const info = await (await fetch('model.json')).json(); grow(info,n); const drive = await makeDrive(); root.add(drive.group,drive.links); return { info, drive }; }
export const skin = k => { const m = paint(k); m.color.setHex(REAL[k] ?? 0x9aa0a2); return m; };
export async function load(n = 3) {
  const d = await (await fetch('model.json')).json(); grow(d,n); size = n; info = d; d.bodies.warning_shaft.prisms = d.bodies.warning_shaft.prisms.filter(p => p[2]-p[1] > 40);      // the ring the lever turns on belongs to the arm that carries it (hold.js)
  for (const n of Object.keys(d.bodies)) { const b = d.bodies[n], k = kindOf(n), o = new T.Group(), m = metalOf(n,k); m.userData.part = n; o.add(m); o.position.set(b.pivot[0],b.pivot[1],0); o.userData = { kind: k.startsWith('lock') ? 'lock' : k, base: o.position.clone(), mesh: m }; body[n] = o; M.add(o); }
  for (const [c,s,a] of [['l',1,-115.5],['g',-1,-64.5]]) { const t = digits(s,a), f = { 10: t, of: [s,a] }; for (let j = 0; j < size; j++) { const [,z0,z1] = d.bodies[c+j].prisms[1], g = new T.CylinderGeometry(43.1,43.1,7.9,160,1,true).rotateX(Math.PI/2), m = new T.Mesh(g,new T.MeshStandardMaterial({ map: t, transparent: true, roughness: .8 })), z = (z0+z1)/2+5; m.position.z = z; body[c+j].add(m); faces.push([m,f]);
    const q = new T.Mesh(new T.ConeGeometry(1.8,5,4).rotateX(-Math.PI/2),new T.MeshBasicMaterial({ color: 0xd8241c })); q.position.set(d.bodies[c+j].pivot[0]+47.5*Math.cos(a*RAD),47.5*Math.sin(a*RAD),z+7); M.add(q); } }
  drive = await makeDrive(); M.add(drive.group,drive.links); blades(); H = await holdData();
  // the carry latch as he drew it, with its spring box (hold.js): the same solids as in the whole engine
  const at = d.bodies.support0.pivot, own = (list, [x,y]) => solidOf(list).translate(-x,-y,0), Q = H.spring, fine = { support: own(H.support,at), detent: own(H.latch,d.bodies.detent0.pivot), latch_box: own(H.latchbox,at), box_screw: own(H.boxscrew,at), latch_spring: sprung(Q) };
  for (const j of upto(size-1)) { const p = body['support'+j], q = body['detent'+j], up = (size-3-j)*PITCH; p.add(q); q.position.sub(p.userData.base); q.userData.base = q.position.clone(); for (const o of [p,q]) { o.userData.mesh.geometry = fine[o.userData.kind]; o.userData.mesh.position.z = up; }
    for (const [n,k] of [['latch_box','box'],['box_screw','steel'],['latch_spring','steel']]) { const o = body[n+j] = new T.Group(), m = new T.Mesh(fine[n],paint(k)); m.userData.part = n; m.position.z = up; o.add(m); if (n === 'latch_spring') { o.position.set(Q.at[0]-at[0],Q.at[1]-at[1],0); o.rotation.z = Q.turn*RAD; } o.userData = { kind: k, base: o.position.clone(), mesh: m }; p.add(o); } }
}
export function pose(f) {
  if (!f || !info) return; const n = f.now, slide = k => K.OUT+(K.SEAT-K.OUT)*(1-n[k]), R = (k,a,dz=0) => { const o = body[k]; o.rotation.z = -a*RAD; o.position.z = dz; };
  for (let j = 0; j < size; j++) { R('l'+j,f.l[j]); R('g'+j,f.g[j]); R('s'+j,f.s[j],n.sz); }
  for (const j of upto(size-1)) { R('lever'+j,n.a+f.v[j],n.dz); R('support'+j,n.a,n.dz); let b = 0; for (let i = 1; i < K.V.length; i++) if (Math.abs(K.V[i]-f.v[j]) < Math.abs(K.V[b]-f.v[j])) b = i; body['detent'+j].rotation.z = -K.D[b]*RAD; body['latch_spring'+j].scale.x = 1-squeeze(H.spring,-K.D[b])/H.spring.long; R('arm'+j,K.C1+n.late+n.c+HELIX(size-2-j)); }
  R('warning_shaft',n.a,n.dz); R('drive_g',n.arm,n.gz); body.zero_g.position.z = n.gz; R('restorer',n.T,n.sz); R('carry_shaft',K.C1+n.late+n.c);
  for (const [k,L,s] of [['lock_l',info.LD,slide('even')],['lock_g',info.LD2,slide('odd')]]) body[k].position.set(body[k].userData.base.x-s*L[0],body[k].userData.base.y+s*L[1],0);
}
function blades() {                                         // carry each lock's blade on down to the foot that the link holds
  for (const [k,n] of [['lock_l','even'],['lock_g','odd']]) { const b = info.bodies[k], pos = prism(info.tris[b.prisms[0][0]],drive.K.chains[n].shoulder,b.prisms[0][1],...b.pivot), g = new T.BufferGeometry(); g.setAttribute('position',new T.Float32BufferAttribute(pos,3)); g.computeVertexNormals(); const m = new T.Mesh(g,body[k].userData.mesh.material); m.userData.part = k; body[k].add(m); body[k].userData.blade = m; } }
export function stack(f, on, late = 0) {                      // the cams turn only when they are what moves the shafts
  if (!drive) return []; drive.group.visible = drive.links.visible = on; for (const k of ['lock_l','lock_g']) body[k].userData.blade.visible = on; if (!on) return []; const go = drive.pose(f.i/4-3,f.now.c,late); for (const [k,n] of [['lock_l','even'],['lock_g','odd']]) body[k].position.z = drive.lift[n]; return go; }
export function glow(list) {                                      // jammed parts turn red, everything else fades back
  for (const o of Object.values(body)) { const m = o.userData.mesh.material, on = list.includes(o); m.userData.c ??= m.color.getHex(); m.color.setHex(on ? 0xff1a10 : list.length ? 0x8b9192 : real ? REAL[o.userData.kind] ?? 0x9aa0a2 : m.userData.c); m.emissive.setHex(on ? 0x8a0a04 : 0); } }
export const RED = { 'even lock': ['lock_l','l'], 'odd lock': ['lock_g','g'], 'left wheel': ['l','s'], 'right wheel': ['g','s'], sector: ['s','g'], arm: ['drive_g','g'], 'restoring arm': ['restorer','s'], lever: ['lever','l'], 'carry arm': ['arm','lever'] };
export const redParts = jam => (RED[jam.part] || []).map(k => body[k+jam.level] || body[k]);

