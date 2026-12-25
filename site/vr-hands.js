// The hands in the headset: white cotton gloves, as a watchmaker wears them. They follow the fingers of whoever puts the controllers down; on a controller they lie as the real hand does, point, grip and hold.
// vr/glove.pack holds the right glove: its corners, up to four joints for each, and the twenty-five joints as WebXR names them. The left glove is its mirror image. How it was made: render/walk/gloves.py.
import * as T from 'three'; import { HEAD, FILM, LIT, own, unpack } from './vr.js';
const RAD = Math.PI/180, TAU = 2*Math.PI, GLOVE_V = HEAD+`uniform mat4 projectionMatrix, viewMatrix, uB[25]; uniform float uU, uFlip; in vec4 position; in vec4 normal; in vec4 tangent; in vec4 joint; in vec4 weight; in vec2 uv; out vec3 vW; out vec3 vN; out vec3 vT; out vec2 vU; out float vS; out float vA;
void main() { vec3 f = vec3(uFlip,1.,1.); mat4 m = uB[int(joint.x)]*weight.x+uB[int(joint.y)]*weight.y+uB[int(joint.z)]*weight.z+uB[int(joint.w)]*weight.w; vec4 p = m*vec4(position.xyz*uU*f,1.); vW = p.xyz/p.w; vN = mat3(m)*(normal.xyz*f); vT = mat3(m)*(tangent.xyz*f); vS = sign(tangent.w)*uFlip; vU = uv; vA = normal.w*.5+.5; gl_Position = projectionMatrix*viewMatrix*vec4(vW,1.); }`;
const GLOVE_F = HEAD+FILM+LIT+`uniform sampler2D uMap, uCotton; uniform float uTile; in vec3 vW; in vec3 vN; in vec3 vT; in vec2 vU; in float vS; in float vA;
void main() { vec3 t = texture(uMap,vec2(vU.x,1.-vU.y)).rgb; vec2 c = texture(uCotton,vU*uTile).rg*2.-1., q = (t.rg*2.-1.)*1.15+c*.38; vec3 N = normalize(vN), X = normalize(vT-N*dot(N,vT)), Y = cross(N,X)*vS, V = normalize(cameraPosition-vW); N = normalize(X*q.x+Y*q.y+N*sqrt(max(.08,1.-dot(q,q)*.8)));
 float ao = t.b*t.b*vA, nv = clamp(dot(N,V),0.,1.); vec3 e = lit(vW,N), white = vec3(.40,.392,.368), col = white*e*mix(ao,1.,.12)+lit(vW,normalize(N+V*.4))*.07*pow(1.-nv,2.5)*ao; o = vec4(film(col),1.); }`;      // darker than white cloth is: beside dark metal the eye takes it for white, and its folds and seams stay visible
const CHAIN = [['thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip'],...['index','middle','ring','pinky'].map(f => ['metacarpal','phalanx-proximal','phalanx-intermediate','phalanx-distal','tip'].map(p => `${f}-finger-${p}`))];
// how far each finger is bent, in degrees. Thumb: to the side, turned, and its three joints; the others: to the side, and their three joints
export const POSE = {
  rest: [[-9.6,-14.6,-.5,14.1,18.1],[-.6,8.8,68.1,30.4],[-1.7,67.5,65.3,35.3],[3.2,74,66.2,35.9],[4.4,81.8,53.5,34.9]],      // round a controller: the thumb on the stick, the index finger at the trigger, the others round the handle
  point: [[-9.6,-14.6,-.5,14.1,18.1],[-3,-8,4,3],[-1.7,67.5,65.3,35.3],[3.2,74,66.2,35.9],[4.4,81.8,53.5,34.9]],
  press: [[-9.6,-14.6,-.5,14.1,18.1],[-.6,14,78,36],[-1.7,71,68,38],[3.2,77,69,38],[4.4,84,56,37]],
  crank: [[-41,-41,-2,57,35],[1,60,64,32],[0,62,60,43],[0,54,55,47],[-1,31,57,36]],      // closed until thumb and fingers touch the crank's wooden handle, 35 millimetres thick: found by measuring
  hold: [[-12,-6,14,18,26],[-1,48,40,16],[0,50,44,18],[1,54,50,24],[3,58,54,28]] };

// where the right glove sits on a controller. WebXR says how a rod would lie in the fist, but on the controllers of a Quest 3 the hand leans 45 degrees further forward than that. Fitted to the maker's own model of the controller; pads and palm miss it by less than 5 millimetres
const SEAT = new T.Matrix4().set(.95824,.22958,-.17051,.01279,-.28528,.72586,-.62589,.00888,-.01993,.64839,.76105,.02707,0,0,0,1);

// the cloth: stitches of a fine knit, eight by eight on a piece of 6.4 millimetres, as slopes in red and green
function knit() { const n = 128, h = (x, y) => { x = (x+n)%n/16; y = (y+n)%n/16; const f = x%1, a = Math.abs(f*2-1), v = (y+.55*a)%1; return Math.pow(Math.sin(Math.PI*f),.7)*(.72+.28*Math.sin(TAU*v))*(1-.5*Math.exp(-(((a-.02)/.16)**2))); }, d = new Uint8Array(n*n*2); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const k = 2*(y*n+x), c = v => Math.max(0,Math.min(255,128-v*150)); d[k] = c(h(x+1,y)-h(x-1,y)); d[k+1] = c(h(x,y+1)-h(x,y-1)); } const t = new T.DataTexture(d,n,n,T.RGFormat); t.wrapS = t.wrapT = T.RepeatWrapping; t.magFilter = T.LinearFilter; t.minFilter = T.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.unpackAlignment = 2; t.needsUpdate = true; return t; }

