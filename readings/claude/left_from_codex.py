"""Put Codex's left-view outlines in the layout cam_pairs.py reads, and measure how far our edges differ (radius about the shaft, px)."""
import json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); c = json.load(open(os.path.join(H,'../codex/outlines-cams-left.json'),encoding='utf-8'))['parts']; m = json.load(open(os.path.join(H,'outlines-cams-left.json')))
N = dict(shaft='B_shaft', pivotH_pin='H_pivot', pivotK_pin='K_pivot', roller26='3F', roller25='9F', roller24='8F', roller23='7F', linkFig_pin='PH_head', linkWarn_pin='PK_head')
o = {'px_per_mm': m['px_per_mm'], 'circles': {k: [*c[v]['center_px'], c[v]['radius_px']] for k, v in N.items()}}
A = np.arange(0,360,.25); C = np.array(m['circles']['shaft'][:2])
def rad(p):
    v = np.array(p,float)-C; a = np.degrees(np.arctan2(v[:,0],-v[:,1]))%360; i = np.argsort(a); return np.interp(A,a[i],np.hypot(*v.T)[i],period=360)
for k in ('23','24','25','26'):
    o['cam'+k] = c[k+'A']['px']; d = abs(rad(o['cam'+k])-rad(m['cam'+k])); print(f"cam {k}: median {np.median(d):.2f}, 95% {np.percentile(d,95):.2f}, worst {d.max():.1f} px at {A[d.argmax()]:.0f} deg")
print('centres and radii, worst difference px:', max((float(np.abs(np.array(o['circles'][k])-m['circles'][k]).max()),k) for k in N))
json.dump(o, open(os.path.join(H,'outlines-cams-left-codex.json'),'w'))
