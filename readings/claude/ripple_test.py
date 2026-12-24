"""Three-digit sums through the whole contact chain, plus sabotage."""
from three_digit import *
import random
def one(job):
    a, b, kw = job
    try: F = add(a, b, **kw); m = next(read(f)[0] for f in F if f.get('mark')); return a, b, kw, read(F[-1]), m, [round(x,1) for x in F[-1]['v']]
    except RuntimeError as e: return a, b, kw, (str(e),''), '', []
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    import time; t0 = time.time(); random.seed(1849)
    J = [(199,1,{}),(99,1,{}),(899,101,{}),(999,1,{}),(0,0,{}),(555,555,{}),(189,11,{}),(90,10,{}),(909,91,{})]+[(random.randrange(1000),random.randrange(1000),{}) for _ in range(27)]
    X = [(199,1,{'spiral':-22.5}),(199,1,{'levers':(1,)}),(199,1,{'levers':(0,)}),(123,456,{'levers':()})]
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(one, J+X, chunksize=2))
    print('=== ripple', READER, round(time.time()-t0),'s'); ok = 0; bad = []
    for a, b, kw, r, m, v in R[:len(J)]:
        good = r == (f'{(a+b)%1000:03d}', f'{b:03d}') and max(map(abs,v), default=9) < .5; ok += good
        if not good: bad.append((a,b,r,m,v))
    print('199 + 1:', R[0][3], 'after giving off, before carries:', R[0][4]); print('right', ok, 'of', len(J), 'wrong', bad)
    for (a,b,kw,r,m,v), n in zip(R[len(J):], ('arms spiral the wrong way','no tens lever','no units lever','no levers, sum without carries')): print(' sabotage,', n+':', a, '+', b, '=', r[0])
    json.dump([[a,b,r[0],r[1]] for a,b,kw,r,m,v in R[:len(J)]], open(os.path.join(H,f'ripple-test{SFX}.json'),'w'))
