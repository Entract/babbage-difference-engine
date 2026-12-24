"""Contact test for any cam pair: only the rollers touching the traced cams decide where the follower goes."""
import json, os, sys, numpy as np
from shapely.geometry import Polygon
from shapely import affinity, contains_xy
H = os.path.dirname(os.path.abspath(__file__)); DRAWN = 72.
PAIRS = {'sector': ('outlines-cams.json','cam27','cam28','roller27','roller28','pivot_pin','link_pin'),
         'figure': ('outlines-cams-left.json','cam25','cam26','roller25','roller26','pivotH_pin','linkFig_pin'),
         'warning': ('outlines-cams-left.json','cam23','cam24','roller23','roller24','pivotK_pin','linkWarn_pin')}
class Squeezed(Exception): pass
class Pair:
    def __init__(s, name, suffix='', turn=(0,0)):
        f, *n = PAIRS[name]; D = json.load(open(os.path.join(H,f.replace('.json',suffix+'.json')))); S = D['px_per_mm']; c = lambda k: np.array(D['circles'][k][:2])/S
        s.C, s.I, s.L = c('shaft'), c(n[4]), c(n[5]); s.R = [c(n[2]), c(n[3])]; s.SW = np.arange(-26,26.001,.01); s.off = []
        for k, r, t in zip(n[:2], n[2:4], turn): s.off.append(affinity.rotate(Polygon(np.array(D[k])/S).buffer(0),t,origin=tuple(s.C)).buffer(D['circles'][r][2]/S,64))
        s.side = [1 if (q > 0).sum() > (q < 0).sum() else -1 for q in s.free(0)]          # which way each cam leaves the arm free
    def free(s, th):
        t = np.radians(th); R = np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); w = np.radians(s.SW); out = []
        for r, o in zip(s.R, s.off):
            v = r-s.I; p = np.c_[v[0]*np.cos(w)-v[1]*np.sin(w), v[0]*np.sin(w)+v[1]*np.cos(w)]+s.I; q = (p-s.C)@R.T+s.C; out.append(s.SW[~contains_xy(o,q[:,0],q[:,1])])
        return out
    def sweep(s, step=.5):
        T = np.arange(0,360,step); W = np.array([[q.min() if d > 0 else q.max() for q, d in zip(s.free(t), s.side)] for t in T]); return T, W
    def motion(s, step=.5, allow=.3):
        """arm swing at each crank angle; it rests where left until a cam pushes. Also strokes and play."""
        T, W = s.sweep(step); lo, hi = (W[:,0],W[:,1]) if s.side[0] > 0 else (W[:,1],W[:,0]); play = hi-lo
        if -play.min() > allow: raise Squeezed(f'arm squeezed by {-play.min():.2f} deg at crank {(T[play.argmin()]+DRAWN)%360:.0f}')
        p = 0.; out = []
        for i in np.tile(np.arange(len(T)),2): p = min(max(p,lo[i]),hi[i]); out.append(p)
        out = np.array(out[len(T):]); v = s.L-s.I; w = np.radians(out); x = (v[0]*np.cos(w)-v[1]*np.sin(w))/25.4; crank = (T+DRAWN)%360; o = np.argsort(crank); return crank[o], out[o], x[o], play, W
def strokes(k, z):
    z = (z-z.min())/np.ptp(z); out = []; g = np.gradient(z)
    for s in (1,-1):
        i = np.flatnonzero((z > .2) & (z < .8) & (np.sign(g) == s)); a, b = np.polyfit(k[i],z[i],1); out.append(tuple(sorted((round(-b/a,1),round((1-b)/a,1)))))
    return sorted(out)
if __name__ == '__main__':
    sfx = sys.argv[1] if len(sys.argv) > 1 else ''; print('=== pairs', sfx or 'claude')
    for n, book in (('sector','return 7.2-72, restore 295.2-360'),('figure','give off 187.2-252, return 295.2-360'),('warning','reset 295.2-324, return 324-352.8')):
        q = Pair(n,sfx); k, w, x, play, W = q.motion(); print(f'{n:8} swing {np.ptp(w):.2f} deg (each cam alone {np.ptp(W[:,0]):.2f}, {np.ptp(W[:,1]):.2f}), play {play.min():.2f} to {play.max():.2f}, link {np.ptp(x):.3f} in; strokes {strokes(k,x)} | Babbage {book}')
        for t in (5,-5):
            try: Pair(n,sfx,(0,t)).motion(); print('   cam turned',t,'deg: NOT caught')
            except Squeezed as e: print('   cam turned',t,'deg:',e)
