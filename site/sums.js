// Ordinary arithmetic, used only to choose the starting numbers and to check the answers afterwards. The machine never sees this file.
// One turn: first every odd column (counted from the right-hand one, the seventh) adds itself to its left neighbour, then every even one does
export function after(v, M) { const w = [...v], last = w.length-1; for (const half of [0,1]) for (let c = last-half; c > 0; c -= 2) w[c-1] = (w[c-1]+w[c])%M; return w; }
// The numbers to set by hand so that turn k shows f(x0+k) in the left column. Found by undoing the machine's own order: a column that gives in the second half has already been passed on to its neighbour a step later, so it starts one difference behind
export function setup(f, x0, n, M) {
  const D = (k, x) => { let r = 0n, b = 1n; for (let i = 0n; i <= k; i++) { r += ((k-i)%2n ? -1n : 1n)*b*f(x+i); b = b*(k-i)/(i+1n); } return r; }, v = Array(n); let x = x0; v[0] = f(x0);      // D: the k-th difference at x
  // walk right from the result. A column that gives in the first half must already hold the difference its neighbour needs this turn; one that gives in the second half first receives, then gives, so it is set one step earlier
  for (let k = 1; k < n; k++) { const c = k, first = (n-1-c)%2 === 0; if (!first) x -= 1n; v[c] = D(BigInt(k),x); }
  return v.map(a => ((a%M)+M)%M); }
// The sine of m minutes of arc to `dec` decimals, by its series, as a whole number
export function sine(m, dec) { const S = 10n**BigInt(dec+12), PI = 31415926535897932384626433832795028841971693993751n, X = S*PI*BigInt(m)/(10n**49n*10800n); let t = X, s = 0n, k = 1n; while (t) { s += t; t = -t*X/S*X/S/((k+1n)*(k+2n)); k += 2n; } const c = 10n**12n; return (s+c/2n)/c; }
// The whole-number polynomial through n values y[0], y[1], … (Newton): what n columns can tabulate exactly
export function through(y) { const d = [...y]; for (let k = 1; k < d.length; k++) for (let i = d.length-1; i >= k; i--) d[i] -= d[i-1]; return x => { let r = 0n, b = 1n; d.forEach((v,k) => { r += b*v; b = b*(x-BigInt(k))/BigInt(k+1); }); return r; }; }
