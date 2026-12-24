"""The adder with three shafts on traced cams: which lock timing works?"""
import sys
from crank import *
import cam_shafts as cs
def one(j):
    nm, a, b, n, kw = j
    try: o, *_ = run(a,b,n,tab=cs.tab(**kw)); return nm, a, b, [x[0] for x in o]
    except (Jam, cs.Squeezed, cs.cd.Squeezed) as e: return nm, a, b, 'JAM: '+str(e)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    J = [(f'arm rests at .8, lifts {p} later, locks {q} later',199,1,1,dict(late1=float(q),lift=float(p),rest=.8)) for p, q in ((0,3),(3,3),(3,4),(4,4),(4,5),(3,5))]
    with ProcessPoolExecutor(3) as ex:
        for r in ex.map(one,J): print(' ',*r,flush=True)
