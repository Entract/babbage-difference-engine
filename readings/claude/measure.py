"""t-123: Claude's independent measurements from the raw A/171 scan. Uses no earlier derived data."""
import json, os, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
H = os.path.dirname(os.path.abspath(__file__))
im = np.asarray(Image.open(os.path.join(H, '../../drawings/a171-addition-carriage-driving-axes.jpg')).convert('L')).astype(float)

def samp(x, y):
    x0 = np.floor(x).astype(int); y0 = np.floor(y).astype(int); fx = x-x0; fy = y-y0
    return (im[y0,x0]*(1-fx)*(1-fy)+im[y0,x0+1]*fx*(1-fy)+im[y0+1,x0]*(1-fx)*fy+im[y0+1,x0+1]*fx*fy)

def polar(c, r, n=7200):
    t = np.linspace(0, 2*np.pi, n, endpoint=False)
    R, T = np.meshgrid(r, t, indexing='ij')
    return samp(c[0]+R*np.cos(T), c[1]+R*np.sin(T))

def fit_circle(c, r0, w=14):
    """darkest point on each ray within r0+-w, robust least squares circle"""
    c = np.array(c, float)
    for _ in range(5):
        r = np.arange(r0-w, r0+w, .25); P = polar(c, r, 720); t = np.arange(720)*np.pi/360
        i = P.argmin(0); depth = np.median(P, 0)-P.min(0); ok = depth > 12
        x = c[0]+r[i]*np.cos(t); y = c[1]+r[i]*np.sin(t)
        for _ in range(6):
            A = np.c_[2*x[ok], 2*y[ok], np.ones(ok.sum())]; b = x[ok]**2+y[ok]**2
            s = np.linalg.lstsq(A, b, rcond=None)[0]; rr = np.sqrt(s[2]+s[0]**2+s[1]**2)
            res = np.hypot(x-s[0], y-s[1])-rr; sd = max(1.4826*np.median(abs(res[ok])), .5); ok = (depth > 12) & (abs(res) < 3*sd)
        c = s[:2]; r0 = rr
    return [round(float(v), 2) for v in (*c, rr)], round(float(res[ok].std()), 2), int(ok.sum())

def circles(c, lo, hi):
    P = polar(c, np.arange(lo, hi, 1.), 1440); p = np.median(P, 1); bg = np.array([np.median(p[max(0,i-15):i+16]) for i in range(len(p))])
    d = bg-p; return [(int(lo+i), round(float(d[i]),1)) for i in range(2, len(d)-2) if d[i] == d[i-2:i+3].max() and d[i] > 8]

if __name__ == '__main__':
    out = {}
    # ruler: tick frequency along the mm edge
    best = None
    for y in range(255, 420, 5):
        row = im[y-2:y+3, 4100:7400].mean(0); row = row-np.convolve(row, np.ones(41)/41, 'same'); row = row[50:-50]
        f = np.fft.rfftfreq(1 << 18); S = abs(np.fft.rfft(row*np.hanning(len(row)), 1 << 18)); k = (f > 1/13) & (f < 1/10)
        q = S[k].max()/np.median(S[k]); 
        if best is None or q > best[0]: best = (q, y, 1/f[k][S[k].argmax()])
    out['ruler_px_per_mm'] = {'value': best[2], 'row': best[1], 'contrast': best[0]}
    for name, c in {'carry_axis': (3091, 4309), 'warning_axis': (2724, 5030), 'figure_wheel_left': (2724, 6060), 'figure_wheel_right': (4774, 6062), 'sector': (3752, 6630)}.items():
        print(name, 'candidate circles', circles(c, 60, 420))
    print(json.dumps(out, indent=1))
