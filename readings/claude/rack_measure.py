"""A/171 lower right: gear G2 on the sector shaft R2 and its rack N2. How far does the shaft turn for each inch of rack?"""
import numpy as np, os, sys
from PIL import Image, ImageDraw
from scipy.ndimage import map_coordinates, gaussian_filter
Image.MAX_IMAGE_PIXELS = None; K = 11154/1800; X0, Y0, X1, Y1 = [int(v*K) for v in (1330,1010,1600,1200)]; S = 11.592
g = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../drawings/a171-addition-carriage-driving-axes.jpg')).convert('L').crop((X0,Y0,X1,Y1)), float)
ink = np.clip(gaussian_filter(g,20)-gaussian_filter(g,1.), 0, None)
def peaks(v, lo):
    i = np.flatnonzero((v[1:-1] > v[:-2]) & (v[1:-1] >= v[2:]) & (v[1:-1] > lo))+1; return i
def rack():
    """tooth edges along a level line through the free teeth: pitch from a straight-line fit"""
    y = np.arange(940,962); v = ink[y][:,560:1340].mean(0); i = peaks(v, v.max()*.35)+560; return i
def gear():
    c = np.array([338.,357.])
    from scipy.optimize import least_squares
    for w in (14,8,5):                                    # shaft circle gives the centre
        P = []
        for t in np.radians(np.arange(0,360,4)):
            r = np.arange(149-w,149+w,.5); v = map_coordinates(ink,[c[1]+r*np.sin(t),c[0]+r*np.cos(t)],order=1)
            if v.max() > 8 and not 20 < np.degrees(t) < 70: P.append(c+r[v.argmax()]*np.array([np.cos(t),np.sin(t)]))
        P = np.array(P); f = least_squares(lambda q: np.hypot(P[:,0]-q[0],P[:,1]-q[1])-q[2],[*c,149],loss='soft_l1'); c = f.x[:2]
    t = np.arange(-14,75,.05); r = np.arange(568,592,2.); v = np.mean([map_coordinates(ink,[c[1]+q*np.sin(np.radians(t)),c[0]+q*np.cos(np.radians(t))],order=1) for q in r],0)
    return c, t[peaks(v, v.max()*.3)]
def pitch(e, guess):
    """edges come in pairs (tooth, gap): fit both families with one pitch"""
    n = np.round((e-e[0])/(guess/2)).astype(int); odd = n%2; A = np.c_[n/2, 1-odd, odd]; k, *_ = np.linalg.lstsq(A, e, rcond=None); return k[0], np.abs(A@k-e).max(), len(e)
if __name__ == '__main__':
    e = rack(); p, m, n = pitch(e.astype(float), 94); print('rack pitch %.2f px = %.4f in (%d edges, worst miss %.1f px)' % (p, p/S/25.4, n, m))
    c, t = gear(); q, m, n = pitch(t, 9.); print('gear pitch %.3f deg (%d edges, worst miss %.2f deg), centre %s' % (q, n, m, c.round(1)))
    print('shaft turns %.2f deg for each inch of rack' % (q/(p/S/25.4)))
