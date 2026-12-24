"""How uneven are the drawn teeth? Codex's 24 individually traced sector teeth against an even 9 deg spacing."""
from pair import *
CS = json.load(open(os.path.join(H,'..','codex','outlines-sector.json')))['parts']; c = np.array([3752.40,6631.20]); print('=== scatter')
for n, a0 in (('shallow',-155.5),('deep',-38.5)):
    e = []; w = []
    for k in range(12):
        g = Polygon(np.array(CS[f'S_{n}_t{k+1:02d}']['px'])-c); r = g.intersection(Point(0,0).buffer(596,256).difference(Point(0,0).buffer(580,256))); p = np.array(r.exterior.coords); t = np.degrees(np.arctan2(p[:,1],p[:,0])); t = (t-a0-9*k+180)%360-180
        e.append((t.max()+t.min())/2); w.append((t.max()-t.min())/2)
    e = np.array(e)*np.pi/180*588/S; print(n, 'tooth centre off even spacing, mm: mean %.3f, sd %.3f, worst %.3f; half width deg %.2f to %.2f'%(e.mean(), e.std(), abs(e-e.mean()).max(), min(w), max(w)))
