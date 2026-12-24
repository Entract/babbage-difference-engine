"""Where the cam stack stands beside the adder, and how far below it (t-131). Ink only, A/163; A/159, A/160, A/164 and A/177 as checks. Columns 6 and 7, the two nearest the cams."""
import numpy as np, os, json
from PIL import Image
from scipy.ndimage import gaussian_filter1d, map_coordinates
from scipy.signal import find_peaks
Image.MAX_IMAGE_PIXELS = None; H = os.path.dirname(os.path.abspath(__file__)); S = 1.783
g = np.asarray(Image.open(os.path.join(H,'../../drawings/a163-elevation.jpg')).convert('L'),float)
def lines(x0, x1, y0, y1, vertical, t, n=7):
    """dark lines in a box; t = slope of the sheet's horizontals; positions are given at the box's middle"""
    a, b = ((np.arange(x0,x1,.25), np.arange(y0,y1)) if vertical else (np.arange(y0,y1,.25), np.arange(x0,x1))); m = b.mean()
    v = np.mean([map_coordinates(g,[np.full(len(a),q),a-t*(q-m)] if vertical else [a+t*(q-m),np.full(len(a),q)],order=1) for q in b],0)
    d = gaussian_filter1d(v,50)-gaussian_filter1d(v,3); p, h = find_peaks(d,height=max(3,d.max()*.2),distance=8); return a[p][np.argsort(-d[p])[:n]]
def slope(box):
    return max(np.arange(-.04,.0101,.001),key=lambda t: (lambda x0,x1,y0,y1: (lambda v: np.clip(gaussian_filter1d(v,50)-gaussian_filter1d(v,3),0,None)**2)(np.mean([map_coordinates(g,[np.arange(y0,y1,.25)+t*(q-(x0+x1)/2),np.full(len(np.arange(y0,y1,.25)),q)],order=1) for q in range(x0,x1)],0)).sum())(*box))
if __name__ == '__main__':
    t = [round(slope(b),4) for b in ((5700,6400,3000,3330),(4950,5450,3400,3500),(5700,6070,3400,3500),(5330,5450,1880,2090),(5055,5130,1880,2090))]; print('slope of horizontals: cams, bar left, bar right, wheels 7, wheels 6',t)
    r = lambda v: [round(float(x),1) for x in sorted(v)]
    print('B shaft sides',r(lines(6040,6190,2440,2470,True,t[0]))); print('B shaft sides low',r(lines(6040,6190,3050,3130,True,t[0])))
    for n, x in (('7',5270),('6',4950)): print('wheel',n,'sides',r(lines(x,x+230,1960,1995,True,t[3]))); print('  figure shaft',n,r(lines(x+60,x+180,2900,2980,True,t[3])),r(lines(x+60,x+180,3040,3150,True,t[3])))
    print('bar 12A lines at x 5885',r(lines(5820,5950,3400,3500,False,t[2]))); print('bar at x 5240',r(lines(5180,5300,3400,3500,False,t[1]))); print('bar at 6330-6430 (end, notch)',r(lines(6430,6500,3422,3437,True,0)))
    print('lowest wheels at x 5382',r(lines(5300,5460,1985,2095,False,t[3],12))); print('lowest cam at x 6111',r(lines(5905,6060,3290,3360,False,t[0])))
