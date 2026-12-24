"""Trace the two lifting pairs and their followers on A/168, then let contact alone say when the locks and levers move."""
from cam_vert import *
import json
from shapely.geometry import Polygon
from shapely import affinity
edge = cu.edge; S = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != 'fig' else 1.; DRAWN = 72.
T = 1911
# three-level pair: the odd sector axis. single-step pair: the even figure wheel axis. Which dash belongs to which cam: see cams-lift-lock.md
PTS = {'10': [(45.,T),(215.1,T),(222.9,1703),(291.2,1702),(297.,1804),(39.6,1807)], '9': [(165.1,T),(229.9,T),(235.7,1793),(338.,1792),(345.1,1684),(158.1,1684)],
       'step dots': [(231.8,T),(294.,T),(301.,1753),(224.6,1756)], 'step dash': [(1.3,T),(278.9,T),(286.6,1768),(353.6,1772)]}
PTS = {k: [(a+(360 if a < v[0][0] else 0),r) for a, r in v] for k, v in PTS.items()}
xy = lambda a, r: (float(C[0]+r*np.sin(np.radians(a))), float(C[1]-r*np.cos(np.radians(a))))
def trace(P):
    out = []; miss = []; seen = []
    for (a,r), (b,q) in zip(P, P[1:]+[(P[0][0]+360,P[0][1])]):
        A = np.arange(a+.05,b-.04,.1 if abs(r-q) > 20 else .5); G = r+(q-r)*(A-a)/(b-a)
        if not len(A): continue
        e = np.array([edge(C,x,y,14 if abs(r-q) > 20 else 9,5) for x, y in zip(A,G)]); ok = np.isfinite(e); u = (A-a)/(b-a); deg = 2 if abs(r-q) > 20 else min(4,ok.sum()//15)
        for t in (14,6,4):
            f = np.polyval(np.polyfit(u[ok],e[ok],deg),u) if ok.sum() > deg+2 else G; ok = np.isfinite(e) & (abs(e-f) < t)
        out += [(float(x),float(y)) for x, y in zip(A,np.where(ok,e,f))]
        if abs(r-q) > 20: miss.append(round(float(np.median(abs(e[ok]-f[ok]))),1)); seen.append(round(float(ok.mean()),2))
    return out, miss, seen
prof = {k: trace(p) for k, p in PTS.items()}; cam = {k: Polygon([xy(*p) for p in v[0]]).buffer(0) for k, v in prof.items()}
# noses: outline corners read from the unrolled sheet; the flat tip between two corners is what rides on the cam
NOSE = {'q': [(226.5,1995),(229.9,1911),(233.1,1911),(237.,2000)], 'p1': [(110.5,1835),(114.2,1757),(117.3,1770),(124.2,1905),(118.4,1905),(116.5,1860)], 'p2': [(164.9,2000),(171.1,1911),(174.,1911),(178.,2000)]}
nose = {k: Polygon([xy(*p) for p in v]) for k, v in NOSE.items()}
piv = {k: cu.circle(np.array(c)*K,dict(sector=28,figure=28,roller9E=26)[k]*K,16,range(0,360,5)) for k, c in (('sector',(184,680)),('figure',(687,899)),('roller9E',(241,536)))}
from shapely.geometry import Point
nose['r'] = Point(*piv['roller9E'][0]).buffer(piv['roller9E'][1],64)
def bounds(cams, noses, pv, step=.5):
    """for each crank angle, how far the arm may swing before either nose cuts into its cam"""
    c = piv[pv][0]; W = np.arange(-15,15.001,.08); out = []
    N = [[affinity.rotate(nose[n],w,origin=tuple(c)) for w in W] for n in noses]
    for t in np.arange(0,360,step):
        fr = []
        for k, q in zip(cams,N): g = affinity.rotate(cam[k],-t,origin=tuple(C)); fr.append(np.array([g.intersection(x).area < 60 for x in q]))      # 60 px2 = half a square mm: line thickness
        out.append([W[f] if f.any() else np.array([np.nan]) for f in fr])
    return np.arange(0,360,step), out
def motion(cams, noses, pv):
    T_, B = bounds(cams,noses,pv); s = [1 if np.median([x[i].mean() for x in B]) > 0 else -1 for i in (0,1)]
    a = np.array([x[0].min() if s[0] > 0 else x[0].max() for x in B]); b = np.array([x[1].min() if s[1] > 0 else x[1].max() for x in B]); lo, hi = (a,b) if s[0] > 0 else (b,a)
    p = 0.; o = []
    for i in np.tile(np.arange(len(T_)),2): p = min(max(p,lo[i]),hi[i]); o.append(p)
    return (T_+DRAWN)%360, np.array(o[len(T_):]), lo, hi
if __name__ == '__main__':
    keep = {}
    for k, v in prof.items(): print('cam', k, 'slopes: miss px', v[1], 'on ink', v[2])
    for k, v in piv.items(): print(k, 'pivot', v[0].round(1), 'r', round(v[1],1), 'miss', round(v[2],2))
    for nm, cams, ns, pv in (('ODD SECTOR',('10','9'),'rq','sector'),('EVEN FIGURE AXIS',('step dots','step dash'),('p1','p2'),'figure')):
        k, p, lo, hi = motion(cams,ns,pv); o = np.argsort(k); k, p = k[o], p[o]; z = (p-p.min())/np.ptp(p); z = 1-z if z[np.argmin(abs(k-(40 if nm[0] == 'O' else 220)))] < .5 else z; keep['odd_sector_down' if nm[0] == 'O' else 'even_figure_down'] = [k.tolist(),z.tolist()]; print('===', nm, 'swing %.2f deg, play %.2f to %.2f' % (np.ptp(p),(hi-lo).min(),(hi-lo).max()))
        d = np.abs(np.diff(z)) > .004; e = np.flatnonzero(np.diff(np.r_[0,d.astype(int),0])); print('   moves', [(float(k[i]),float(k[min(j,len(k)-1)]),f'{z[i]:.2f} to {z[min(j,len(k)-1)]:.2f}') for i, j in zip(e[::2],e[1::2])])
    json.dump(keep,open(os.path.join(H,'lift-motion.json'),'w')); json.dump({'cams': {k: v[0] for k, v in prof.items()}, 'noses': NOSE, 'shaft': [*map(float,C),float(R)], 'pivots': {k: [*map(float,v[0]),float(v[1])] for k, v in piv.items()}},open(os.path.join(H,'outlines-cams-vertical.json'),'w'))
    im = Image.fromarray(np.uint8(g)).convert('RGB'); d = ImageDraw.Draw(im); o = np.array([cu.X0,cu.Y0])
    for (k,p), c in zip(cam.items(),((230,120,0),(0,90,230),(200,0,120),(0,150,90))): d.line([tuple(np.array(q)-o) for q in p.exterior.coords],fill=c,width=8)
    for p in nose.values(): d.line([tuple(np.array(q)-o) for q in p.exterior.coords],fill=(220,0,0),width=8)
    im.resize((1150,1200)).save(sys.argv[1]+'/vert.png')
