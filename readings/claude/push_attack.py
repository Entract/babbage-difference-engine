"""Try to break push_test.py: wrong parts and wrong directions must fail (t-124)."""
from push_test import *
from shapely.geometry import Polygon
print('\n--- attack'); R = {}
# a. where does the nib first touch, coming from digit 8?
a = 0.; first = None; at9 = None; rows = {}
for w in np.arange(18, -4.01, -.1):
    a = push(rot(nib, w), claw, W, a, +1, 12)
    if first is None and a > 0: first = round(float(w),1)
    if abs(w-9) < .01: at9 = a
    if abs(w-round(w)) < .01: rows[int(round(w))] = round(a,2)
R['first_contact_wheel_deg_before_zero'] = first; R['lever_already_pushed_at_digit_9'] = at9; print('first contact', first, 'lever at digit 9:', at9, 'final', a, rows)
g = [rot(nib, 9).intersection(rot(claw, v, W)).area for v in (0,.5,1,2,3,4,4.8)]; print('overlap at digit 9 by lever angle', [round(x,2) for x in g])
# b. wrong way round: clockwise wheel must jam on the claw (the design error Swade describes)
a = 0.; jam = None
for w in np.arange(0, 12, .1):
    a = push(rot(nib, w), claw, W, a, +1, 12)
    if a is None or a > 6: jam = round(float(w),1); break
R['clockwise_wheel'] = {'stops_or_overpushes_at': jam, 'lever': a}; print('clockwise wheel', R['clockwise_wheel'])
# c. gap modelled as the part: the space between two arms, given the same treatment
bar = P['arm_bar']; b2 = rot(bar, 22.5, C); gap = unary_union([bar, b2]).convex_hull.difference(bar).difference(b2); gap = gap.difference(Point(*C).buffer(16.2))
def sweep2(g, a0):
    a = a0
    for t in np.arange(0, -360, -1.):
        a = push(rot(g, t, C), pad, W, a, +1, 25)
        if a is None: return None
    return round(a,2)
R['old_mistake_gap_as_arm'] = {'unwarned': sweep2(gap,0.), 'warned': sweep2(gap,V['warned'])}; print('gap as arm: lever ends', R['old_mistake_gap_as_arm'])
# d. sensitivity to the drawing's own error: move the lever pivot, repeat the chain
def chain(dx, dy, dc=(0,0)):
    mv = lambda g: affinity.translate(g, dx, dy); w0 = W+[dx,dy]; a = 0.
    for w in np.arange(9, -4.01, -.25):
        a = push(rot(nib, w), mv(claw), w0, a, +1, 12)
        if a is None: return 'jam at warning'
    warn = a; a = V['warned']; c0 = C+np.array(dc); bl = affinity.translate(blk, *dc)
    for t in np.arange(0, -360, -1.):
        a = push(rot(bl, t, c0), mv(pad), w0, a, +1, 25)
        if a is None: return 'jam at arm'
    w = 0.
    for v in np.arange(V['warned'], a+.01, .2):
        w = push(rot(mv(horns), v, w0), teeth, (0,0), w, -1, 6, .02)
        if w is None: return f'jam at horn, lever {v:.1f}'
    return round(warn,2), round(a,2), round(-w,2)
R['shift_mm'] = {f'{dx:+.1f},{dy:+.1f}': chain(dx,dy) for dx,dy in ((0,0),(.3,0),(-.3,0),(0,.3),(0,-.3))}
for k, v in R['shift_mm'].items(): print('lever shifted', k, 'mm ->', v)
json.dump(R, open(os.path.join(H,'push-attack.json'),'w'), indent=1, default=float)
