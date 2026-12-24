"""Settle the points where the two readings leave a question. Run with DE2_READER=codex for the other outlines."""
from latch_test import *
import latch_test as LT
print('=== checks', READER)
for w in (9.,8.97,8.87,0.): print(f' nib to claw at lower wheel {w}: {rot(nib,w).distance(claw):.3f} mm', '(overlap %.4f mm2)'%rot(nib,w).intersection(claw).area)
det = unary_union([Q['detent_upper'],Q['detent_lower']])
print(' tail may rock back before touching the case:', next((round(float(-a),1) for a in np.arange(0,-15,-.1) if rot(Q['detent_lower'],a,PV).intersection(Q['spring_case']).area>.05),None), 'deg; the notch crests need about 3.8')
lim = lambda: max((round(float(w),2) for w in np.arange(0,4.5,.05) if lock_in(w) is not None), default=None)
r0 = lim(); sq = unary_union([Polygon([xy(540/S,a-2.28),xy(613.8/S,a-2.28),xy(613.8/S,a+2.28),xy(540/S,a+2.28)]) for k in range(40) for a in [2+9*k] if abs((a-LT._a+180)%360-180)<24]+[Point(0,0).buffer(551.5/S,64).intersection(rot(box(20,-20,60,20),LT._a))])
LT.NEAR = sq; print(' lock recovers a wheel up to', r0, 'deg with the drawn rounded teeth;', lim(), 'deg if the teeth had square corners')
