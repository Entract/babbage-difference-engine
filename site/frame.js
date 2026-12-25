// The frame round the whole engine: frame.json, made by plan/sources/de2/clean/claude/frame.py from Babbage's framing sheets. It stands still; nothing here moves anything.
import * as T from 'three'; const PITCH = 25.4, UP = 28*PITCH;
export const IRON = 0x39443f;
function flat(p) {                                        // a flat piece, stood up on whichever axis it is thick along
  const [ring,...holes] = p.rings.map(r => r.map(([x,y]) => new T.Vector2(x,y))), s = new T.Shape(ring); s.holes = holes.map(h => new T.Path(h)); const [a,b] = p.span, g = new T.ExtrudeGeometry(s,{ depth: b-a, bevelEnabled: false }).translate(0,0,a), v = g.attributes.position;
  if (p.axis !== 'z') { for (let i = 0; i < v.count; i++) { const [x,y,z] = [v.getX(i),v.getY(i),v.getZ(i)]; p.axis === 'x' ? v.setXYZ(i,z,x,y) : v.setXYZ(i,x,z,y); }      // (y, z, x) keeps the faces outward; (x, z, y) turns them over
    if (p.axis === 'y') for (let i = 0; i < v.count; i += 3) { const q = [v.getX(i+1),v.getY(i+1),v.getZ(i+1)]; v.setXYZ(i+1,v.getX(i+2),v.getY(i+2),v.getZ(i+2)); v.setXYZ(i+2,...q); } g.computeVertexNormals(); }
  return g; }
export function pieces(F) { return F.parts.map(p => { const g = p.axis === 'turned' ? new T.LatheGeometry(p.prof.map(q => new T.Vector2(...q)),40).rotateX(Math.PI/2).translate(p.at[0],p.at[1],0) : flat(p), m = new T.Mesh(g); m.userData.card = [p.name,p.note,p.src,'']; m.userData.mat = p.mat; m.name = p.name; return m; }); }
// the shafts, stops and locks are carried on to the plates that hold them. For 31 figures only
export function reach(info, F) { const grow = (n, lo, hi) => { for (const p of info.bodies[n].prisms) if (p[2]-p[1] > 40) { if (lo !== null) p[1] = Math.min(p[1],lo); p[2] = Math.max(p[2],hi); } }, [lo,hi] = F.face;
  for (const n of ['comb_l','sector_stop']) grow(n,lo,hi); for (const n of ['warning_shaft','drive_l','restorer']) grow(n,null,hi+34); grow('carry_shaft',null,hi+14); grow('lock_l',null,hi+14); }
export async function data() { return (await fetch('frame.json')).json(); }
export function frame(F, drive) {
  const G = new T.Group(), dark = new T.MeshStandardMaterial({ color: IRON, metalness: .45, roughness: .55 }), plate = new T.MeshStandardMaterial({ color: 0x8d9391, metalness: .8, roughness: .38 }), bright = new T.MeshStandardMaterial({ color: 0xa7acb0, metalness: .9, roughness: .32 }), brass = new T.MeshStandardMaterial({ color: 0xb58a48, metalness: .85, roughness: .34 }), by = { steel: bright, brass };
  for (const m of pieces(F)) { m.material = by[m.userData.mat] ?? (/late/.test(m.name) ? plate : /spindle|Bar support|axle/.test(m.name) ? bright : dark); G.add(m); }
  drive.links.traverse(o => { if (o.userData.axle) o.visible = false; });      // the real axles, from beam to beam, take the place of the short pins
  // the six lower bars run on to the left-hand support
  const { CH, LF, LF3 } = drive.joints; for (const p of [CH.even,CH.odd,LF.gz,LF.dz,LF3.gz,LF3.dz]) { const C = p.C, top = C.top ?? drive.K.bar; let x = 1e9; p.bar.traverse(o => { if (o.isMesh) { o.geometry.computeBoundingBox(); x = Math.min(x,o.geometry.boundingBox.min.x+o.position.x); } }); const w = x-F.bars[0], g = new T.BoxGeometry(w,2*C.half,C.depth).translate(x-w/2,-C.ybar,top-C.depth/2), o = new T.Mesh(g,p.bar.children[0].material); o.userData.card = p.bar.children[0].userData.card; p.bar.add(o); }
  return G; }
