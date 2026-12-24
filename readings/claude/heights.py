"""Horizontal edges in A/171's opened-out elevation (heights task). Straight from the raw scan."""
import json, os, numpy as np
from measure import im, H
S = 11.592
B = {  # name: (x0, x1, y0, y1) window crossing the part where its edges run horizontally
 'lever_limb': (3050,3250,1650,2720), 'lever_pad': (3310,3360,1650,2760), 'horn_left_c1': (2540,2590,1650,2720), 'claw': (2500,2660,1650,2900),
 'support_arm': (2250,2450,1650,2850), 'arm_top_pad+shank': (3540,3640,1820,2060), 'arm3_pad+shank': (3690,3800,2120,2330), 'collars': (4150,4185,1780,3040),
 'wheelL_teeth': (5225,5278,1560,2800), 'wheelL_barrel': (5305,5335,1560,2800), 'wheelL_web+drive_arm': (5460,5590,1560,2900),
 'wheelR_teeth': (8260,8560,1560,2800), 'zero_stop': (8730,8850,1500,2900), 'comb': (9200,9350,1500,2900),
 'sector_shallow': (6500,6740,1480,2700), 'sector_deep': (7570,7618,1480,2700), 'sector_web_right': (7270,7440,1480,2760), 'reset_stop_arm': (1240,1590,1600,2800)}
def edges(x0, x1, y0, y1):
    # allow slight page tilt: best slope per window
    best = None
    for sl in np.linspace(-.02, .02, 17):
        xs = np.arange(x0, x1); 
        p = np.array([np.mean(im[(y+np.round(sl*(xs-(x0+x1)/2))).astype(int), xs]) for y in range(y0, y1)])
        q = np.sort(p)[:20].mean()
        if best is None or q < best[0]: best = (q, sl, p)
    p = best[2]; bg = np.array([np.median(p[max(0,i-20):i+21]) for i in range(len(p))]); d = bg-p; o = []
    for i in range(3, len(d)-3):
        if d[i] > 16 and d[i] == d[i-3:i+4].max():
            w = d[i-3:i+4].clip(0); o.append((round(float(y0+i+(w*np.arange(-3,4)).sum()/w.sum()),1), int(d[i])))
    return round(best[1],4), o
r = {k: edges(*b) for k, b in B.items()}
json.dump({k: {'tilt': v[0], 'edges_y_strength': v[1]} for k, v in r.items()}, open(os.path.join(H,'heights-raw.json'),'w'), indent=0)
for k, v in r.items(): print(k, v[0], ' '.join(f'{y}({s})' for y, s in v[1]))
