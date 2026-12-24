"""The crank-driven adder as solids: every pair of the 30 bodies checked every half degree of crank.
usage: crank_cycle.py LEFT RIGHT TURNS [save]   save = also write poses every 4 deg to crank-cycle.json for Blender"""
from ripple_cycle import *
from crank import run, C1, SEAT, OUT
import timing
import bisect, time
LATE = 36.          # puts the first carry at 81 deg, as on 337 X 21 (carry_phase.py)
def dress(f):
    f.update(t=C1+LATE+f['c'], s1=OUT+(SEAT-OUT)*(1-f['even']), s2=OUT+(SEAT-OUT)*(1-f['odd']), d=[float(ride(x)) for x in f['v']]); return f
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    a, b, n = map(int, sys.argv[1:4]); t0 = time.time()
    CAMS = 'cams' in sys.argv
    if CAMS: import cam_drive
    if 'babbage' in sys.argv: import cam_all
    o, F, log = run(a, b, n, late=LATE, tab=cam_all.tab() if 'babbage' in sys.argv else cam_drive.tab(lock_late=3.) if CAMS else timing.T, keep=lambda th: abs(th*2-round(th*2)) < 1e-6); F = [dress(f) for f in F]; W_ = 4
    print('\n=== solids', a, '+', b, '| reads', [x[0] for x in o], '| frames', len(F), round(time.time()-t0), 's', flush=True); worst = {}
    with ProcessPoolExecutor(W_) as ex:
        for w in ex.map(check, [(F,list(range(i*len(F)//(4*W_),(i+1)*len(F)//(4*W_)))) for i in range(4*W_)]):
            for k, v in w.items(): worst[k] = max(worst.get(k,(0,0)), v)
    print('  checked', round(time.time()-t0), 's; pairs that share space:', len(worst))
    for k, v in sorted(worst.items(), key=lambda q: -q[1][0])[:14]: print('  shared', v[0], 'mm3 at crank', round((F[v[1]]['th']+3)%360-3,1), 'turn', int((F[v[1]]['th']+3)//360)+1, k)
    if 'save' in sys.argv:
        th = [f['th'] for f in F]; G = [F[max(0,bisect.bisect_right(th,x+1e-9)-1)] for x in np.arange(-3,360*n-3+.1,4)]
        json.dump({'bodies': {m: {'pivot': [c[0],-c[1]], 'prisms': [{'tris': c0.tri(g), 'z': h} for g, h in bb]} for m, (bb, c) in B.items()}, 'poses': [{m: place(m,f) for m in B} for f in G], 'crank': [float(x) for x in np.arange(-3,360*n-3+.1,4)], 'read': [list(read(f)) for f in G], 'collision': worst, 'start': a, 'add': b}, open(os.path.join(H,'babbage-cycle.json' if 'babbage' in sys.argv else 'cam-cycle.json' if CAMS else 'crank-cycle.json'),'w'), default=float)
