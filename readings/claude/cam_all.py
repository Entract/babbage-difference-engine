"""All the traced cams at once (t-127). No invented delays: A/170 cams turn the shafts, A/169 cams work the locks and drop the levers.
Borrowed by a half turn: cams 17-20 from the even ones; the even locks from the odd ones (A/169 draws only the odd). A/168 lifts and drops the odd sectors directly, and the figure axis by the even pair, half a turn round. The carry shaft turns as A/165's gears make it; its starting angle (74) is the museum's, because A/165 has no crank mark."""
import copy, json, os, sys, numpy as np, timing, cam_shafts as cs, carry_drive
F = os.path.join(os.path.dirname(os.path.abspath(__file__)),'lock-motion'+('-codex' if 'codex' in cs.cd.SRC else '')+'.json')
def grid(k, z, off=0.):
    k = (np.array(k)+off)%360; o = np.argsort(k); return np.interp(cs.GRID%360,k[o],np.array(z)[o],period=360)
L_ = os.path.join(os.path.dirname(F),os.path.basename(F).replace('lock-','lift-'))
def tab(rest=0., off_locks=0., even_off=180., file=F, lifts=True, sweep=81., carry=74.):
    m = json.load(open(file)); t = cs.tab(use=('T','arm','a'),late1=0.,late2=0.,rest=rest,drop=0.)
    q = lambda z: np.where(z < .06,0.,np.where(z > .94,1.,z))            # the rests are uneven by up to 5% of the stroke: line thickness
    t['odd'] = cs.table(q(1-grid(*m['odd_lock_in'],off_locks))); t['even'] = cs.table(q(1-grid(*m['odd_lock_in'],even_off+off_locks))); t['dz'] = cs.table(-.34*25.4*q(grid(*m['lever_down'])))
    if sweep:      # Swade p. 161: the wheel arm sweeps 81 deg and the restoring arm 84. My gear and link readings give 83.2 and 85.7, both about 2% long
        for k, want, home in (('arm',sweep,rest),('T',sweep+3,-83.75)):
            v = np.array([x[2] for x in t[k]]); lo, hi = np.percentile(v,[5,95]) if k == 'arm' else (v.min(),v.max()); f = want/(hi-lo); t[k] = [(a,b,(x-hi)*f+rest) if k == 'arm' else (a,b,(x-lo)*f+home) for a, b, x in t[k]]
    if lifts:
        w = json.load(open(L_)); a = grid(*w['odd_sector_down']); a = np.where(abs(a-.5) < .04,.5,a); t['sz'] = cs.table(-.68*25.4*q(a)); t['gz'] = cs.table(-.3*25.4*q(grid(*w['even_figure_down'],180.)))
    t['c'] = carry_drive.rows(carry)
    return t
