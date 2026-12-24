"""Codex's cam outlines in my file format, and how far the two readings differ."""
import json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); M = json.load(open(os.path.join(H,'outlines-cams.json'))); X = json.load(open(os.path.join(H,'../codex/outlines-cams.json'),encoding='utf-8'))['parts']
pt = {'shaft':'B_shaft','pivot_hub':'I_boss','pivot_pin':'I_pivot','roller27':'1F','roller28':'2F','link_eye':'P_eye','link_pin':'P_head'}
out = {'px_per_mm': 294.4/25.4, 'circles': {k: [*X[v]['center_px'], X[v]['radius_px']] for k, v in pt.items()}, 'cam27': X['27A']['px'], 'cam28': X['28A']['px'], 'order': M['order']}
json.dump(out, open(os.path.join(H,'outlines-cams-codex.json'),'w'))
C = np.array(M['circles']['shaft'][:2]); pol = lambda p: (np.degrees(np.arctan2(p[:,0]-C[0], C[1]-p[:,1]))%360, np.hypot(*(p-C).T))
print('=== cams, two readings')
for k in pt: a, b = np.array(M['circles'][k]), np.array(out['circles'][k]); print(f'  {k:10} centres {np.hypot(*(a-b)[:2]):.2f} px apart, radii differ {abs(a[2]-b[2]):.2f} px')
for k in ('cam27','cam28'):
    a, r = pol(np.array(M[k])); a2, r2 = pol(np.array(out[k])); o = np.argsort(a2); d = np.abs(r-np.interp(a, a2[o], r2[o], period=360)); print(f'  {k}: median {np.median(d):.2f} px, 95% within {np.percentile(d,95):.1f}, worst {d.max():.1f} px at {a[d.argmax()]:.0f} deg ({len(d)} points)')
