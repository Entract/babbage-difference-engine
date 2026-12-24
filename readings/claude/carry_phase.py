"""How far must the carry arms start behind their drawn position for the published timing to work?
337 X 21 shows levers and wheels starting to move at 81 deg of crank: that fixes the angle."""
from crank import *
def one(late):
    try: o, F, g = run(199,1,late=float(late)); return late, o[0], {k: round(x,2) for k, x in g.items()}
    except Jam as e: return late, str(e), {}
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    print('=== phase')
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one, (0,5,10,20,30,34,36,38,40,60)): print(' arms start', r[0], 'deg later:', r[1], r[2])
