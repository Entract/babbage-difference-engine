"""The adder with its restoring shaft moved by the traced cams instead of the timing chart."""
import sys
from crank import *
import cam_drive as cd
def one(j):
    nm, a, b, n, kw = j
    try: o, F, g = run(a, b, n, tab=cd.tab(**kw)); return nm, a, b, [x[0] for x in o]
    except (Jam, cd.Squeezed) as e: return nm, a, b, 'JAM: '+str(e)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    late = [0,2,3,4,5,6]
    J = [(f'giver lock {q} deg later than the museum', a, b, 1, dict(lock_late=float(q))) for q in late for a, b in ((0,9),(199,1),(0,999))]
    with ProcessPoolExecutor(4) as ex:
        print('=== adder on cams', cd.SRC, flush=True)
        for r in ex.map(one, J): print(' ', *r, flush=True)
