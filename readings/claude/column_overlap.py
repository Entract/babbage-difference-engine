"""Do any two parts of the columns share space, at any moment of a turn? (t-144) Every pair, nothing left out. Reads where the page itself put each part (pose.json: the instance matrices of columns.js, taken from the running page) and the outlines in model.json; overlaps by shapely.
column_overlap.py pose.json i/n [shift] ; shift moves every carry lever 1 mm, a control that must be caught."""
import json, os, sys, numpy as np, shapely
from shapely.geometry import Polygon
from shapely import STRtree
W = os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../site'); m = json.load(open(os.path.join(W,'model.json'),encoding='utf8')); pose = json.load(open(sys.argv[1],encoding='utf8')); i0, n = map(int,sys.argv[2].split('/')); shift = 'shift' in sys.argv
def shape(i): t = np.array(m['tris'][i]).reshape(-1,3,2); return shapely.simplify(shapely.union_all([Polygon(q) for q in t if Polygon(q).area > 1e-9],grid_size=.0005),.01)
memo = {}; sh = lambda i: memo.setdefault(i,shape(i)); found = {}
def prisms(name, mirror):
    p = m['bodies'][name]['prisms']
    if name == 's0' and mirror: a, q, r, s = p; p = [a,[q[0],r[1],r[2]],[r[0],q[1],q[2]],s]
    return p
for k in range(i0,len(pose),n):
    G, Z, N = [], [], []
    for name, mirror, M in pose[k][1]:
        b = m['bodies'][name]; px, py = b['pivot']; M = np.array(M).reshape(-1,16)
        for c, a in enumerate(M):
            for i, z0, z1 in prisms(name,mirror):
                f = lambda v: np.c_[((v[:,0]-px)*a[0]+(v[:,1]-py)*a[4]+a[12])*(-1 if mirror else 1)+(1. if shift and name == 'lever0' else 0),(v[:,0]-px)*a[1]+(v[:,1]-py)*a[5]+a[13]]
                G.append(shapely.transform(sh(i),f)); Z.append((z0+a[14],z1+a[14])); N.append((name,mirror,c))
    G = np.array(G); Z = np.array(Z); A, B = STRtree(G).query(G); ok = (A < B)&(np.minimum(Z[A,1],Z[B,1])-np.maximum(Z[A,0],Z[B,0]) > .05); A, B = A[ok], B[ok]; ok = np.array([N[a] != N[b] for a, b in zip(A,B)],bool); A, B = A[ok], B[ok]; ok = shapely.intersects(G[A],G[B]); A, B = A[ok], B[ok]
    X = shapely.intersection(G[A],G[B]); R = shapely.area(X)
    for a, b, x, r in zip(A,B,X,R):
        if r < .05: continue
        d = 0
        for q in (.05,.1,.2,.4,.8,1.6,3.2,6.4):
            if shapely.area(shapely.buffer(x,-q)) <= 0: break
            d = 2*q
        key = ' | '.join(sorted((N[a][0],N[b][0])))+(' (mirrored)' if N[a][1] and N[b][1] else ' (mixed)' if N[a][1] != N[b][1] else ''); v = (d,round(float(r),2),pose[k][0][:40],[round(float(t)) for t in x.centroid.coords[0]]+[round(float(max(Z[a,0],Z[b,0])),1)])
        if key not in found or v[:2] > found[key][:2]: found[key] = v
for k, v in sorted(found.items(),key=lambda t: -t[1][0]): print('%.1f mm wide, %.2f mm2'%v[:2],k,v[3],v[2])
print('looked at',len(range(i0,len(pose),n)),'moments')
