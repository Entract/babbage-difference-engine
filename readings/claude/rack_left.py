"""A/171: gears on the figure wheel shaft (2B') and the warning shaft (3L') and their racks. Degrees of shaft for each inch of rack."""
import os, numpy as np, rack_measure as rk
from rack_measure import Image, S, map_coordinates, gaussian_filter, peaks, pitch
from scipy.optimize import least_squares
G = {'figure': ((6227,5081,8830,6351),(1317,962),148,(578,594),(-94,8),(385,395),(320,1050)), 'warning': ((6816,4058,8675,5267),(723,952),111,(578,594),(-38,12),(368,380),(296,560))}
def fit(e, guess):
    # drop strokes that belong to lettering: anything more than 6% of a pitch off the common spacing
    e = np.array(e,float)
    while True:
        n = np.round((e-e[0])/(guess/2)).astype(int); odd = n%2; A = np.c_[n/2,1-odd,odd]; k = np.linalg.lstsq(A,e,rcond=None)[0]; m = np.abs(A@k-e)
        if m.max() < .06*guess or len(e) < 6: return k[0], m.max(), len(e)
        e = np.delete(e,m.argmax())
def measure(n):
    box, c, R, (ra,rb), (ta,tb), (ya,yb), (xa,xb) = G[n]
    g = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../drawings/a171-addition-carriage-driving-axes.jpg')).convert('L').crop(box),float)
    ink = np.clip(gaussian_filter(g,20)-gaussian_filter(g,1.),0,None); c = np.array(c,float)
    for w in (14,8,5):
        P = []
        for t in np.radians(np.arange(0,360,4)):
            r = np.arange(R-w,R+w,.5); v = map_coordinates(ink,[c[1]+r*np.sin(t),c[0]+r*np.cos(t)],order=1)
            if v.max() > 8: P.append(c+r[v.argmax()]*np.array([np.cos(t),np.sin(t)]))
        P = np.array(P); c = least_squares(lambda q: np.hypot(P[:,0]-q[0],P[:,1]-q[1])-q[2],[*c,R],loss='soft_l1').x[:2]
    v = ink[ya:yb,xa:xb].mean(0); e = peaks(v,v.max()*.35)+xa; p = fit(e.astype(float),94)
    t = np.arange(ta,tb,.05); a = np.radians(t-90); v = np.mean([map_coordinates(ink,[c[1]+q*np.sin(a),c[0]+q*np.cos(a)],order=1) for q in np.arange(ra,rb,2.)],0); q = fit(t[peaks(v,v.max()*.3)],9.)
    return q[0]/(p[0]/S/25.4), p, q, c
if __name__ == '__main__':
    for n in G: r, p, q, c = measure(n); print(f'{n:8} rack pitch {p[0]:.2f} px (miss {p[1]:.1f}, {p[2]} edges); gear pitch {q[0]:.3f} deg (miss {q[1]:.2f}, {q[2]} edges); {r:.2f} deg per inch; centre {c.round(1)}')
