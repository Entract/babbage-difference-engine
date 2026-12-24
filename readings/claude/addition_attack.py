"""Sabotage: each change must make additions fail."""
from addition_test import *
import addition_test as T
if __name__ == '__main__':
    J = json.load(open(os.path.join(H,'addition-test.json')))['runs']
    def score(f, reverse=False):
        n = jam = 0
        for b, r in J.items():
            for a in range(10):
                tr = [-x for x in r['trace']] if reverse else r['trace']; v = f(a, tr); jam += v is None
                n += v is not None and (v > 3) == (a+int(b) >= 10)
        return n, jam
    print('=== attack')
    print(' control, claw as traced: right', score(T.lever))
    r = json.load(open(os.path.join(H,'push-force.json')))['warning_wrong_way']; print(' layout as Babbage drew it (receiver turns clockwise from 0), contact-direction check:', r)
    save = T.claw; T.claw = affinity.translate(save, 0, -8); print(' claw removed from reach: right', score(T.lever)); T.claw = save
    T.nib = Point(0,0).buffer(496/S,128); print(' wheel without outer nibs: right', score(T.lever))
