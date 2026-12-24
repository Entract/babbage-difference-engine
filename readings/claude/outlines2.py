"""Latch, lock and reset stop outlines, fitted to the ink (t-125)."""
import json, os, numpy as np
from outlines import snap, A, im, H, S, L, W
from measure import fit_circle
G = lambda p: np.array(p,float)/2+[1880,4800]
K = lambda p: np.array(p,float)/3.5+[1840,5860]
seeds = {'detent_upper': G([(497,113),(585,95),(622,157),(545,192),(458,563),(328,585)]),
 'detent_lower': G([(300,655),(262,730),(250,820),(262,930),(290,995),(392,1196),(485,1155),(370,955),(355,870),(372,797)]),
 'spring_case': G([(425,930),(700,792),(820,1033),(540,1167)]),
 'support_arm': G([(1255,410),(265,945),(110,1020),(58,1085),(30,1210),(80,1190),(125,1280),(80,1305),(150,1345),(225,1360),(310,1340),(1360,872)]),
 'lock': K([(117,194),(897,287),(1150,480),(850,615),(78,528)]),
 'reset_stop': A([(1548,652),(1591,641),(1600,740),(1625,865),(1665,985),(1735,1130),(1560,1000),(1578,930),(1560,830),(1550,740)])}
out = {}
for k, s in seeds.items():
    q, inf = snap(s, 6); out[k] = {'px': np.round(q,2).tolist(), 'edge_ink_support': inf}; print(k, 'moved', round(float(np.hypot(*(q-s).T).max()),1), 'on ink', sum(x is not None for x in inf), '/', len(inf))
piv = fit_circle((2089.5,5141), 61.5, 8); hole = fit_circle(piv[0][:2], 39, 6); out['detent_pivot'] = {'px': piv[0][:2], 'ring_r': piv[0][2], 'hole_r': hole[0][2]}; print('pivot', piv, hole)
json.dump(out, open(os.path.join(H,'outlines2.json'),'w'), indent=1)
from PIL import Image, ImageDraw
b = (1840,4800,3560,6080); o = Image.fromarray(im[b[1]:b[3],b[0]:b[2]].astype('uint8')).convert('RGB'); d = ImageDraw.Draw(o)
for k, v in out.items():
    if k != 'detent_pivot': d.line([tuple(np.array(p)-b[:2]) for p in v['px']+v['px'][:1]], fill=(230,30,30), width=2)
x, y = np.array(piv[0][:2])-b[:2]; r = piv[0][2]; d.ellipse((x-r,y-r,x+r,y+r), outline=(230,30,30), width=2); o.save(os.path.join(H,'outlines2-check.png'))
