// The clutch between the crank and the engine (t-154). The crank carries a bolt; the bolt drives the bevel wheel by a lug. When the page is full the wire pulls a lever across, and the lozenge on it stands where the bolt's long end comes by.
// The bolt runs up the lozenge's slope, tips, and slides off the lug. From then on the crank turns and the engine does not. All by contact, with Babbage's outlines from A/159 (clutch.json).
import { Jam, overlap, toShape, turn } from './engine.js'; const RAD = Math.PI/180;
export const LAST = 360;                                   // the bolt is set on the crank so that it lets go when his cycle of fifty ends. The sheet does not say where: ours
export function makeClutch(C, { lozenge = true, home = C.home } = {}) {
  const S = p => toShape([p]), bolt = S(C.bolt), lug = S(C.lug), body = S(C.body), loz = S(C.lozenge), r = (C.reach[0]+C.reach[1])/2, [x0,x1] = [C.bolt[5][0],C.bolt[4][0]], tilted = t => turn(bolt,-t,0,0), scoop = d => turn(loz,d,...C.pivot,0,0);
  // the bolt's long end where the lozenge can reach it, seen from above: psi degrees before the lowest point, coming from the front
  const end = (psi, t) => { const dx = r*Math.sin(t*RAD), f = r*Math.sin(psi*RAD), h = C.half*Math.cos(psi*RAD); return toShape([[[x0+dx,f-h],[x1+dx,f-h],[x1+dx,f+h],[x0+dx,f+h]]]); }, hits = (a, b) => overlap(a,b) > .01;
  const grips = t => hits(tilted(t),lug), most = (() => { let t = 0; while (t < 12 && !hits(tilted(t),body)) t += .01; return t; })(), free = (() => { let t = 0; while (grips(t)) t += .01; return t; })();
  class Clutch { constructor() { this.lever = 0; this.tilt = 0; this.first = null; }
    get out() { return !grips(this.tilt); }                 // nothing drives the engine any more
    step(psi, pull) { this.lever = Math.max(this.lever,Math.min(home,Math.asin(Math.min(1,pull/C.scoop))/RAD)); psi = ((psi+180)%360+360)%360-180; if (!lozenge || Math.abs(psi) > 40) return this; const L = () => scoop(this.lever); if (!hits(end(psi,this.tilt),L())) return this;
      this.first ??= psi; const tip = L()[0], left = x0+r*Math.sin(this.tilt*RAD); if (this.tilt === 0) { let m = [0,-1e9]; for (let i = 0; i < tip.length; i += 2) if (tip[i+1] > m[1]) m = [tip[i],tip[i+1]]; if (m[0] > left) throw new Jam('the bolt runs end-on into the lozenge',{ part: 'clutch' }); }
      while (this.lever < home && hits(end(psi,this.tilt),L())) this.lever = Math.min(home,this.lever+.02);      // the bolt first drives the lever fully home, as Swade describes
      while (hits(end(psi,this.tilt),L())) { this.tilt += .01; if (this.tilt > most) throw new Jam('the bolt is tipped as far as it goes and still in the way',{ part: 'clutch' }); } return this; }
    renew() { this.lever = this.tilt = 0; this.first = null; } }
  Object.assign(Clutch,{ most, free, touches: (psi, c) => hits(end(psi,c.tilt),scoop(c.lever)) }); let at = null;
  Clutch.lets = (() => { const c = new Clutch(); try { for (let p = 39; p > -39; p -= .05) { c.step(p,1e3); if (c.out && at === null) at = p; } } catch { } return { at, first: c.first, tilt: c.tilt }; })(); return Clutch; }
