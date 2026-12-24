"""Drive arm, figure zero stop, sector web, lug, restoring arm and sector stop, fitted to the ink (t-125)."""
import json, os, numpy as np
from outlines import snap, im, H
seeds = {'drive_arm': [(3101.7,5831),(3114.3,5854),(2915,6010),(2860.7,5922.3)],
 'zero_stop': [(3160.5,5787.5),(3190,5770),(3225,5751),(3270,5735),(3315,5727),(3536,5726),(3536,5813.5),(3290,5813.5),(3250,5808),(3210,5806),(3175,5815)],
 'stop_body': [(3753.6,7195),(3965.9,7096),(4024.5,7223),(3811,7321)], 'stop_lug': [(3898.6,7051),(3936.4,7033.6),(3965.9,7096),(3920.5,7116.4)],
 'sector_tail': [(3817,6896.8),(3868,7111.8),(3914.5,7097.3),(3892.7,7034.5),(3930.5,7018.6),(3984,7133.6),(4002.3,7124)],
 'sector_edge': [(3497.6,6535),(3235,6443)], 'sector_lug': [(4153.2,6797.3),(4225.9,6819),(4207.7,6858),(4134,6837.3)],
 'restoring_arm': [(3952.7,6151.8),(3995,6171.8),(3891.4,6422.7),(3825.5,6392.7)]}
out = {}
for k, s in seeds.items():
    s = np.array(s,float)
    if k in ('sector_tail','sector_edge'): q, inf = s, None      # open outlines: read by eye at 2.2x, about 1 px
    else: q, inf = snap(s, 5); print(k, 'moved', round(float(np.hypot(*(q-s).T).max()),1), 'on ink', sum(x is not None for x in inf), '/', len(inf))
    out[k] = {'px': np.round(q,2).tolist()}
json.dump(out, open(os.path.join(H,'outlines3.json'),'w'), indent=1)
from PIL import Image, ImageDraw
b = (2820,5640,4260,7360); o = Image.fromarray(im[b[1]:b[3],b[0]:b[2]].astype('uint8')).convert('RGB'); d = ImageDraw.Draw(o)
for k, v in out.items(): d.line([tuple(np.array(p)-b[:2]) for p in v['px']+(v['px'][:1] if 'sector_t' not in k and 'edge' not in k else [])], fill=(230,30,30), width=2)
o.save(os.path.join(H,'outlines3-check.png'))
