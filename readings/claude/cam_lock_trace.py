"""Trace 7A, 8A, 15A, 16A and the four sliding noses of A/169, then let contact alone say when the locks and levers move."""
from cam_lock import *
import json
from shapely.geometry import Polygon
from shapely import affinity
edge = cu.edge; S = float(sys.argv[2]) if len(sys.argv) > 2 else 1.; DRAWN = 72.
T, Lo7, Lo8, Lo15, Lo16 = 1913, 1775, 1787, 1746, 1732
def notches(L, lo): return [p for a, b, c, d in L for p in ((a,T),(b,lo),(c,lo),(d,T))]
PTS = {'7': notches([(2.5,5.8,104.3,108),(110.3,113.6,176.4,180),(218.3,221.7,284.3,288),(290.4,293.6,356.6,360)],Lo7), '8': notches([(50.3,53.4,61.7,65.6),(158.4,161.6,169.8,173.8),(230.5,233.4,277.7,281.7),(338.3,341.5,349.7,353.8)],Lo8),
       'solid': notches([(81.3,87.5,335.5,343.3)],Lo15), 'long dash': notches([(276.2,283.2,387.8,394.8)],Lo16)}
xy = lambda a, r: (float(C[0]+r*np.sin(np.radians(a))), float(C[1]-r*np.cos(np.radians(a))))
def trace(P):
    out = []; miss = []; seen = []
    for (a,r), (b,q) in zip(P, P[1:]+[(P[0][0]+360,P[0][1])]):
        A = np.arange(a+.05,b-.04,.1 if r != q else .5); G = r+(q-r)*(A-a)/(b-a)
        if not len(A): continue
        e = np.array([edge(C,x,y,14 if r != q else 8,5) for x, y in zip(A,G)]); ok = np.isfinite(e); u = (A-a)/(b-a); deg = 1 if r != q else min(4,ok.sum()//15)
        for t in (14,6,4):
            f = np.polyval(np.polyfit(u[ok],e[ok],deg),u) if ok.sum() > deg+2 else G; ok = np.isfinite(e) & (abs(e-f) < t)
        out += [(float(x),float(y)) for x, y in zip(A,np.where(ok,e,f))]
        if r != q: miss.append(round(float(np.median(abs(e[ok]-f[ok]))),1)); seen.append(round(float(ok.mean()),2))
    return out, miss, seen
prof = {k: trace(p) for k, p in PTS.items()}; cam = {k: Polygon([xy(*p) for p in v[0]]).buffer(0) for k, v in prof.items()}
# noses: outline corners read from the unrolled sheet; the flat tip between two corners is what rides on the cam
NOSE = {'b': [(175.1,2010),(176.9,1912),(180.1,1912),(183.5,2010)], 'c': [(229.4,1962),(231.,1905),(233.6,1805),(236.4,1795),(239.8,1900),(240.7,1930),(239.3,1970)],
        'e': [(273.2,2010),(276.3,1912),(279.3,1912),(284.5,2010)], 'a': [(324.6,1962),(327.,1912),(332.6,1768),(335.3,1752),(342.8,1905),(342.3,1970)]}
nose = {k: Polygon([xy(*p) for p in v]) for k, v in NOSE.items()}
piv = {k: cu.circle(np.array(c)*K,22*K,14,range(0,360,5)) for k, c in (('lock',(1086.5,1012.5)),('warn',(976,486)))}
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
    for nm, cams, ns, pv in (('ODD LOCK','78','bc','lock'),('EVEN LEVER LIFT',('long dash','solid'),'ea','warn')):
        k, p, lo, hi = motion(cams,ns,pv); o = np.argsort(k); k, p = k[o], p[o]; z = (p-p.min())/np.ptp(p); z = 1-z if nm[0] == 'E' else z; keep['odd_lock_in' if nm[0] == 'O' else 'lever_down'] = [k.tolist(),z.tolist()]; print('===', nm, 'swing %.2f deg, play %.2f to %.2f' % (np.ptp(p),(hi-lo).min(),(hi-lo).max()))
        d = np.abs(np.diff(z)) > .004; e = np.flatnonzero(np.diff(np.r_[0,d.astype(int),0])); print('   moves', [(float(k[i]),float(k[min(j,len(k)-1)]),f'{z[i]:.2f} to {z[min(j,len(k)-1)]:.2f}') for i, j in zip(e[::2],e[1::2])])
    json.dump(keep,open(os.path.join(H,'lock-motion.json'),'w')); json.dump({'cams': {k: v[0] for k, v in prof.items()}, 'noses': NOSE, 'shaft': [*map(float,C),float(R)], 'pivots': {k: [*map(float,v[0]),float(v[1])] for k, v in piv.items()}},open(os.path.join(H,'outlines-cams-locks.json'),'w'))
    im = Image.fromarray(np.uint8(g)).convert('RGB'); d = ImageDraw.Draw(im); o = np.array([cu.X0,cu.Y0])
    for (k,p), c in zip(cam.items(),((230,120,0),(0,90,230),(200,0,120),(0,150,90))): d.line([tuple(np.array(q)-o) for q in p.exterior.coords],fill=c,width=8)
    for p in nose.values(): d.line([tuple(np.array(q)-o) for q in p.exterior.coords],fill=(220,0,0),width=8)
    im.resize((1150,1200)).save(sys.argv[1]+'/lock.png')
    ar = Image.fromarray(np.uint8(g)).crop(tuple(int(v) for v in (C[0]-5400-260,C[1]-2000-260,C[0]-5400+260,C[1]-2000+80))); ar.save(sys.argv[1]+'/arrow169.png')
