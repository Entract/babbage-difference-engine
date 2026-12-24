"""A/170 right view (even sector axes): find the cam centre from the ink, then unroll the sheet about it. Angles clockwise-from-up as seen on the sheet."""
import numpy as np, os, sys
from PIL import Image, ImageDraw
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.optimize import least_squares
Image.MAX_IMAGE_PIXELS = None
H = os.path.dirname(os.path.abspath(__file__)); K = 11522/1800; X0, Y0 = 5700, 1500
g = np.asarray(Image.open(os.path.join(H,'../../drawings/a170-cams-circular-motion-even-axes.jpg')).convert('L').crop((X0,Y0,11200,6300)), float)
ink = np.clip(gaussian_filter(g,25)-gaussian_filter(g,1.2), 0, None)          # dark lines become bright
def samp(x, y): return map_coordinates(ink, [np.asarray(y)-Y0, np.asarray(x)-X0], order=1)
def ray(c, a, r): t = np.radians(a); return samp(c[0]+r*np.sin(t), c[1]-r*np.cos(t))
def edge(c, a, r0, w, lo=6):
    """radius of the darkest line within w px of r0 along the ray at angle a (sub-pixel), or nan"""
    r = np.arange(r0-w, r0+w+.01, .5); v = ray(c,a,r); i = int(v.argmax())
    if v[i] < lo: return np.nan
    s = slice(max(0,i-4), i+5); return float((r[s]*v[s]).sum()/v[s].sum())
def circle(c, r, w, angs):
    """fit a circle to ink near a guess"""
    for ww in (w, w/2, 8, 6):
        q = [(a, edge(c,a,r,ww)) for a in angs]; P = np.array([(c[0]+e*np.sin(np.radians(a)), c[1]-e*np.cos(np.radians(a))) for a, e in q if e == e])
        f = least_squares(lambda p: np.hypot(P[:,0]-p[0],P[:,1]-p[1])-p[2], [*c, r], loss='soft_l1', f_scale=1.5); c, r = f.x[:2], f.x[2]
    d = np.hypot(P[:,0]-c[0],P[:,1]-c[1])-r; return c, r, float(np.median(abs(d))), len(P)
if __name__ == '__main__':
    c = np.array([1380,618])*K
    for n, cc, r, angs in (('shaft B',c,34*K,range(0,360,5)),('outer arc',c,299*K,range(20,170,3)),('inner arc',c,210*K,range(330,360+100,3))): print(n, [np.round(v,2) for v in circle(np.array(cc,float),r,30,angs)])
    C, R, *_ = circle(np.array(c,float),299*K,30,range(20,170,3)); r = np.arange(1150,2050,1.); A = np.arange(0,360,.1)
    U = np.stack([ray(C,a,r) for a in A],1)[::-1]; im = Image.fromarray(np.uint8(255-np.clip(U*6,0,255))).convert('RGB'); d = ImageDraw.Draw(im)
    for a in range(0,360,30): d.line([(a*10,0),(a*10,12)],fill='red',width=4); d.text((a*10+6,0),str(a),fill='red',font_size=36)
    for q in range(1200,2050,100): d.text((2,2050-q-18),str(q),fill='blue',font_size=30)
    im.resize((1800,900)).save(sys.argv[1]+'/unwrap.png')
