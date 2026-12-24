"""Do the parts meet and clear as they must? Heights only (y down, px), from heights.py windows plus a few more."""
import json, os, numpy as np
from heights import edges, r, S, H
from PIL import Image, ImageDraw, ImageFont
IN = 25.4*S
more = {'horn_near_wheel': edges(4950,5015,1650,2720), 'claw_near_wheel': edges(4950,5120,1880,2900), 'inner_nib': edges(5385,5430,1560,2740), 'reset_finger': edges(1625,1650,1600,2800), 'nib_or_wall_left': edges(5290,5300,1560,2740)}
for k, v in more.items(): print(k, v[0], ' '.join(f'{y}({s})' for y, s in v[1]))
near = lambda k, y, src=None: min((e[0] for e in (src or r)[k][1]), key=lambda v: abs(v-y))
# pitch from every feature seen at four levels
P = []
for k, y in [('lever_limb',1711),('support_arm',1861),('wheelL_barrel',1602),('wheelL_teeth',1797),('zero_stop',1843.4),('comb',1550),('sector_shallow',1592),('sector_deep',1589),('reset_stop_arm',1657),('claw',1920)]:
    l = [near(k, y+294.4*i) for i in range(4)]; P.append(np.polyfit(range(4), l, 1)[0])
print('pitch px mean sd', np.mean(P).round(2), np.std(P).round(2), 'mm', (np.mean(P)/S).round(3))
seg = lambda k, a, b, src=None: (near(k,a,src), near(k,b,src))
g = {'lever limb': seg('lever_limb',1711,1749), 'lever pad': seg('lever_pad',1747,1824), 'horn': seg('horn_near_wheel',1712,1765,more), 'claw': seg('claw_near_wheel',1916,1959,more),
 'arm pad': seg('arm_top_pad+shank',1874,1950), 'arm shank': seg('arm_top_pad+shank',1950,1985), 'support arm': seg('support_arm',1861,1900),
 'left teeth': seg('wheelL_teeth',1782,1841), 'lower wheel barrel top to its teeth': (near('wheelL_barrel',1898), near('wheelL_teeth',2077)),
 'right teeth': seg('wheelR_teeth',1774,1832), 'sector shallow': seg('sector_shallow',1593,1654), 'sector deep': seg('sector_deep',1589,1750),
 'drive arm': seg('wheelL_web+drive_arm',1622,1676), 'zero stop finger': seg('zero_stop',1551,1585), 'right barrel': (near('wheelR_teeth',1596), near('wheelR_teeth',1774)), 'inner nib': seg('inner_nib',1708,1805,more)}
print({k: [round(v[0],1), round(v[1],1), f'{(v[1]-v[0])/S:.2f} mm'] for k, v in g.items()})
def ov(a, da, b, db=0): A = np.array(g[a])+da*IN; B = np.array(g[b])+db*IN; return round(float((min(A[1],B[1])-max(A[0],B[0]))/S), 2)
T = []
def t(what, a, da, b, want, db=0):
    v = ov(a, da, b, db); T.append({'check': what, 'overlap_mm': v, 'want': want, 'ok': bool(v > 0) == (want == 'meet')}); print('OK ' if T[-1]['ok'] else 'BAD', f'{v:+.2f}', want, what)
t('warning axis raised: horn against upper wheel teeth','horn',0,'left teeth','clear'); t('warning axis lowered: horn against upper wheel teeth','horn',.34,'left teeth','meet')
t('raised: claw against lower wheel nib band','claw',0,'lower wheel barrel top to its teeth','meet'); t('lowered: claw against lower wheel nib band','claw',.34,'lower wheel barrel top to its teeth','meet')
t('raised: lever pad against arm pad','lever pad',0,'arm pad','clear'); t('lowered: lever pad against arm pad','lever pad',.34,'arm pad','meet')
t('lowered: lever limb against arm pad','lever limb',.34,'arm pad','clear'); t('lowered: lever pad against arm shank','lever pad',.34,'arm shank','clear')
for d, l, a in ((0,'clear','clear'),(.34,'clear','meet'),(.68,'meet','meet')): t(f'sector down {d} in: shallow row, left wheel','sector shallow',d,'left teeth',l); t(f'sector down {d} in: deep row, right wheel','sector deep',d,'right teeth',a)
t('figure axis raised: drive arm against inner nib','drive arm',0,'inner nib','clear'); t('figure axis lowered: drive arm against inner nib','drive arm',.3,'inner nib','meet')
t('raised: zero stop against outer nib','zero stop finger',0,'right barrel','clear'); t('lowered: zero stop against outer nib','zero stop finger',.3,'right barrel','meet')
json.dump({'pitch_mm': float(np.mean(P)/S), 'parts_px': {k: [float(x) for x in v] for k, v in g.items()}, 'thickness_mm': {k: round(float(v[1]-v[0])/S,2) for k, v in g.items()}, 'checks': T}, open(os.path.join(H,'heights.json'),'w'), indent=1)
