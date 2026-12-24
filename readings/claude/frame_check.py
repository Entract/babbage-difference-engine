"""Do the parts of the eight columns pass cleanly through the bearing plates, and does anything else of theirs reach the trays? (t-143) Uses the page's own outlines and lock movement. frame_check.py small = holes bored 1 mm too small, which must be caught."""
import json, os, sys
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely.affinity import translate, scale, rotate
W = os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../site'); J = lambda n: json.load(open(os.path.join(W,n+'.json'),encoding='utf8')); m, F, E = J('model'), J('frame'), J('engine-data'); P, UP = 177.4965, 28*25.4
tri = lambda i: unary_union([Polygon([m['tris'][i][k+j:k+j+2] for j in (0,2,4)]) for k in range(0,len(m['tris'][i]),6)]); small = 'small' in sys.argv
plates = [[(unary_union([Polygon(p['rings'][0],p['rings'][1:])]).buffer(1 if small else 0),p['span']) for p in F['parts'] if p['name'] == n+' bearing plate'] for n in ('Lower','Upper')]
import math; RHO, PSI = 0, 0; bad = 0; n = 0; worst = 1e9
def home(g, c, odd): return translate(scale(rotate(g,-RHO,origin=(0,0)),-1,1,origin=(0,0)),(c-6)*P) if odd else translate(g,(c-6)*P)
def between(g, c, odd):
    if not odd: return translate(g,(c-6)*P)
    s = m['bodies']['s0']['pivot']; return translate(g,-P*0+(c-6)*P)                    # a round shaft midway between the columns, the same either way
for c in range(8):
    odd = (7-c)%2 == 0; use = [('drive_l',tri(36),0)]+([('warning_shaft',tri(31),1),('carry_shaft',tri(33),1),('restorer',tri(46),2)] if c < 7 else [])
    placed = [(k,home(g,c,odd) if t < 2 else between(g,c,odd)) for k,g,t in use]
    for s in (E['SEAT'],E['OUT'],(E['SEAT']+E['OUT'])/2): placed.append(('lock',translate(tri(42),(c-6)*P-s*m['LD'][0],s*m['LD'][1])))
    for k,g in placed:
        for side in plates:
            n += 1; a = max(g.intersection(p).area for p,_ in side); worst = min(worst,min(g.distance(p) for p,_ in side))
            if a > .01: bad += 1; print('CLASH',k,'column',c,round(a,2),'mm2')
print(n,'passages through the plates,',bad,'clash, least gap %.2f mm'%worst)
lo, hi = -75, 732.5                                                                   # what else is as low as the lower tray or as high as the upper one?
for k,b in m['bodies'].items():
    zs = [(a,c) for _,a,c in b['prisms']]; low = min(a for a,_ in zs); top = max(c for _,c in zs)+UP
    if (low < lo or top > hi) and k not in ('drive_l','drive_g','warning_shaft','carry_shaft','restorer','lock_l','lock_g'): print('reaches a tray:',k,round(low,1),round(top,1),'(stops at the plates)' if k in ('comb_l','comb_g','sector_stop') else 'but it stays %.0f mm inside the tray’s opening'%min(min(v for i,*_ in b['prisms'] for v in m['tris'][i][1::2])+138.3,209.9-max(v for i,*_ in b['prisms'] for v in m['tris'][i][1::2])))
sys.exit(bad > 0)
