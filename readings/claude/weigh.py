"""What Difference Engine No. 2 would weigh in the shapes of our model: the volume of every closed solid in the GLB, times the density of its metal.
The museum's engine for comparison (Swade, User Manual, 2020, page 139): calculating half with its base 2.6 tonnes, measured; the printer 2.5 tonnes, estimated. Its metals are phosphor bronze, cast iron and steel.
python -X utf8 weigh.py ../../../../../artifacts/de2-clean/difference-engine-no-2.glb"""
import collections, json, re, struct, sys
import numpy as np

DENSITY = {'Brass': 8.8, 'Steel': 7.85, 'Painted iron': 7.2, 'Wood': 1.2, 'Paper': 1.0}      # kg for a litre; ink and painted figures weigh nothing
f = open(sys.argv[1], 'rb').read(); n = struct.unpack('<I', f[12:16])[0]; J = json.loads(f[20:20+n]); B = f[28+n:]
KIND = {5121: 'u1', 5123: 'u2', 5125: 'u4', 5126: 'f4'}; WIDE = {'SCALAR': 1, 'VEC3': 3}

def numbers(i):
    a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); c = WIDE[a['type']]; t = np.dtype('<'+KIND[a['componentType']]); s = v.get('byteStride')
    if s and s != t.itemsize*c: return np.stack([np.frombuffer(B, t, c, o+k*s) for k in range(a['count'])])
    return np.frombuffer(B, t, a['count']*c, o).reshape(-1, c)

def solid(m):
    "volume and metal of each piece of a mesh"
    for p in m['primitives']:
        P = numbers(p['attributes']['POSITION']).astype(float); I = numbers(p['indices']).reshape(-1, 3); a, b, c = P[I[:, 0]], P[I[:, 1]], P[I[:, 2]]
        yield np.einsum('ij,ij->i', a, np.cross(b, c)).sum()/6, re.sub(r' \d+$', '', J['materials'][p['material']]['name']), (P.min(0)+P.max(0))/2

def placed(q):
    if 'matrix' in q: return np.array(q['matrix']).reshape(4, 4).T
    x, y, z, w = q.get('rotation', [0, 0, 0, 1]); M = np.eye(4)
    M[:3, :3] = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])*np.array(q.get('scale', [1, 1, 1])); M[:3, 3] = q.get('translation', [0, 0, 0]); return M

S = [list(solid(m)) for m in J['meshes']]; metal, side, names = collections.Counter(), collections.Counter(), collections.defaultdict(lambda: [0, 0.])
def walk(i, M):
    q = J['nodes'][i]; M = M@placed(q)
    if 'mesh' in q:
        size = abs(np.linalg.det(M[:3, :3]))                  # every other column is a mirror image, so the sign says nothing
        for v, kind, mid in S[q['mesh']]:
            kg = v*size*1000*next((d for k, d in DENSITY.items() if kind.startswith(k)), 0); metal[kind] += kg; side['printer' if (M@[*mid, 1])[0] < -.98 else 'calculating half'] += kg; r = names[re.sub(r'\d+', '#', q.get('name', ''))]; r[0] += 1; r[1] += kg
    for c in q.get('children', []): walk(c, M)
for r in J['scenes'][J.get('scene', 0)]['nodes']: walk(r, np.eye(4))
print(f'{sum(metal.values()):.0f} kg:', ', '.join(f'{k} {v:.0f}' for k, v in side.items()), '|', ', '.join(f'{k} {v:.0f}' for k, v in metal.most_common() if v > 1))
for k, (c, kg) in sorted(names.items(), key=lambda q: -q[1][1])[:12]: print(f'{kg:7.0f} kg  {c:4d} x {k}')
