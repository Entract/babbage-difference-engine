"""Does Babbage's own follower 6H (A/159) run on cams 11A/12A, which we took from 9A/10A turned half round? And 6T on 13A/14A? Same for shape: how far are their working ends from our turned copies?"""
from cam_stack import *
def real(lo, a1, a2, pv, roller=None):
    c = piv(pv); f = {lo: arm(O,a1,OB,16.1,c), lo+1: arm(O,a2,OB,16.1,c)}; return dict(pair=(lo,lo+1),pivot=c,work=f,roller=roller and (lo+1,Point(*piv(roller)).buffer(174.66/PX,64)))
def near(g): p = dense(g); i = np.hypot(*p.T).argmin(); return p[i]
for lo, q in ((11,('6H1','6H2','6E','9E')),(13,('6T1','6T2','6D'))):
    old, new = F[lo], real(lo,*q); print(lo,'pivot',old['pivot'].round(2),new['pivot'].round(2))
    for k in (lo,lo+1):
        a = old['roller'][1] if old['roller'] and old['roller'][0] == k else old['work'][k]; b = new['roller'][1] if new['roller'] and new['roller'][0] == k else new['work'][k]; print('  cam',k,'nearest point to the cam shaft: copy',near(a).round(1),'his',near(b).round(1),'apart %.1f mm'%np.hypot(*(near(a)-near(b))),'radius %.1f %.1f'%(np.hypot(*near(a)),np.hypot(*near(b))))
    th = old['th']; F[lo] = new; solve(lo); t = F[lo]['th']; print('  swing copy %.2f his %.2f'%(np.ptp(th),np.ptp(t)),'squeeze %.2f'%F[lo]['play'].min(),'slack %.2f'%np.percentile(F[lo]['play'],95)); print('  copy',moves(th)); print('  his ',moves(t))
