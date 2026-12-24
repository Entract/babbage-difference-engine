"""Claude's reading of A/170 right: cams 27A (lower) and 28A (upper), rollers, follower arm, link pin (t-127). Full-sheet px."""
from cam_unwrap import *
import json
S = 3472/300.                 # px per mm from the ruler photographed with the sheet (0-30 cm)
all_ = range(0,360,4)
circ = {n: circle(np.array(c,float),r,w,a) for n, c, r, w, a in (
 ('shaft',(8838,3958),219.6,12,all_),('pivot_hub',(6528,2890),216,20,all_),('pivot_pin',(6528,2890),143,14,all_),
 ('roller27',(8042,1971),226,14,[a for a in all_ if not 180<a<290]),('roller28',(7340,4459),227,14,all_),
 ('link_eye',(6970,5548),176,14,[a for a in all_ if not (240<a<300 or a>320 or a<30)]),('link_pin',(6970,5548),102,10,all_))}
C = np.array(circ['shaft'][0])
def flank(a0, r0, a1, r1, w0=30):
    """follow one sloping line from (a0,r0) to (a1,r1), staying with the ink"""
    out = []; last = 0.
    for a in np.arange(a0, a1+.01, .5):
        guess = r0+(r1-r0)*(a-a0)/(a1-a0)+last; e = edge(C,a,guess,14 if len(out) > 4 else w0)
        if e == e and abs(e-guess) < 25: last = .7*last+.3*(last+e-guess) if out else e-guess; out.append((float(a), e))
    return out
def arc(a0, a1, r0): return [(float(a), e) for a in np.arange(a0,a1+.01,1.) if (e := edge(C,a,r0,14)) == e and abs(e-r0) < 12]
L = {'A': flank(117,1356,178,1903), 'B': flank(186.5,1899,247,1362), 'C': flank(202.5,1899,243,1534)+flank(256.5,1405,261,1362), 'D': flank(275.5,1355.5,336,1896,5)}
hi = arc(338,360+200,1913); lo = arc(249,360+115,1346)
def fill(p):                      # median-of-5 against specks and lettering
    r = np.array([x[1] for x in p]); m = np.array([np.median(r[max(0,i-2):i+3]) for i in range(len(r))]); return [(a, float(b if abs(b-c) < 3 else c)) for (a,b), c in zip(p,m)]
L = {k: fill(v) for k, v in L.items()}; hi, lo = fill(hi), fill(lo)
part = lambda q, a, b: [(x,y) for x, y in q if a <= x <= b]
prof = {'cam27': part(hi,338,560)+[(a+360,r) for a, r in L['C']]+[(a+360,r) for a, r in part(lo,262,273)]+[(a+360,r) for a, r in L['D']],
        'cam28': part(lo,249,475)+[(a+360,r) for a, r in L['A']]+[(a,r) for a, r in part(hi,360+179.5,360+185)]+[(a+360,r) for a, r in L['B']]}
xy = lambda a, r: (float(C[0]+r*np.sin(np.radians(a))), float(C[1]-r*np.cos(np.radians(a))))
if __name__ == '__main__':
    for k, v in circ.items(): print(f'{k:10} centre {v[0].round(1)} r {v[1]:.1f} px = {v[1]/S/25.4:.3f} in, median miss {v[2]:.2f} px, {v[3]} pts')
    for k, v in L.items(): print('flank', k, len(v), 'pts', [round(x,1) for x in v[0]], '->', [round(x,1) for x in v[-1]])
    for k, q in (('high',hi),('low',lo)): r = np.array([x[1] for x in q]); print(k, len(q), 'r', r.min().round(1), r.max().round(1), 'mean in', (r.mean()/S/25.4).round(3))
    I = np.array(circ['pivot_pin'][0])
    for n in ('roller27','roller28','link_pin','shaft'): print('pivot to', n, round(float(np.hypot(*(np.array(circ[n][0])-I)))/S/25.4,3), 'in')
    json.dump({'px_per_mm': S, 'circles': {k: [*map(float,v[0]), float(v[1])] for k, v in circ.items()}, **{k: [xy(a,r) for a, r in v] for k, v in prof.items()}, 'profile_deg_px': prof, 'order': 'cam28 above arm above cam27'}, open(os.path.join(H,'outlines-cams.json'),'w'))
    im = Image.fromarray(np.uint8(g)).convert('RGB'); d = ImageDraw.Draw(im); q = lambda p: [(x-X0,y-Y0) for x, y in p]
    for k, c in (('cam27',(230,60,0)),('cam28',(0,90,230))): d.line(q([xy(a,r) for a, r in prof[k]]+[xy(*prof[k][0])]), fill=c, width=7)
    for k, v in circ.items(): x, y = v[0]-np.array([X0,Y0]); d.ellipse((x-v[1],y-v[1],x+v[1],y+v[1]), outline=(0,150,60), width=6)
    im.resize((1375,1200)).save(sys.argv[1]+'/camtrace.png')
