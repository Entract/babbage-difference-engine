"""My sector-side outlines against Codex's blind ones, scan px."""
import json, os, numpy as np
from shapely.geometry import Polygon
H=os.path.dirname(os.path.abspath(__file__)); J=lambda *p: json.load(open(os.path.join(H,*p)))
A=J('outlines3.json'); B=J('..','codex','outlines-sector.json')['parts']; A={k:v['px'] for k,v in A.items()}
print('=== sector')
for a,b in (('stop_lug','M2_lug'),('sector_lug','S2_a'),('restoring_arm','T2'),('stop_body','M2'),('drive_arm','E1'),('sector_tail','S2_web'),('sector_edge','S2_web')):
    t=Polygon(B[b]['px']).boundary; e=[]
    from shapely.geometry import LineString
    g=LineString(A[a]+(A[a][:1] if 'tail' not in a and 'edge' not in a else [])); e=[g.interpolate(x).distance(t) for x in np.arange(0,g.length,2)]
    print(f'{a:15} median {np.median(e):.2f} p90 {np.percentile(e,90):.2f} max {max(e):.1f}')
