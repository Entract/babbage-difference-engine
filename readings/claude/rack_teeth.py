"""Tooth shapes of the racks and toothed segments that turn the shafts, A/171 (t-131). Each profile is the average over the teeth that stand clear of the mesh, so no tooth is drawn by hand.
Out: racks.json, mm and degrees (clockwise from straight up the sheet): half-width of a segment tooth by radius and of a rack tooth by height, pitches, where the teeth stand in the drawn pose."""
import json, os, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
Image.MAX_IMAGE_PIXELS = None; H = os.path.dirname(os.path.abspath(__file__)); PX = 11.592
sheet = np.asarray(Image.open(os.path.join(H,'../../drawings/a171-addition-carriage-driving-axes.jpg')).convert('L').crop((6100,3900,8900,6400)),float); OX, OY = 6100, 3900
K = np.clip(gaussian_filter(sheet,20)-gaussian_filter(sheet,1.),0,None)
at = lambda x, y: map_coordinates(K,[np.asarray(y)-OY,np.asarray(x)-OX],order=1)
# from rack_left.py: axis, rack pitch px, segment pitch deg
A = dict(figure=dict(c=(6227+1318.4,5081+963.1),p=94.10,q=9.164,n=13,clear=(-92,-40),rackx=(6400+177,6400+800),racky=5350+100),
         warning=dict(c=(6816+723.4,4058+951.7),p=93.50,q=9.182,n=6,clear=(-39,-17),rackx=(7135,7260),racky=4415))
def phase(f, period, xs): v = [f(x0) for x0 in xs]; return xs[int(np.argmax(v))]
def widths(prof, off, lo, hi):                                   # mean ink against offset from the tooth's middle -> both flanks
    m = [np.flatnonzero((off*s > lo) & (off*s < hi)) for s in (-1,1)]; j = [i[prof[i].argmax()] for i in m]; return -off[j[0]], off[j[1]], min(prof[j[0]],prof[j[1]])
out = {}
for n, g in A.items():
    c, R = g['c'], g['p']/np.radians(g['q']); off = np.arange(-.5,.5,.004)*g['q']
    # middle of the teeth: the phase at which ink is most symmetric at the pitch circle
    ring = lambda r, t: at(c[0]+r*np.sin(np.radians(t)),c[1]-r*np.cos(np.radians(t)))
    def sym(t0):
        ks = np.arange(-20,20); t = t0+ks*g['q']; t = t[(t > g['clear'][0]) & (t < g['clear'][1])]; h = np.degrees(22.5/R); return sum(ring(r,t-h).sum()+ring(r,t+h).sum() for r in np.arange(R-25,R-4,3))
    t0 = phase(sym,g['q'],np.arange(0,g['q'],.02)); t = t0+np.arange(-20,20)*g['q']; t = t[(t > g['clear'][0]) & (t < g['clear'][1])]; seg = []
    for r in np.arange(R-44,R+34,2.):
        pr = np.mean([ring(r,x+off) for x in t],0); a, b, s = widths(pr,off,.08*g['q'],.46*g['q']); seg.append((r/PX,np.radians(a)*r/PX,np.radians(b)*r/PX,float(s)))
    w = np.arange(-.5,.5,.004)*g['p']; ys = np.arange(g['racky']-50,g['racky']+50,2.)
    def symx(x0): x = np.arange(x0,g['rackx'][1],g['p']); return sum(at(x-23.5,np.full(len(x),y)).sum()+at(x+23.5,np.full(len(x),y)).sum() for y in range(g['racky']-20,g['racky']+16,4))
    x0 = phase(symx,g['p'],g['rackx'][0]+np.arange(-30,30,.5)); x = np.arange(x0,g['rackx'][1],g['p']); rk = []
    for y in ys: pr = np.mean([at(q+w,np.full(len(w),y)) for q in x],0); a, b, s = widths(pr,w,.08*g['p'],.46*g['p']); rk.append(((c[1]-y)/PX,a/PX,b/PX,float(s)))
    prof = lambda y0, y1: None
    out[n] = dict(R=R/PX,q=g['q'],p=g['p']/PX,t0=float(t[-1]),n=g['n'],x0=(x0-c[0])/PX,seg=seg,rack=rk)
    print(n,'pitch radius %.2f'%(R/PX),'teeth clear',np.round(t,2),'rack tooth 1 at %.2f'%((x0-c[0])/PX)); print(' seg ',[tuple(round(v,2) for v in s) for s in seg][::2]); print(' rack',[tuple(round(v,2) for v in s) for s in rk][::2])
json.dump(out,open(os.path.join(H,'racks.json'),'w'))
