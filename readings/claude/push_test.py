"""Plan-view push test from the traced outlines (t-124). Nothing is keyed: each driven part moves only as far as contact forces it.
Angles: + = clockwise on the sheet. Millimetres, y down, origin at the wheel axis."""
import json, os, numpy as np
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from shapely import affinity
H = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(os.path.join(H,'outlines.json'))); S = d['px_per_mm']; O = np.array(d['wheel_axis'])
P = {k: Polygon((np.array(v['px'])-O)/S).buffer(0) for k, v in d['parts'].items()}
W, C = [(np.array(d[k])-O)/S for k in ('warning_axis','carry_axis')]
# DE2_READER=codex swaps in the other reader's outlines and axis centres; outputs then get a -codex suffix
READER = os.environ.get('DE2_READER','claude'); SFX = '' if READER == 'claude' else '-'+READER
if READER == 'codex':
    CX = json.load(open(os.path.join(H,'..','codex','outlines.json')))['parts']
    O = np.array([2723.60, 6060.80]); W, C = (np.array(CX['W_boss']['center_px'])-O)/S, (np.array(CX['C_shaft']['center_px'])-O)/S
    cxp = lambda k: Polygon((np.array(CX[k]['px'])-O)/S).buffer(0)
    P = {a: cxp(b) for a, b in dict(lever_long_limb='lever_limb', lever_pad='lever_pad', lever_detent_neck='lever_head', lever_detent_head='lever_head', lever_stem='horn_stem', lever_horns='horns_bridge', lever_claw='warning_claw', arm_bar='carry_bar', arm_block='carry_block', outer_nib='figure_outer_nib', inner_nib='figure_inner_nib').items()}
rot = lambda g, a, c=(0,0): affinity.rotate(g, a, origin=tuple(c))      # y down: positive = clockwise on the sheet
half = sorted((float(r)/S, np.mean(h[0])) for r, h in d['tooth_half_angle_deg'].items()); half = [(551.5/S, half[0][1])]+half+[(613.8/S, 1.35)]
xy = lambda r, a: (r*np.cos(np.radians(a)), r*np.sin(np.radians(a)))
tooth = lambda a: Polygon([xy(r,a-h) for r,h in half]+[xy(r,a+h) for r,h in half[::-1]])
if READER == 'codex': tooth = lambda a: rot(cxp('figure_tooth'), a-92)      # drawn tooth sits at 92 deg
teeth = unary_union([Point(0,0).buffer(551.5/S,128)]+[tooth(2+9*k) for k in range(40)])
nib = unary_union([Point(0,0).buffer(496/S,128)]+[rot(P['outer_nib'], 90*k) for k in range(4)])
horns, claw, pad = P['lever_horns'], P['lever_claw'], P['lever_pad']
V = {'unwarned':0., 'warned':4.79, 'carried':16.77}; TOL = .02   # mm2 of overlap ignored
def push(fixed, part, centre, a, sign, limit, step=.05):
    n = 0
    while fixed.intersection(rot(part, a, centre)).area > TOL:
        a += sign*step; n += 1
        if n*step > limit: return None
    return a
log = {}
# 1. warning: lower wheel turns anticlockwise from 9 to 0; the nib may push the claw
a = 0.; tr = []
for w in np.arange(9, -4.01, -.1):
    a = push(rot(nib, w), claw, W, a, +1, 12); tr.append((round(float(w),1), a))
    if a is None: break
log['lever_after_warning'] = a; log['warning_starts_at_wheel_deg'] = next((w for w, x in tr if x is None or x > 0), None)
print('1 warning: lever pushed to', a, 'drawn notch', V['warned'], 'contact starts wheel deg', log['warning_starts_at_wheel_deg'], 'ends', next((w for w,x in tr if x == a), None))
print('  9 to 0 wheel passes without a nib near (0->1..8): no push', all(rot(nib, w).intersection(claw).area <= TOL for w in np.arange(-1,-80,-.5)))
# 2. upper wheel at 0 when the lever drops: do the horns enter cleanly?
for n, v in V.items(): print('2 horns drop into upper wheel,', n, 'overlap mm2', round(teeth.intersection(rot(horns, v, W)).area,3))
free = lambda v: [round(float(x),2) for x in (lambda ok: (ok.min(), ok.max()))(np.array([w for w in np.arange(-4.5,4.51,.05) if rot(teeth,w).intersection(rot(horns,v,W)).area <= TOL] or [np.nan]))]
for n, v in V.items(): print('  play of upper wheel with horns at', n, free(v))
# 3. arm: carry axis turns anticlockwise; block pushes the pad
blk = P['arm_block']; 
def sweep(a0):
    a, hit = a0, None
    for t in np.arange(0, -360, -.5):
        b = rot(blk, t, C)
        if hit is None and b.intersection(rot(pad, a, W)).area > TOL: hit = t
        a = push(b, pad, W, a, +1, 25)
        if a is None: return None, hit
    return a, hit
a_un, h = sweep(0.); print('3 arm sweep, unwarned lever ends at', a_un, 'touched', h)
a_w, h = sweep(V['warned']); print('  arm sweep, warned lever ends at', a_w, 'drawn notch', V['carried'])
# 4. horn pushes upper wheel anticlockwise while the lever goes warned -> carried
w = 0.; ok = True
for v in np.arange(V['warned'], V['carried']+.01, .1):
    w2 = push(rot(horns, v, W), teeth, (0,0), w, -1, 6, .02)
    if w2 is None: ok = False; print('  jam at lever', v); break
    w = w2
print('4 upper wheel moved', None if not ok else round(-w,2), 'deg anticlockwise; one tooth = 9')
log.update(unwarned_after_arm=a_un, warned_after_arm=a_w, upper_wheel_deg=-w if ok else None)
json.dump(log, open(os.path.join(H,f'push-test{SFX}.json'),'w'), indent=1, default=float)
