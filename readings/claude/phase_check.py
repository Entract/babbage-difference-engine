from pair import *
print('=== phase')
base=[(180-TH,A_SR,g_teeth,RC,'giver'),(TH,A_SL,teeth,(0,0),'receiver')]
for da,sa,g,c,n in base:
    o=[(at(near(g,da),c).intersection(at(near(rot(s_all,e),sa,16),SC)).area,round(float(e),2)) for e in np.arange(-3,3.01,.05)]; f=[e for v,e in o if v<=.03]; print(n,'least',min(o),'free',(f[0],f[-1]) if f else None)
print('arm vs inner nib at home',rot(g_arm,0).intersection(g_inner).area,'gap',rot(g_arm,0).distance(g_inner))
arms=[t for t in np.arange(0,-95,-.5) if rot(g_arm,t).intersection(g_inner).area>TOL]; print('arm first touches next zero-position nib at',arms[:1])
z=[w for w in np.arange(4,-6,-.05) if rot(g_nib,w).intersection(g_stop).area>TOL]; print('zero stop halts giving wheel at',z[:1])
print('stop body/key overlap with sector at home',s_stop.intersection(s_all).area,s_key.intersection(s_all).area)
z=[w for w in np.arange(3,-4,-.05) if rot(s_all,w).intersection(s_stop).area>.05]; print('sector stop halts sector at',z[:1])
z=[t for t in np.arange(0,-100,-.25) if rot(s_T,t).intersection(s_lug).area>TOL]; print('restoring arm reaches home lug at',z[:1])
print('T vs lug when sector gives 9:',[t for t in np.arange(0,82,3.) if s_T.intersection(rot(s_lug,t)).area>TOL])
