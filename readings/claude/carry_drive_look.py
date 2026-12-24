"""A/165 fig. 5 unrolled: the big part-toothed wheel and its pinion. python -X utf8 carry_drive_look.py <outdir>"""
import sys, os, numpy as np
from PIL import Image, ImageDraw; from scipy.ndimage import map_coordinates; from scipy.optimize import minimize
Image.MAX_IMAGE_PIXELS = None
im = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../drawings/a165-details-plan-elevation.jpg')).convert('L'),float)
def samp(c,r,th): return map_coordinates(im,[c[1]-r*np.cos(th),c[0]+r*np.sin(th)],order=1)     # th clockwise from the top
def fit(c0,r0,w=45):     # sharpest dark ring of radius near r0
    th = np.radians(np.arange(0,360,1.)); best = None
    for r in np.arange(r0-w,r0+w,2.):
        for dx in range(-24,25,4):
            for dy in range(-24,25,4):
                v = samp((c0[0]+dx,c0[1]+dy),r,th).mean()
                if best is None or v < best[0]: best = (v,c0[0]+dx,c0[1]+dy,r)
    f = lambda q: samp(q[:2],q[2],th).mean(); o = minimize(f,best[1:],method='Nelder-Mead',options=dict(xatol=.05,fatol=.01)); return o.x, o.fun
def unroll(c,lo,hi,out,step=.05,rows=3):
    a = np.arange(0,360,step); r = np.arange(hi,lo,-1.5); U = samp(c,r[:,None],np.radians(a)[None]); n = len(a)//rows; H = len(r)
    S = Image.new('L',(n,rows*(H+26)),255)
    for k in range(rows): S.paste(Image.fromarray(np.clip((U[:,k*n:(k+1)*n]-90)*1.8,0,255).astype('uint8')),(0,k*(H+26)+26))
    d = ImageDraw.Draw(S)
    for k in range(rows):
        for t in range(0,360,5):
            x = t/step-k*n
            if 0 <= x < n: d.text((x+2,k*(H+26)+6),str(t),fill=0,font_size=18); d.line((x,k*(H+26),x,k*(H+26)+26),fill=0)
    S.save(out)
if __name__ == '__main__':
    o = sys.argv[1]
    (bx,by,br),v = fit((9547,5085),265); (px,py,pr),w = fit((8217,6989),240); print('big shaft',bx,by,br,v,'pinion shaft',px,py,pr,w,'centre distance',np.hypot(bx-px,by-py))
    unroll((bx,by),1520,1850,o+'/big.png'); unroll((px,py),420,760,o+'/pin.png',step=.1,rows=2)
