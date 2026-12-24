"""The forked ends of the followers that pull the racks (t-144). Swade p. 161: these arms are forked, the link sits inside the fork, and the pairs of cams stand further apart to let the fork pass. A/159 dashes the end of the slot 18 mm from the pin and draws the step 33 mm from it.
Run after turn_links.py; adds `forks` to web/links.json. The cheeks' thickness (4.7 mm) is OURS: about the thickest that fits between cams 27A and 28A. Also OURS: the drive arms' rack bars are .6 mm narrower, to clear the carry levers' shafts."""
import json, os
from shapely.geometry import Polygon, Point, box
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H,'../../site'); K, D = (json.load(open(os.path.join(W,n+'.json'),encoding='utf8')) for n in ('links','drive'))
SLOT, STEP, CHEEK, IN = 18., 33., 4.7, 4.8; out = {}
r3 = lambda g: [[round(x,3),round(y,3)] for x,y in g.exterior.coords[:-1]]
for C in [*K['turns'].values(),*K['second']['turns'].values()]:
    f = D['followers'][str(C['cams'])]; a = [p for p in f['parts'] if p['kind'] == 'arm'][0]; g = Polygon(a['p']).buffer(0); pin = Point(f['pivot'][0]+C['p'][0],f['pivot'][1]-C['p'][1]); mid = sum(a['z'])/2; T = IN+CHEEK
    big = lambda s: [q for q in (s.geoms if hasattr(s,'geoms') else [s]) if q.area > 1]; end, slot = g.intersection(pin.buffer(STEP)), pin.buffer(SLOT)
    out[str(C['cams'])] = [*[dict(p=r3(q),z=a['z']) for q in big(g.difference(pin.buffer(STEP)))],*[dict(p=r3(q),z=[mid-T,mid+T]) for q in big(end.difference(slot))],*[dict(p=r3(q),z=z) for q in big(end.intersection(slot)) for z in ([mid-T,mid-IN],[mid+IN,mid+T])]]
    lo, hi = D['cams'][str(f['pair'][0])]['z'][1], D['cams'][str(f['pair'][1])]['z'][0]; print('cams %s: gap %.1f mm, fork %.1f; clear %.2f below, %.2f above'%(f['pair'],hi-lo,2*T,mid-T-lo,hi-mid-T),'eye to pin: arm reaches past the pin' if g.contains(pin.buffer(6)) else 'PIN NOT IN THE ARM')
for L in (K,K['second']): L['turns']['arm']['bar'] = [-68.9,-75.9]
K['forks'] = out; json.dump(K,open(os.path.join(W,'links.json'),'w',encoding='utf8'),separators=(',',':'))
