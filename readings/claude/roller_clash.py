"""Why do cams 9A and 10A clash near crank 0 (t-129)? The sectors' pairs are the only lifting pairs with a roller: here 9E, on 10A, against a sliding arm on 9A. A roller cannot start down a step until it has rolled round the corner.
Test: the same traced cams and follower (A/168), first as drawn, then with the roller shrunk to a small foot at the point where it touches 10A, then with 9A turned on the shaft.
Squeeze = degrees by which the two cams push the follower against each other; play = the most it could rattle there.   python roller_clash.py scratch"""
from cam_vert_trace import *
c = piv['sector'][0]; W = np.arange(-15,15.001,.08); spin = lambda g, a, o: affinity.rotate(g,a,origin=tuple(o)); RC, RR = piv['roller9E'][0], piv['roller9E'][1]; u = (C-RC)/np.hypot(*(C-RC)); PXMM = 294.4/25.4
foot = lambda r: Point(*(RC+u*(RR-r))).buffer(r,48)
SLIDE = [spin(nose['q'],w,c) for w in W]; WIN = dict(drop=(-8,14),half=(66,84),full=(174,192))
def free(k, N, t): g = spin(cam[k],-t,C); return np.array([g.intersection(x).area < 60 for x in N])
def run(rr, turn=0., cut=0.):
    R = [spin(foot(rr),w,c) for w in W]; out = {}
    for n, (a, b) in WIN.items():
        gap = []
        for k in np.arange(a,b+.01,.5):
            fa, fb = W[free('10',R,k-DRAWN)], W[free('9',SLIDE,k-DRAWN+turn)]; s = 1 if np.mean(fa) > np.mean(fb) else -1; gap.append(((fb.max()-fa.min()) if s > 0 else (fa.max()-fb.min()),k))
        out[n] = (min(gap),max(gap))
    return out
def figure(out, k=1.):
    """the moment of the clash, laid out from the traced outlines"""
    from PIL import ImageFont; Sx = 760; im = Image.new('RGB',(2*Sx+20,845),(222,221,211)); d = ImageDraw.Draw(im); F1, F2 = ImageFont.truetype('georgia.ttf',30), ImageFont.truetype('georgia.ttf',23)
    at = {}
    for i, (rr, head) in enumerate(((RR,'With his roller'),(1.5*PXMM,'With a narrow foot'))):
        R = [spin(foot(rr),w,c) for w in W]; fa, fb = W[free('10',R,k-DRAWN)], W[free('9',SLIDE,k-DRAWN)]; w = fa.min() if np.mean(fa) > np.mean(fb) else fa.max(); g10, g9 = spin(cam['10'],-(k-DRAWN),C), spin(cam['9'],-(k-DRAWN),C); ro, sl = spin(foot(rr),w,c), spin(nose['q'],w,c)
        for j, (cm, nose_, o, col, name) in enumerate(((g10,ro,ro.centroid,(154,160,163),'cam 10A'),(g9,sl,spin(Point(*xy(231.5,1911)),w,c),(181,138,72),'cam 9A'))):
            X0, Y0 = i*(Sx+20), 60+j*400; z = .62; o = at.setdefault(j,o); view = lambda p: [((x-o.x)*z+Sx/2,(y-o.y)*z+190) for x, y in p]; tile = Image.new('RGB',(Sx,385),(238,238,231)); t = ImageDraw.Draw(tile)
            t.polygon(view(cm.exterior.coords),fill=col,outline=(40,40,40)); t.polygon(view(nose_.exterior.coords),fill=(95,120,150),outline=(30,30,30))
            for q in getattr(cm.intersection(nose_),'geoms',[cm.intersection(nose_)]):
                if q.geom_type == 'Polygon' and q.area > 60: t.polygon(view(q.exterior.coords),fill=(205,45,30))
            t.text((14,340),name+(', the roller' if j == 0 and i == 0 else ', a narrow foot' if j == 0 else ', the sliding arm'),fill=(28,34,50),font=F2); im.paste(tile,(X0,Y0))
        d.text((i*(Sx+20)+14,14),head,fill=(28,34,50),font=F1)
    im.save(out)
if __name__ == '__main__' and 'fig' in sys.argv: figure(sys.argv[1]+'/clash.png')
elif __name__ == '__main__':
    print('roller radius %.1f mm'%(RR/PXMM))
    for name, a in (('as drawn',(RR,)),('roller shrunk to 4 mm',(4*PXMM,)),('roller shrunk to 1.5 mm',(1.5*PXMM,)),('9A turned 2 degrees',(RR,2.)),('9A turned 4',(RR,4.)),('9A turned -2',(RR,-2.)),('9A turned -4',(RR,-4.)),('9A turned -6',(RR,-6.))):
        o = run(*a); print(f'{name:24}',' | '.join(f'{n}: squeeze {max(-v[0][0],0):4.1f} at {v[0][1]:5.1f}, play {max(v[1][0],0):4.1f}' for n, v in o.items()),flush=True)
