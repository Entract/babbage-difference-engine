"""The number carriage of the Analytical Engine for the walk-around page: every body of plan/sources/ae-reading-claude/model.json as one closed skin.
On the drawing a body is a stack of flat pieces: a toothed ring on a disc on a tube. Where they lie on each other their faces would be hidden inside, or two of them would lie in one plane and flicker in a headset.
So the stack is cut at every height where something begins or ends, the pieces of each layer are joined to one outline, and a face is kept only where metal ends. No outline is changed by more than EPS.
python -X utf8 next_shapes.py MODEL.json OUT/bodies.json"""
import sys, json, shapely
from shapely import set_precision
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely.validation import make_valid

HAIR = .002
EPS = .0016                                                   # inches, 0.04 mm: points closer than this to the line between their neighbours are left out
SHOWN = ['D', 'pin0', 'pin1', 'Dshaft', 'W', 'E', 'Eshaft', 'N', 'M', 'G', 'S', 'Sshaft', 'P', 'K', 'frame']      # the same bodies as on the page; what isn't understood yet is not shown
AXIS = {'pin0': 'D', 'pin1': 'D', 'Dshaft': 'D', 'Eshaft': 'E', 'M': 'G', 'Sshaft': 'S', 'frame': 'D'}
flat = lambda g: [p for p in (g.geoms if hasattr(g, 'geoms') else [g]) if isinstance(p, Polygon) and p.area > 1e-5] if not g.is_empty else []
rings = lambda p: [[[round(x, 5), round(y, 5)] for x, y in r.coords[:-1]] for r in (p.exterior, *p.interiors)]

def body(solids, axis):
    whole = []
    for s in solids:
        p = Polygon(s['outline'], s['holes'])
        p = p if p.is_valid else make_valid(p)
        whole.append((s['z'][0], s['z'][1], p.simplify(EPS, preserve_topology=True)))      # once for each piece, so that a wall that runs through several layers is the same in all of them
    cuts = sorted({round(z, 5) for a, b, *_ in whole for z in (a, b)}); layers = []
    for a, b in zip(cuts, cuts[1:]):
        if b-a < 1e-4: continue
        here = [p for z0, z1, p in whole if z0 < b-1e-6 and z1 > a+1e-6]
        g = unary_union(here) if here else Polygon()
        if here: g = set_precision(g.buffer(HAIR, join_style=2, mitre_limit=20).buffer(-HAIR, join_style=2, mitre_limit=20), 1e-5)      # two pieces that touch on the drawing: no hair between them
        layers.append([a, b, g])
    joined = []                                               # neighbouring layers with the same outline are one
    for q in layers:
        if joined and joined[-1][2].equals_exact(q[2], 1e-6) and not q[2].is_empty: joined[-1][1] = q[1]
        else: joined.append(q)
    empty, out, volume = Polygon(), [], 0
    for i, (a, b, g) in enumerate(joined):
        under = joined[i-1][2] if i and abs(joined[i-1][1]-a) < 1e-6 else empty; over = joined[i+1][2] if i+1 < len(joined) and abs(joined[i+1][0]-b) < 1e-6 else empty
        clean = lambda q: [rings(p) for p in flat(q) if p.buffer(-.0006).area > 0]      # slivers between two outlines that nearly agree
        volume += g.area*(b-a); out.append({'z': [a, b], 'walls': [rings(p) for p in flat(g)], 'top': clean(g.difference(over)), 'bottom': clean(g.difference(under))})
    return {'axis': axis, 'layers': out}, volume

if __name__ == '__main__':
    m = json.load(open(sys.argv[1], encoding='utf8')); out = {'storey': m['storey'], 'bodies': {}}
    for name in SHOWN:
        solids = m['bodies'][name]['solids']; b, v = body(solids, m['axes'][AXIS.get(name, name)]); out['bodies'][name] = b
        n0 = sum(len(s['outline'])+sum(map(len, s['holes'])) for s in solids); n1 = sum(len(r) for l in b['layers'] for p in l['walls'] for r in p)
        # every edge that is shown must lie on an edge of the drawing: the furthest that one is off, over all layers. What was closed are hairs between two pieces of one body
        far = shut = 0
        for l in b['layers']:
            z = sum(l['z'])/2; p = unary_union([(q if (q := Polygon(s['outline'], s['holes'])).is_valid else make_valid(q)) for s in solids if s['z'][0] < z < s['z'][1]]); g = unary_union([Polygon(r[0], r[1:]) for r in l['walls']]); dots = shapely.points(shapely.get_coordinates(shapely.segmentize(g.boundary, .02))); far = max(far, shapely.distance(dots, p.boundary).max()); shut += g.symmetric_difference(p).area*(l['z'][1]-l['z'][0])
        print(f"{name:7s} {len(solids):2d} pieces, {n0:5d} points -> {len(b['layers'])} layers, {n1:5d} points, {v:6.3f} cubic inches, {100*shut/v:.2f} % of it differs from the drawn pieces; no edge is off by more than {far*25.4:.3f} mm")
    json.dump(out, open(sys.argv[2], 'w', encoding='utf8')); print('bodies', len(out['bodies']))
