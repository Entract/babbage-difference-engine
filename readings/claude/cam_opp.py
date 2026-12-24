"""A/159 right-hand plan unrolled about camshaft B: only short pieces of cam are drawn. python -X utf8 cam_opp.py <out.png>. Bearings clockwise from the page right."""
import sys, os, numpy as np; from PIL import Image, ImageDraw; from scipy.ndimage import map_coordinates; from scipy.optimize import minimize
Image.MAX_IMAGE_PIXELS = None
im = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../drawings/a159-cams-driving-calculating-axes.jpg')).convert('L'),float)
S = lambda c, r, t: map_coordinates(im,[c[1]+r*np.sin(np.radians(t)),c[0]+r*np.cos(np.radians(t))],order=1); T = np.arange(0,360,1.)
b = min(((S((8652+x,4268+y),r,T).mean(),8652+x,4268+y,r) for r in range(195,240,2) for x in range(-15,16,3) for y in range(-15,16,3)))
o = minimize(lambda q: S(q[:2],q[2],T).mean(),b[1:],method='Nelder-Mead').x; print('shaft B', o.round(1))
a = np.arange(0,360,.05); R = np.arange(1960,1680,-1.); rows = 4; n = len(a)//rows; H = len(R)+24; P = Image.new('L',(n,rows*H),255); d = ImageDraw.Draw(P)
for k in range(rows):
    U = S(o[:2],R[:,None],a[None,k*n:(k+1)*n]); P.paste(Image.fromarray(np.clip((U-U.min(0).mean()+0-20)*1.7,0,255).astype('uint8')),(0,k*H+24))
    for t in range(k*90,(k+1)*90,5): x = (t-k*90)/.05; d.line((x,k*H,x,k*H+24),fill=0); d.text((x+3,k*H+4),str(t),fill=0,font_size=17)
    for r in (1750,1800,1850,1900): d.text((2,k*H+24+1960-r-9),str(r),fill=0,font_size=15)
P.save(sys.argv[1])
