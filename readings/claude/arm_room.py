"""Room for the drive arm at rest: at which angles does it clear the giving wheel at every digit 0 to 9? And where does each digit's push end?"""
from pair import *
A = np.arange(-6,12.01,.1); ok = np.array([[g_inner_o.intersection(rot(g_arm,a)).area <= TOL for a in A] for g_inner_o in [rot(g_inner,9.*d) for d in range(10)]])
for d in range(10): f = A[ok[d]]; print('digit', d, 'arm free from %.1f to %.1f' % (f.min(),f.max()) if len(f) else 'never free', '' if len(f) < 2 or np.allclose(np.diff(f),.1) else 'with gaps')
f = A[ok.all(0)]; print('=== clear of every digit:', (round(float(f.min()),1),round(float(f.max()),1)) if len(f) else 'nowhere')
b = A[~ok[0]]; print('with the wheel at 0 the arm is blocked at', [round(float(x),1) for x in b])
f = A[ok.all(0) & (A < (b[b>0].min() if (b>0).any() else 99))]; print('=== resting room that clears every digit: %.1f to %.1f' % (f.min(),f.max()))
g = 9.
for t in np.arange(-60,-84.01,-.25):
    g = pushp(rot(g_arm,float(t)),g_inner,g,-1)
    if t in (-80,-81,-81.5,-82,-83,-84): print('\narm at',t,'wheel at',round(g,2),end='')
print()
