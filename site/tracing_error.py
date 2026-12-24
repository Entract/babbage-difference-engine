"""How much does it matter that our outlines are a little wrong? Writes altered copies of engine-data.json for stress_test.mjs (mode: tracing).
python tracing_error.py OUTDIR      every: all metal thicker or thinner by the same amount.   random: each outline thicker or thinner by its own random amount, and loose pieces moved, 60 engines for each size of error"""
import json, os, sys, numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(H,'engine-data.json'))); out = sys.argv[1]
G = {}
for k, rs in D['shapes'].items(): G[k] = unary_union([Polygon(r).buffer(0) for r in rs])
WHEEL = {'teeth','NEAR','g_teeth','nib','s_all'}                       # toothed wheels are drawn round their own shaft: their size may be wrong, not their place
rings = lambda g: [[[round(x,4),round(y,4)] for x, y in r.coords[:-1]] for q in (g.geoms if hasattr(g,'geoms') else [g]) for r in (q.exterior,*q.interiors)]
def make(name, d, s=None):
    S = {}
    for k, g in G.items():
        e = 'teeth' if k in ('teeth','NEAR','g_teeth') else k; q = g.buffer(d[e] if isinstance(d,dict) else d,join_style=2) if (d[e] if isinstance(d,dict) else d) else g
        if s and k not in WHEEL: q = affinity.translate(q,*s[k])
        S[k] = rings(q)
    json.dump({**D,'shapes':S},open(os.path.join(out,name+'.json'),'w'))
for d in (-.5,-.4,-.3,-.25,-.2,-.15,-.1,-.05,0,.02,.04,.06,.08,.1,.15): make('every_%+.2f'%d,d)
rnd = np.random.default_rng(1847)
for sd in (.02,.05,.1,.2):
    for i in range(60): make('random_%.2f_%02d'%(sd,i),{k: float(rnd.normal(0,sd)) for k in G},{k: rnd.normal(0,sd/np.sqrt(2),2).tolist() for k in G})
