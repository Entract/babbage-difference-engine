"""Heights and thicknesses of the 28 cams, read from the elevation A/163 (t-130). Ink only: dark horizontal lines between the shaft B and the pillar, sheet tilt removed.
Scale: the rims are 12.92 in across (Swade p. 173: outer radius 6.46), measured here between the left and right ends of the cams."""
import numpy as np, os, sys, json
from PIL import Image
from scipy.ndimage import gaussian_filter1d, map_coordinates
from scipy.signal import find_peaks
Image.MAX_IMAGE_PIXELS = None; H = os.path.dirname(os.path.abspath(__file__)); X0, Y0 = 5700, 2230
g = np.asarray(Image.open(os.path.join(H,'../../drawings/a163-elevation.jpg')).convert('L').crop((X0,Y0,6650,3450)),float)
def lines(xa, xb, tilt):
    y = np.arange(60,1150,.25); x = np.arange(xa,xb); v = np.mean([map_coordinates(g,[y+tilt*(q-411),np.full(len(y),q)],order=1) for q in x],0); v = gaussian_filter1d(v,60)-gaussian_filter1d(v,3); return y, v
W = [(205,360),(465,625)]                                   # clear stretches left and right of the shaft
best = max(np.arange(-.03,.0301,.0005), key=lambda t: sum((np.clip(lines(a,b,t)[1],0,None)**2).sum() for a, b in W))
if __name__ == '__main__':
    out = []
    for a, b in W: y, v = lines(a,b,best); p, _ = find_peaks(v,height=v.max()*.18,distance=14); out.append(y[p])
    x = np.arange(100,725,.25); rows = [q for q in range(140,1100)]; v = np.mean([map_coordinates(g,[np.full(len(x),q+0.),x],order=1) for q in rows],0); v = gaussian_filter1d(v,40)-gaussian_filter1d(v,3); p, _ = find_peaks(v,height=v.max()*.2); print('tilt',best,'vertical lines', x[p])
    for o in out: print(len(o), o.tolist())
