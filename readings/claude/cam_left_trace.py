"""Trace the four cams of A/170's left view, with rollers, pivots and link pins. Which line belongs to which cam: see cams-left.md."""
from cam_left import *
import json
circle, edge = cu.circle, cu.edge; S = 3472/300.; al = range(0,360,4); P = lambda x, y: np.array([x,y],float)*K
ang = lambda *ex: [a for a in al if not any(lo <= a <= hi for lo, hi in ex)]
circ = {'shaft': (C,R,m,n)}
for k, c, r, w, a in (('pivotH_pin',P(377.5,985.5),143,14,al),('pivotK_pin',P(633.5,271),134,16,al),('roller26',P(618,852),226,14,al),('roller25',P(228,754.5),226,14,al),('roller24',P(746.5,416),226,14,al),('roller23',P(451,297),226,14,al),
                      ('linkFig_pin',P(309.5,578),90,20,al),('linkWarn_pin',P(619,410),84,20,al)):
    circ[k] = circle(c,r,w,a)
HI, LO, HW, LW = 1912, 1345, 1916, 1658
SEG = {'cam26': [(339,HI,381.5,HI),(381.5,HI,444,LO),(444,LO,635,LO),(635,LO,699,HI)],
       'cam25': [(173.5,HI,362,HI),(362,HI,422,LO),(422,LO,470.5,LO),(470.5,LO,533.5,HI)],
       'cam24': [(327.5,LW,629,LW),(629,LW,657,HW),(657.2,HW,659.3,HW),(659.3,HW,687.5,LW)],
       'cam23': [(267.6,HW,567.5,HW),(567.5,HW,595,LW),(595,LW,600.2,LW),(600.2,LW,627.6,HW)]}
def seg(a0, r0, a1, r1):
    """measure the line along one stretch; bridge dashes, lettering and crossings with a smooth curve through what was measured"""
    A = np.arange(a0+.5, a1-.4, .5); g0 = r0+(r1-r0)*(A-a0)/(a1-a0); flat = r0 == r1
    e = np.array([edge(C,a,q,9 if flat else 24,5) for a, q in zip(A,g0)]); ok = np.isfinite(e); deg = min(3, max(0,ok.sum()//4)) if not flat else min(5, ok.sum()//20)
    u = (A-a0)/(a1-a0)
    for t, w in ((14,0),(9,0),(6,8),(4,5),(3,5)):                   # wide look first, then measure again close to the fitted curve
        if w: e = np.array([edge(C,a,q,w,5) for a, q in zip(A,f)]); ok = np.isfinite(e) & (abs(e-f) < t)
        c = np.polyfit(u[ok], e[ok], deg); f = np.polyval(c,u); ok = np.isfinite(e) & (abs(e-f) < t)
    f = np.clip(f, min(r0,r1)-6, max(r0,r1)+6) if flat else np.clip(f, min(r0,r1), max(r0,r1)); return A, np.where(ok, e, f), ok.mean(), float(np.median(abs(e[ok]-f[ok])))
prof = {}; note = []
for k, ss in SEG.items():
    q = [seg(*s) for s in ss]; prof[k] = [(float(a),float(r)) for A, r, *_ in q for a, r in zip(A,r)]
    note.append((k, [(f'{s[0]:.0f}-{s[2]:.0f}', f'{100*x[2]:.0f}% on ink', round(x[3],1)) for s, x in zip(ss,q)]))
xy = lambda a, r: (float(C[0]+r*np.sin(np.radians(a))), float(C[1]-r*np.cos(np.radians(a))))
if __name__ == '__main__':
    for k, v in circ.items(): print(f'{k:13} {v[0].round(1)} r {v[1]:.1f} miss {v[2]:.2f} pts {v[3]}')
    for x in note: print(*x)
    json.dump({'px_per_mm': S, 'circles': {k: [*map(float,v[0]), float(v[1])] for k, v in circ.items()}, **{k: [xy(a,r) for a, r in v] for k, v in prof.items()}}, open(os.path.join(H,'outlines-cams-left.json'),'w'))
    im = Image.fromarray(np.uint8(g)).convert('RGB'); d = ImageDraw.Draw(im); o = np.array([cu.X0,cu.Y0])
    for k, c in (('cam25',(230,120,0)),('cam26',(0,90,230)),('cam23',(200,0,120)),('cam24',(0,150,90))): d.line([tuple(np.array(xy(a,r))-o) for a, r in prof[k]+prof[k][:1]], fill=c, width=7)
    for k, v in circ.items(): x, y = v[0]-o; d.ellipse((x-v[1],y-v[1],x+v[1],y+v[1]), outline=(220,0,0), width=6)
    im.resize((1150,1350)).save(sys.argv[1]+'/left.png')
