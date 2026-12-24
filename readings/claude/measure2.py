"""Axis centres, teeth and carry arm edges (t-123). Run after measure.py, which holds the helpers."""
import json, os, numpy as np
from measure import *
S = 11.592
o = {'px_per_mm': S}
def seek(c, r, span=24):
    b = None
    for dx in range(-span, span+1, 4):
        for dy in range(-span, span+1, 4):
            v = np.median(polar((c[0]+dx, c[1]+dy), np.arange(r-3, r+4, 1.), 360).min(0))
            if b is None or v < b[0]: b = (v, c[0]+dx, c[1]+dy)
    return b[1:]
def near_circle(c, r, span=24, w=10):
    return fit_circle(seek(c, r, span), r, w)
o['carry_collar'] = near_circle((3091,4309), 187); o['carry_shaft'] = near_circle((3091,4309), 134)
o['left_wheel_ring'] = near_circle((2724,6060), 197)
o['right_wheel_ring'] = near_circle((4774,6062), 197, 48)
o['sector_ring'] = near_circle((3752,6630), 198)
o['warning_ring'] = near_circle((2724,5030), 188)
L = np.array(o['left_wheel_ring'][0][:2]); R = np.array(o['right_wheel_ring'][0][:2]); C = np.array(o['carry_collar'][0][:2]); W = np.array(o['warning_ring'][0][:2]); Z = np.array(o['sector_ring'][0][:2])
d = lambda a, b: round(float(np.hypot(*(a-b))/S), 2)
o['mm'] = {'wheel_to_wheel': d(L,R), 'left_wheel_to_sector': d(L,Z), 'right_wheel_to_sector': d(R,Z), 'left_wheel_to_warning_axis': d(L,W), 'warning_to_carry_axis': d(W,C)}
# carry arm edges: dark line crossings on circles between collar and lozenges
def lines(c, r, n=14400, half=3):
    P = polar(c, np.arange(r-half, r+half+1, 1.), n).mean(0); w = int(n*18/(2*np.pi*r)); 
    bg = np.median(np.stack([np.roll(P, s) for s in np.linspace(-w, w, 15).astype(int)]), 0); D = bg-P
    out = []
    for i in np.where(D > 14)[0]:
        if D[i] == D[np.arange(i-20, i+21) % n].max() and (not out or i-out[-1] > 20): out.append(i)
    return np.array(out)*360/n
o['arm_edges'] = {str(r): [round(float(a), 2) for a in lines(C, r)] for r in (300, 340, 380, 420)}
# teeth: fraction of flank crossings
for nm, c in (('left', L), ('right', R)):
    o['tooth_crossings_'+nm] = {str(r): len(lines(c, r)) for r in range(560, 625, 8)}
    P = polar(c, np.arange(530, 640, 1.), 14400); best = {}
    prof = np.array([abs(np.fft.rfft(p-p.mean())) for p in P]); k = prof[:, 20:60].argmax(1)+20
    o['tooth_harmonic_'+nm] = {str(int(530+i)): int(k[i]) for i in range(0, 110, 10)}
    prof_d = np.median(P, 1); 
    lowest = np.sort(P, 1)[:, :1440].mean(1); o['dark_by_radius_'+nm] = {str(530+i): round(float(lowest[i])) for i in range(0, 110, 4)}
json.dump(o, open(os.path.join(H, 'measurements.json'), 'w'), indent=1); print(json.dumps(o))