export async function gloves(R, folder = 'vr/') {
  const pic = f => new T.TextureLoader().loadAsync(folder+f).then(t => { t.flipY = false; t.colorSpace = T.NoColorSpace; t.anisotropy = 4; return t; }), [[G,at],map] = await Promise.all([unpack(folder+'glove.pack',() => {}),pic('glove.webp')]), cotton = knit();
  const g = new T.BufferGeometry(), A = (K, name, key, n, norm = false) => g.setAttribute(name,new T.BufferAttribute(at(K,G[key]),n,norm)); A(Int16Array,'position','pos',4); A(Int8Array,'normal','nor',4,true); A(Int8Array,'tangent','tan',4,true); A(Uint8Array,'joint','joint',4); A(Uint8Array,'weight','weight',4,true); A(Uint16Array,'uv','uv',2,true); g.setIndex(new T.BufferAttribute(at(Uint16Array,G.tris),1));
  const id = Object.fromEntries(G.joints.map((n,i) => [n,i])), M = new T.Matrix4().makeScale(-1,1,1), E = new T.Matrix4(), q = new T.Quaternion(), e = new T.Euler(), X = new T.Vector3(1,0,0);
  function one(left) {
    const bind = G.bind.map(b => { const m = new T.Matrix4().fromArray(b); return left ? m.premultiply(M).multiply(M) : m; }), inv = bind.map(m => m.clone().invert()), step = CHAIN.map(c => c.map((n,i) => inv[id[i ? c[i-1] : 'wrist']].clone().multiply(bind[id[n]]))), B = bind.map(() => new T.Matrix4()), P = bind.map(m => m.clone()), root = new T.Matrix4(), now = POSE.rest.map(f => f.slice()), side = left ? -1 : 1;
    const mesh = new T.Mesh(g,own(GLOVE_V,GLOVE_F,{ ...R.air, uB: { value: B }, uU: { value: G.unit }, uFlip: { value: left ? -1 : 1 }, uMap: { value: map }, uCotton: { value: cotton }, uTile: { value: G.size/.64 } },{},left ? T.BackSide : T.FrontSide)); mesh.frustumCulled = false; mesh.matrixAutoUpdate = false; mesh.renderOrder = -10; mesh.visible = false; mesh.name = left ? 'left glove' : 'right glove'; R.scene.add(mesh);
    const bend = () => { P[id.wrist].copy(bind[id.wrist]); CHAIN.forEach((c,f) => { const a = now[f]; let up = P[id.wrist]; c.forEach((n,i) => { const m = P[id[n]].multiplyMatrices(up,step[f][i]); if (i < c.length-1) { if (f === 0) e.set(-a[2+i]*RAD,i ? 0 : a[0]*side*RAD,i ? 0 : a[1]*side*RAD,'YZX'); else e.set(i ? -a[i]*RAD : 0,i === 1 ? a[0]*side*RAD : 0,0,'YXZ'); m.multiply(E.makeRotationFromEuler(e)); } up = m; }); }); };
    const lay = () => { for (let i = 0; i < B.length; i++) B[i].multiplyMatrices(E.multiplyMatrices(root,P[i]),inv[i]); };
    // on a controller: at is its place in the room; goal a list like those of POSE; k how much of the way there in this picture
    function hold(place, goal, k) { now.forEach((f,i) => f.forEach((v,j) => { f[j] = v+(goal[i][j]-v)*k; })); bend(); root.copy(place); lay(); mesh.visible = true; }
    // the wearer's own fingers, as the headset reports them
    function follow(joints) { let n = 0; for (const name in id) { const j = joints[name]; if (!j || !j.visible) continue; n++; P[id[name]].copy(j.matrixWorld); } if (n < 20) { mesh.visible = false; return false; } root.identity(); lay(); mesh.visible = true; return true; }
    const joint = (name, to) => to.setFromMatrixPosition(E.multiplyMatrices(root,P[id[name]]));
    // where this hand holds things: between the pads of the thumb and of the first two fingers. In the frame of the fist; on a controller it is always the same
    function grasp() { const pad = f => { const a = new T.Vector3().setFromMatrixPosition(P[id[f+'-tip']]), b = new T.Vector3().setFromMatrixPosition(P[id[f+'-phalanx-distal']]); return a.lerp(b,.35); }, t = pad('thumb'), i = pad('index-finger').lerp(pad('middle-finger'),.5), across = i.clone().sub(t).normalize(), at = t.lerp(i,.5), out = at.clone().sub(new T.Vector3().setFromMatrixPosition(P[id['middle-finger-metacarpal']])).projectOnPlane(across).normalize(); return { at, across, out }; }
    const was = now.map(f => f.slice()); POSE.hold.forEach((f,i) => { now[i] = f.slice(); }); bend(); const seat = left ? new T.Matrix4().copy(M).multiply(SEAT).multiply(M) : SEAT, fixed = grasp(); was.forEach((f,i) => { now[i] = f; }); bend();
    function pinch(fist, live) { if (!live) return fixed; const g = grasp(), m = new T.Matrix4().copy(fist).invert(); return { at: g.at.applyMatrix4(root).applyMatrix4(m), across: g.across.transformDirection(m), out: g.out.transformDirection(m) }; }
    return { mesh, hold, follow, joint, pinch, now, side, root, P, id, palm: inv[id.wrist], seat, hide() { mesh.visible = false; } };
  }
  return { left: one(true), right: one(false), mix: (a, b, k) => a.map((f,i) => f.map((v,j) => v+(b[i][j]-v)*(Array.isArray(k) ? k[i] : k))) };
}
