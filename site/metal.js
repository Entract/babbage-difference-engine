// "Change the metal": each entry alters one traced outline and nothing else. The same change is made to the outline the engine uses and to the solid on screen.
const rot = (rs, a) => { const c = Math.cos(a*Math.PI/180), s = Math.sin(a*Math.PI/180); return rs.map(r => r.map(([x,y]) => [x*c-y*s, s*x+c*y])); };
const lugs = a => ({ body: /^g\d$/, prisms: [3], turn: a, shapes: S => ({ g_inner: rot(S.g_inner,a) }) });
// five nibs, 72 degrees apart, in place of four: every nib is the drawn one that the claw reads at rest, copied round the same rim
const fiveNibs = S => { const r = S.nib[0], A = p => Math.atan2(p[1],p[0])*180/Math.PI, up = r.filter(p => Math.hypot(...p) > 42.81 && Math.abs(A(p)+125) < 40).sort((p,q) => A(p)-A(q)), a0 = A(up[0]), a1 = A(up.at(-1)), out = [];
  for (let k = 0; k < 5; k++) { out.push(...rot([up],72*k)[0]); for (let a = a1+.5; a < a0+72; a += 3) out.push([42.8*Math.cos((a+72*k)*Math.PI/180),42.8*Math.sin((a+72*k)*Math.PI/180)]); } return { nib: [out] }; };
export const METAL = {
 '': { name: 'Nothing, all as traced', shapes: () => ({}) },
 nib: { name: 'File the nibs off the left wheels', body: /^l\d$/, prisms: [2], shapes: () => ({ nib: [] }) },
 eight: { name: 'Cut five nibs on the left wheels, not four', body: /^l\d$/, prisms: [2], copies: 5, base: 8, shapes: fiveNibs },
 pad: { name: 'File the pads off the carry levers', body: /^lever\d$/, prisms: [1,2], shapes: () => ({ pad: [] }) },
 glug: { name: 'File the lugs off the right wheels', body: /^g\d$/, prisms: [3], shapes: () => ({ g_inner: [] }) },
 plus: { name: 'Move the right wheels’ lugs one tooth on', ...lugs(9) },
 minus: { name: 'Move the right wheels’ lugs one tooth back', ...lugs(-9) },
 slug: { name: 'File the lugs off the sectors', body: /^s\d$/, prisms: [3], shapes: () => ({ s_lug: [] }) },
 teeth: { name: 'File the teeth off the sectors', body: /^s\d$/, prisms: [1,2], shapes: S => ({ s_all: S.s_all.map(r => r.map(([x,y]) => { const k = Math.min(1,46.9/Math.hypot(x,y)); return [x*k,y*k]; })) }) },
};
export const altered = (D, id) => ({ ...D, shapes: { ...D.shapes, ...METAL[id || ''].shapes(D.shapes) } });
