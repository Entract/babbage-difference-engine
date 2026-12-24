"""Plan outlines fitted to the ink on A/171 (t-124). Seeds are placed by eye; every edge is then line-fitted to the scan."""
import json, os, numpy as np
from measure import im, samp, H
S = 11.592
m = json.load(open(os.path.join(H,'measurements.json')))
C, W, L = [np.array(m[k][0][:2]) for k in ('carry_collar','warning_ring','left_wheel_ring')]
def snap(P, reach=9, step=1.0):
    P = np.array(P, float); n = len(P); lines = []; info = []
    for i in range(n):
        a, b = P[i], P[(i+1)%n]; u = b-a; ln = np.hypot(*u); u = u/ln; v = np.array([-u[1],u[0]])
        t = np.linspace(.12*ln, .88*ln, max(8,int(ln*.76/step))); o = np.arange(-reach, reach+.01, .5)
        X = a+u*t[:,None]; G = samp(X[:,0,None]+v[0]*o, X[:,1,None]+v[1]*o); dep = np.median(G,1)-G.min(1); off = o[G.argmin(1)]
        ok = dep > 14; f = (0.,0.); res = None
        if ok.sum() >= 5:
            best = None
            for q in np.linspace(-reach, reach, 37):
                for sl in np.linspace(-.12,.12,13) if ln > 40 else (0.,):
                    c = (ok & (abs(off-q-sl*(t-ln/2)) < 1.6)).sum()
                    if best is None or c > best[0] or (c == best[0] and abs(q) < abs(best[1])): best = (c,q,sl)
            k = ok & (abs(off-best[1]-best[2]*(t-ln/2)) < 1.8)
            if k.sum() >= max(4,.35*len(t)):
                f = tuple(np.polyfit(t[k]-ln/2, off[k], 1 if ln > 40 else 0)) if ln > 40 else (0., off[k].mean()); res = float(k.mean())
        p = a+u*ln/2+v*f[1]; d = u+v*f[0]; lines.append((p, d/np.hypot(*d))); info.append(None if res is None else round(res,2))
    Q = []
    for i in range(n):
        (p,d),(q,e) = lines[i-1], lines[i]; cr = d[0]*e[1]-d[1]*e[0]; x = None
        if abs(cr) > .2: x = p+d*(((q-p)[0]*e[1]-(q-p)[1]*e[0])/cr)
        if x is None or np.hypot(*(x-P[i])) > 14: x = (p+d*((P[i]-p)@d)+q+e*((P[i]-q)@e))/2
        Q.append(x)
    return np.array(Q), info
A = lambda p: np.array(p,float)+[1742,4255]                 # seeds read off a 1:1 plate
B = lambda p: np.array(p,float)*1300/1500+[2450,3650]
D = lambda p: np.array(p,float)*1700/1500+[1800,5300]
seeds = {
 'lever_long_limb': A([(1125,630),(1650,312),(1661,365),(1172,698)]),
 'lever_pad': A([(1638,257),(1675,300),(1661,375),(1640,432),(1570,477),(1601,406),(1618,340),(1623,290)]),
 'lever_detent_neck': A([(775,727),(480,727),(476,783),(775,806)]),
 'lever_detent_head': A([(449,567),(510,594),(492,650),(481,727),(476,783),(484,850),(498,926),(436,944),(425,913),(444,886),(420,875),(413,835),(411,797),(426,782),(411,770),(409,735),(416,682),(440,665),(427,640),(450,622),(438,598)]),
 'lever_stem': A([(945,980),(1017,980),(1010,1130),(953,1130)]),
 'lever_horns': A([(813,1083),(880,1110),(950,1122),(1010,1122),(1080,1107),(1160,1075),(1191,1195),(1163,1210),(1133,1143),(1080,1160),(1010,1172),(950,1172),(876,1161),(858,1217),(800,1198),(786,1236),(760,1222)]),
 'lever_claw': np.array([(505,1688),(455,1697),(410,1725),(370,1770),(348,1825),(343,1890),(352,1925),(372,1938),(382,1935),(384,1900),(381,1860),(391,1815),(420,1765),(470,1736),(512,1738)],float)+[2100,3680],
 'arm_bar': B([(655,510),(627,115),(683,85),(683,135),(755,500),(741,560),(658,560)]),
 'arm_block': B([(498,241),(560,170),(622,115),(675,82),(717,80),(700,124),(683,136),(630,168),(596,206)]),
 'outer_nib': D([(556,322),(537,290),(550,269),(570,280),(582,302)]),
 'inner_nib': D([(572,346),(612,383),(622,376),(601,326)]),
}
out = {}
for k, s in seeds.items():
    q, inf = snap(s, 5 if 'claw' in k else 7 if 'nib' in k else 9)
    out[k] = {'px': np.round(q,2).tolist(), 'edge_ink_support': inf, 'moved_px_max': round(float(np.hypot(*(q-s).T).max()),1)}
    print(k, 'moved', out[k]['moved_px_max'], 'edges on ink', sum(x is not None for x in inf), '/', len(inf))
# tooth: flank position against radius, median over clean flanks of all 40 teeth, both wheels
prof = {}
R = np.array(m['right_wheel_ring'][0][:2])
for r in range(556, 612, 4):
    h = []
    for c in (L, R):
        t = np.radians(np.arange(0,360,.02)); P = np.mean([samp(c[0]+q*np.cos(t), c[1]+q*np.sin(t)) for q in (r-1,r,r+1)],0)
        for k in range(40):
            for s in (-1,1):
                a0 = 2+9*k+s*2.25; j = (np.arange(int((a0-1.6)/.02), int((a0+1.6)/.02)))%len(t); g = P[j]
                if np.median(g)-g.min() > 20: h.append(((j[g.argmin()]*.02-(2+9*k)+180)%360-180)*s)
    prof[r] = (round(float(np.median(h)),3), round(float(np.std(h)),3), len(h))
print('tooth half-angle by radius', prof)
json.dump({'px_per_mm': S, 'carry_axis': C.tolist(), 'warning_axis': W.tolist(), 'wheel_axis': L.tolist(), 'parts': out, 'tooth_half_angle_deg': prof}, open(os.path.join(H,'outlines.json'),'w'), indent=1)
from PIL import Image, ImageDraw
x0,y0,x1,y1 = 2100,3680,3700,5760; z = 1
o = Image.fromarray(im[y0:y1,x0:x1].astype('uint8')).convert('RGB'); d = ImageDraw.Draw(o)
for k, v in out.items(): d.line([tuple(np.array(p)-[x0,y0]) for p in v['px']+v['px'][:1]], fill=(230,30,30), width=2)
for k in range(40):
    if 24 <= k <= 36:
        a = [(2+9*k+s*h[0], r) for s, rr in ((-1,sorted(prof)),(1,sorted(prof,reverse=True))) for r, h in ((r,prof[r]) for r in rr)]
        d.line([tuple(L+r*np.array([np.cos(np.radians(t)),np.sin(np.radians(t))])-[x0,y0]) for t, r in a], fill=(230,30,30), width=2)
o.save(os.path.join(H,'outlines-check.png'))
