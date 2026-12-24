"""Claude's outlines against Codex's blind ones, in scan pixels (11.592 px = 1 mm)."""
import json, os, numpy as np
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
H=os.path.dirname(os.path.abspath(__file__)); J=lambda *p: json.load(open(os.path.join(H,*p)))
A={**J('outlines.json')['parts'],**{k:v for k,v in J('outlines2.json').items() if k!='detent_pivot'}}; B=J('..','codex','outlines.json')['parts']
poly=lambda s,*k: unary_union([Polygon(s[x]['px']).buffer(0) for x in k])
pairs=[(('lever_long_limb',),('lever_limb',)),(('lever_pad',),('lever_pad',)),(('lever_detent_head','lever_detent_neck'),('lever_head',)),(('lever_stem',),('horn_stem',)),(('lever_horns',),('horns_bridge',)),(('lever_claw',),('warning_claw',)),(('arm_bar',),('carry_bar',)),(('arm_block',),('carry_block',)),(('outer_nib',),('figure_outer_nib',)),(('inner_nib',),('figure_inner_nib',)),(('detent_upper','detent_lower'),('detent',)),(('spring_case',),('spring_box',)),(('support_arm',),('detent_support',)),(('lock',),('L1',)),(('reset_stop',),('K',))]
print('=== compare'); print(f"{'part':22}{'median':>8}{'p90':>7}{'max':>7}  px   where max")
for a,b in pairs:
    g,h=poly(A,*a),poly(B,*b)
    if a[0]=='detent_upper': g=unary_union([g,Point(2089.05,5141.09).buffer(61.2)]); h=unary_union([h,Point(2089.05,5141.09).buffer(61.2)])
    pt=lambda s,t:[(s.interpolate(x),s.interpolate(x).distance(t)) for x in np.arange(0,s.length,2)]
    q=pt(g.boundary,h.boundary)+pt(h.boundary,g.boundary); e=np.array([x[1] for x in q]); m=q[int(e.argmax())][0]
    print(f'{a[0]:22}{np.median(e):8.2f}{np.percentile(e,90):7.2f}{e.max():7.1f}       ({m.x:.0f},{m.y:.0f})')
