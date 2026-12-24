"""Claude's reading of the timing (t-126). Degrees of the main shaft; one turn = one full cycle.
Source: museum diagram 337 X 21 (Swade p. 221), checked against Babbage's F/385/1 (50 units, 7.2 deg each).
Our pair: receiving column = EVEN (hand as drawn), giving column and sector = ODD (mirrored). They add in the first half-cycle;
the second half resets our levers and brings the restoring arm home. mm down = negative. Each row: start, end, value reached."""
IN = 25.4
T = {
 'sz':  [(-3,5,-.68*IN),(68,75,-.34*IN),(176,183,0.)],                 # odd sector axis
 'gz':  [(-3,5,-.30*IN),(68,75,0.)],                                    # odd figure wheel axis
 'arm': [(6,66,-81.),(114,174,0.)],                                     # odd figure wheel axis turns: give off (cam 19), return (cam 20)
 'T':   [(114,174,-83.75),(186,246,0.)],                                # odd restoring arms: restore (cam 17), return (cam 18)
 'dz':  [(67,75,-.34*IN),(177,185,0.)],                                 # even warning axis
 'a':   [(294,322,17.),(326,354,0.)],                                   # even warning axis turns: reset detents (cam 24), return (cam 23)
 'c':   [(74,178,-720.),(254,358,-1440.)],                              # carry axis: two turns to carry, two more idling (Swade p. 42)
 'even':[(2,6,1.),(67,71,0.),(74,78,1.),(175,179,0.),(182,186,1.),(247,251,0.),(289,293,1.),(355,359,0.)],   # lock: 1 = out, 0 = in
 'odd': [(3,7,1.),(66,70,0.),(110,114,1.),(174,178,0.),(183,187,1.),(246,250,0.),(255,259,1.),(354,358,0.)]}
# Babbage's own units for the same movements (first half-cycle), F/385/1: unit n covers 7.2(n-1) to 7.2n
BABBAGE = {'sz drop':(1,1),'gz drop':(1,1),'arm give off':(2,10),'sz rise .34':(11,11),'gz rise':(11,11),'dz drop':(11,11),'c carry':(11,25),
           'T restore':(17,25),'arm return':(17,25),'a turn':(42,45),'a return':(46,49),'dz rise':(26,26),'sz rise to 0':(26,26)}
MUSEUM = {'sz drop':(-3,5),'gz drop':(-3,5),'arm give off':(6,66),'sz rise .34':(68,75),'gz rise':(68,75),'dz drop':(67,75),'c carry':(74,178),
          'T restore':(114,174),'arm return':(114,174),'a turn':(294,322),'a return':(326,354),'dz rise':(177,185),'sz rise to 0':(176,183)}
def value(k, th, tab=T):
    """position of shaft k at crank angle th (any number of turns)"""
    n, r = divmod(th+3, 360); r -= 3; last = tab[k][-1][2]; v = last if k != 'c' else 0.
    if k == 'c': last = 0.
    for a, b, to in tab[k]:
        if r >= b: v = to
        elif r > a: return v+(to-v)*(r-a)/(b-a)
        else: break
    return v
if __name__ == '__main__':
    print(f"{'movement':14}{'Babbage deg':>14}{'museum deg':>14}")
    for k in BABBAGE: u = BABBAGE[k]; m = MUSEUM[k]; print(f"{k:14}{7.2*(u[0]-1):7.1f}-{7.2*u[1]:5.1f} {m[0]:7}-{m[1]:4}  start {m[0]-7.2*(u[0]-1):+.1f} end {m[1]-7.2*u[1]:+.1f}")
