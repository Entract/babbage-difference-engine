"""Control: adding 1 to 03 must not carry (t-125)."""
from latch_test import *
V_, D_ = curve(); v = settle(0., V_, D_)
for w in np.arange(-27, -36.01, -.1): v = push(rot(nib,w), claw, W, v, +1, 12)          # lower wheel 3 -> 4
a = v
for t in np.arange(0,-360,-.5): a = push(rot(blk,t,C), pad, W, a, +1, 25)
up = push(rot(horns,a,W), teeth, (0,0), 0., -1, 12, .02)
tip = Q['reset_stop'].intersection(box(-1e3,-1e3,1e3,(4952-O[1])/S)); hit = rot(limb,17+a,W).intersection(tip).area
print('RESULT no carry: lever after adding', v, 'after full arm turn', a, 'upper wheel moved', abs(up), 'touches reset stop', hit > .02)
