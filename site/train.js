// Any number of columns up to Babbage's eight, one crank. Counting from the right: the seventh column gives to the sixth, the sixth to the fifth, and so on. Odd columns give in the first half of the turn, even ones in the second, on cams turned half way round.
// So there are only two kinds of adder: A (an odd column gives to an even one) and B (its mirror, second.js). Neighbouring adders share a column: the wheels are the same metal in both, and whatever one adder does to them, the other finds.
import { makeEngine, Jam, read } from './engine.js'; import { second } from './second.js';
const NAME = n => ['seventh','sixth','fifth','fourth','third','second','first','result'][n];      // n columns from the right
export function makeColumns(D, D2 = second(D), printer = null) {      // printer: makeOutput of printer.js. With it the results column too gives its number away, to the print wheels, and gets it back
  const kind = [makeEngine(D),makeEngine(D2)], { E } = D;
  return class Columns {
    constructor(start, { timing = D.museum, timing2 = timing, size = 3, ...more } = {}) {      // start: the numbers, left to right
      this.n = start.length; this.i = 0; this.ad = start.slice(1).map((_,k) => { const c = this.n-2-k, b = k%2; return new kind[b].Machine(start[c],start[c+1],{ ...more, timing: b ? timing2 : timing, size, start: b ? -720 : 0 }); }); if (printer && this.n%2 === 0) this.out = new printer.Output(start[0],{ ...more, timing: timing2, size }); }
    step() { const q = this.ad; this.i++; for (let k = 0; k < q.length; k++) { const m = q[k], l = m.l.slice(), g = m.g.slice();
        try { m.step(); } catch (e) { if (e instanceof Jam) Object.assign(e.where ??= {},{ adder: k }); throw e; }
        if (q[k+1]) this.hand(l,m.l,q[k+1],'g',k+1); if (q[k-1]) this.hand(g,m.g,q[k-1],'l',k); if (this.out && k === q.length-1) this.hand(l,m.l,this.out,'g',k+1); }
      if (this.out) { const o = this.out, g = o.g.slice(); o.step(); this.hand(g,o.g,q[q.length-1],'l',q.length); } }
    hand(was, w, M, side, col) {                            // seen in the mirror, the other adder's angles count the other way
      for (let j = 0; j < w.length; j++) { if (w[j] === was[j]) continue; if (Math.abs(w[j]-was[j]) > .35 && M.now.sz < (side === 'g' ? E.GIVE : E.TAKE)) throw new Jam(`the ${NAME(col)} column's wheel is driven while it is still joined to the sectors on its other side`,{ level: j, part: 'sector', crank: (this.i/4-3)%360, adder: col-(side === 'l') }); M[side][j] = -w[j] || 0; M.moved = true; } }
    get read() { return [...this.ad.map(m => read(m.l,-1)).reverse(),read(this.ad[0].g,1)]; } }; }
// the three-column machine of the first tests
export function makeTrain(D, D2) { const C = makeColumns(D,D2); return class Train extends C { constructor(a, b, c, o) { super([a,b,c],o); } get A() { return this.ad[0]; } get B() { return this.ad[1]; } }; }
