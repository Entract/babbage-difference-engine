// The second adder: the sixth column giving to the fifth. Seen in a mirror it is the first adder again (every other column is handed the other way, as the museum built it),
// except that the giving wheel is now on the left and the receiving wheel on the right. So the teeth meet at other places round the rims, and parts must be turned a little to mesh:
// rho turns the whole fifth column (wheels, levers and carry arms) about its axis; psi turns the sectors on theirs, on top of the turn already in the stored outline.
// Both are nought since t-142: the stored column itself stands two degrees round from Babbage's sheet, and its mirror image two degrees the other way (web_export.py). Swade p. 48: the museum did the same, by 2 1/4 degrees. So every column is the exact mirror of its neighbour, and all the carry shafts stand on one line.
export const RHO = 0, PSI = 0;
const RAD = Math.PI/180, rot = (p, a) => { const c = Math.cos(a*RAD), s = Math.sin(a*RAD); return [c*p[0]-s*p[1], s*p[0]+c*p[1]]; }, spin = (rs, a) => rs.map(r => r.map(p => rot(p,a))), dir = p => Math.atan2(p[1],p[0])/RAD;
export function second(D, rho = RHO, psi = PSI) {
  const S = D.shapes, SC = rot([D.SC[0]-D.RC[0],D.SC[1]],-rho), RC = rot([-D.RC[0],0],-rho), g = a => spin(a,9-rho), s = a => spin(a,psi-rho), aR = dir([RC[0]-SC[0],RC[1]-SC[1]]), TH = dir(SC);      // the stored giving wheel stands nine degrees, one figure, further back for the first adder
  return { ...D, flip: true, SC, RC, TH, A_SL: TH+180, A_SR: aR, TG: aR+180, shapes: { ...S, g_arm: g(S.g_arm), g_inner: g(S.g_inner), g_teeth: g(S.g_teeth), s_all: s(S.s_all), s_T: s(S.s_T), s_lug: s(S.s_lug) } }; }
