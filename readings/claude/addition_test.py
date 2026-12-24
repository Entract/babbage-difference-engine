"""All 100 single-digit additions, driven only by the giving column's drive arm; then the giver's number is restored."""
import sys, json, time
from pair import *
V_, D_ = curve(); ARM = -81.; STEP = 1.5
def run(b):
    g, s, l = 9.*b, 0., 0.; tr = [0.]
    for t in np.arange(0, ARM-.01, -STEP):
        g, s, l = give(g, s, l, float(t))
        if None in (g,s,l): return b, None
        tr.append(l)
    # locks true the giver and receiver; then the sector half-lifts, and the restoring arm brings the giver's number back
    zero = g; left = lock_in(round(l,2)); s0 = s; g = 0. if abs(g) < 2.25 else None
    for t in np.arange(0, -84.01, -STEP):
        s = pushp(rot(s_T,t), s_lug, s, -1); g = mesh_push(rot(s_all,s), SC, A_SR, g_teeth, RC, 180-TH, g, +1)
        if s is None or g is None: return b, None
    return b, dict(short=round(zero,2), sector=round(s0,2), moved=round(l,2), locked=left, trace=tr, restored=round(g,2), sector_home=round(s,2))
def lever(a, tr):
    v = 0.
    for x in tr:
        v = push(rot(nib, x-9.*a), claw, W, v, +1, 12)
        if v is None: return None
    return settle(v, V_, D_)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time()
    with ProcessPoolExecutor(4) as ex: R = dict(ex.map(run, range(10)))
    print('=== addition', READER, round(time.time()-t0), 's'); good = 0; bad = []
    for b, r in R.items():
        if r is None: print(b, 'JAM'); bad += [(a,b) for a in range(10)]; continue
        print(f" giving {b}: wheel stops {r['short']:.2f} short, sector turned {r['sector']:.2f}, receiver {r['moved']:.2f} -> locked {r['locked'] if r['locked'] is None else round(r['locked'],2)} (want {-9*b}); restored to {r['restored']} (want {9*b}), sector {r['sector_home']}")
        for a in range(10):
            v = lever(a, r['trace']); digit = None if r['locked'] is None else round(-(r['locked']-9*a)/9) % 10; warned = v is not None and v > 3
            ok = digit == (a+b)%10 and warned == (a+b >= 10) and abs(r['restored']-9*b) < 2.25; good += ok
            if not ok: bad.append((a,b,digit,v))
    print('correct', good, 'of 100; wrong:', bad)
    json.dump({'reader': READER, 'correct': good, 'wrong': bad, 'runs': R}, open(os.path.join(H,f'addition-test{SFX}{os.environ.get("DE2_CLEAR","")}.json'),'w'), indent=1, default=float)
