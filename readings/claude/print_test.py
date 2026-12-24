"""Would printed parts still add? The second program (web/blind.py, unchanged) is given imperfect parts: no two alike.
gap: every outline drawn back by this much, mm (so two mating faces are 2 x gap further apart). size: each solid's skin off by up to this, plus or minus. place: each part's centre off by up to this, in x and y. All at the engine's full size; for a model at scale s, multiply by s to get the error the printer may make.
Drawn thicknesses are kept, so heights are not tested here. No friction, bending or wear.
print_test.py gap=.1 size=.1 place=.1 seeds=1-3 507+295 199+1"""
import sys, os, random, time, numpy as np, shapely
W = os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../site'); sys.path.insert(0,W); o = dict(a.split('=') for a in sys.argv[1:] if '=' in a); sums = [a for a in sys.argv[1:] if '+' in a]; sys.argv = sys.argv[:1]; import blind
gap, size, place = (float(o.get(k,0)) for k in ('gap','size','place')); lo, hi = map(int,(o.get('seeds','1-1')).split('-'))
for q in sums:
    a, b = map(int,q.split('+'))
    for seed in range(lo,hi+1):
        t0 = time.time(); r = random.Random(seed*1000+7); B = blind.build(a,b); base = blind.Machine(blind.build(a,b),seed).mounted
        for d in B:
            sh = [r.uniform(-place,place) for _ in 'xy']; e = r.uniform(-size,size)-gap; d.pivot = (d.pivot[0]+sh[0],d.pivot[1]+sh[1])
            for p in d.parts:
                p.g = shapely.affinity.translate(shapely.buffer(p.g,e,join_style='mitre') if e else p.g,*sh); c = shapely.get_coordinates(p.g)-d.pivot; p.r0 = shapely.distance(shapely.Point(d.pivot),p.g); p.r1 = np.hypot(*c.T).max()
        M = blind.Machine(B,seed); say = ''
        try:
            for i in range(1,1441): M.step(-3+i*.25)
            got = blind.read(M,10)[2:]; want = ('%03d'%((a+b)%1000),'%03d'%b); say = 'ok' if got == want else f'WRONG {got} not {want}'      # the right column adds itself to the left one and gets its own number back
        except RuntimeError as x: say = 'JAM '+str(x)[:110]
        print(f'gap {gap} size {size} place {place} {q} seed {seed}: {say}{"" if M.mounted == base else f"  (stuck together at the start: {M.mounted-base})"} ({time.time()-t0:.0f} s)',flush=True)
