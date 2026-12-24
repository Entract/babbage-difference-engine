"""Second, blind reading of the link outlines (t-131), 24 December 2026. Read by eye from raw crops of A/159 and A/160, with no overlay and before the first reading's numbers were looked at.
Then compared with the reading the model is built from (Codex's, ../codex/outlines-lift-links.json). Sheet pixels, 11.59 to a millimetre.   python links_second.py"""
import json, os, numpy as np
from shapely.geometry import Polygon, Point
H = os.path.dirname(os.path.abspath(__file__)); K = json.load(open(os.path.join(H,'../codex/outlines-lift-links.json'))); P, T = K['parts'], K['trains']; PX = 294.4/25.4
# A/159: middle of each follower's shaft, and the arm's seat half way through its bar
ARM = dict(odd_lock=((7629,6180),(7694,5082.4)),even_lock=((10758,4791),(10821,5822)),odd_sector=((6510,4595.5),(6613,5626.6)),even_sector=((6619,5026),(6723.7,6056.6)),
    odd_figure=((10563,3236),(10492.6,4263)),even_figure=((9878,6053.6),(9805.7,4946.5)),odd_warning=((9397,2233),(9316,3266)),even_warning=((6939,2950),(6859,3980.6)))
# A/160: fulcrum, far pin of the bell crank, upper pin of the lock's link, middle of the pocket in the bar
DISC = dict(G0_journal=(2900,7605,64),G0_boss=(2900,7605,103),even_4X_e=(2015,7694,54),even_4X_r=(2057.9,5160,53.5),H0_journal=(3131,7348,62),H0_boss=(3131,7348,103),even_5P_pin=(3249,5614,50),
    G1_journal=(4946,7607,64),G1_boss=(4946,7607,104),odd_4X_e=(4059,7696,54),odd_4X_r=(4101.4,5167.9,53.5),odd_4r_alt=(4029,4991,54),H1_journal=(5178,7354,62),H1_boss=(5178,7354,103),odd_5P_pin=(5297,5619,50))
OUT = dict(even_9Y2=[(2839,7690),(2982,7668),(3001,8230),(2998,8281),(2921,8283),(2914,8235)],even_9Y1=[(2114,7636),(2824,7538),(2843,7690),(2118,7733)],
    even_16Q_down=[(3053,7413),(3200,7426),(3100,8232),(3089,8287),(3011,8279),(3013,8232)],even_16Q_fork=[(2358,7224),(2549,7224),(2704,7249),(2804,7265),(3065,7271),(3053,7413),(2796,7376),(2527,7376),(2348,7342)],
    odd_9Y2=[(4881,7690),(5026,7673),(5050,8233),(5044,8283),(4967,8285),(4962,8235)],odd_16Q_down=[(5099,7421),(5246,7431),(5147,8235),(5139,8290),(5063,8284),(5061,8233)])
OUT.update(even_L=[(1678,3000),(1678,4650),(1981,3000),(1981,4595),(1926,5221),(2192,5090),(2057.9,5310)],odd_L=[(3722,3000),(3722,4659),(4026,3000),(4026,4600),(3966,5232),(4239,5107),(4101.4,5318)])
# A/177: the forks in plan, corners only
FORK = {'7R1_6':[(6793,3511),(6793,3606),(6346,3310),(6343,3798),(6346,3381),(6343,3728),(6714,3555)],'16Q1_7':[(8859,4550),(8859,4646),(8412,4359),(8408,4846),(8412,4428),(8408,4775),(8780,4600)],'5P1_7':[(7814,5123),(7814,5216),(7369,4927),(7364,5413),(7369,4997),(7364,5343)]}
BEND = [(6126,4483),(6487,4227),(6201,4577),(6487,4318)]      # the bell crank's bent arm, A/177, against lock_links.py
BOX = dict(even_9Y_pocket=(2914,3002,8299),even_16Q_pocket=(3011,3095,8299),odd_9Y_pocket=(4961,5053,8301),odd_16Q_pocket=(5058,5145,8299))
if __name__ == '__main__':
    print('A/159 arms, mm: length first / second, then how far apart pivot and seat were read')
    for n, (a, s) in ARM.items():
        t = T[n]; A, S = np.array(t['pivot_159']), np.array(t['seat_159']); l1, l2 = np.hypot(*(S-A))/PX, np.hypot(s[0]-a[0],s[1]-a[1])/PX; print(f'  {n:13} {l1:7.2f} {l2:7.2f}  {100*(l2/l1-1):+.1f}%   pivot {np.hypot(*(A-a))/PX:.2f}  seat {np.hypot(*(S-s))/PX:.2f}')
    print('A/160 pins and bosses, mm apart: place, radius')
    for n, (x, y, r) in DISC.items(): p = P[n]; print(f'  {n:13} {np.hypot(p["center_px"][0]-x,p["center_px"][1]-y)/PX:.2f}  {(p["radius_px"]-r)/PX:+.2f}')
    print('A/160 outlines: furthest corner of the second reading from the first outline, mm')
    for n, q in OUT.items(): g = Polygon(P[n]['px']).exterior; print(f'  {n:14} '+' '.join(f'{g.distance(Point(v))/PX:.2f}' for v in q))
    for n, (a, b, c) in BOX.items(): q = np.array(P[n]['px']); print(f'  {n:16} left {(q[:,0].min()-a)/PX:+.2f} right {(q[:,0].max()-b)/PX:+.2f} bottom {(q[:,1].max()-c)/PX:+.2f}')
    print('A/177 forks, mm'); [print(f'  {n:8} '+' '.join(f'{Polygon(P[n]["px"]).exterior.distance(Point(v))/PX:.2f}' for v in q)) for n, q in FORK.items()]
