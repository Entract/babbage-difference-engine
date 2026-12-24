// What holds the carry shaft still between two carries: a disc with one notch (2D, A/165) and a roller on a sprung bell crank (6J on 4G, A/160). The roller's place comes from touching the disc's outline, nothing else
const RAD = Math.PI/180;
export function makeDetent(g) {
  const P = g.register[0], [r] = g.radii, n = g.pivot, a = [g.roller[0]-n[0],g.roller[1]-n[1]];
  const at = s => { const c = Math.cos(s*RAD), d = Math.sin(s*RAD); return [n[0]+a[0]*c-a[1]*d,n[1]+a[0]*d+a[1]*c]; };
  const gap = (turn, s) => { const [X,Y] = at(s), c = Math.cos(turn*RAD), d = Math.sin(turn*RAD), x = X*c+Y*d, y = Y*c-X*d; let m = 1e9, In = false; for (let i = 0, j = P.length-1; i < P.length; j = i++) { const [x1,y1] = P[j], [x2,y2] = P[i], u = x2-x1, v = y2-y1, t = Math.max(0,Math.min(1,((x-x1)*u+(y-y1)*v)/(u*u+v*v))); m = Math.min(m,Math.hypot(x-x1-t*u,y-y1-t*v)); if ((y1 > y) !== (y2 > y) && x < x1+u*(y-y1)/v) In = !In; } return (In ? -m : m)-r; };
  // turn: the carry shaft, degrees from its rest. The spring pulls the roller in as far as the disc lets it
  return { at, gap, swing(turn) { let s = 8; if (gap(turn,s) < 0) return s; while (s > -3 && gap(turn,s-.25) >= 0) s -= .25; let lo = s-.25, hi = s; for (let i = 0; i < 12; i++) { const m = (lo+hi)/2; if (gap(turn,m) >= 0) hi = m; else lo = m; } return hi; } };
}
