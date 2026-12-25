"""White cotton gloves, as a watchmaker wears them, for whoever walks round the engine in a headset.

  blender --background --factory-startup --python gloves.py -- RIGHT.glb OUT [--look]      sews the glove: writes OUT/glove.json, glove.bin, glove_normal.png, glove_occlusion.png
  python -X utf8 gloves.py pack OUT WEB/vr                                                 packs it for the page: vr/glove.pack, glove.webp

The recipe comes from an earlier project of the owner's. Here the gloves are sewn onto the hand of the WebXR Input Profiles
(generic-hand/right.glb, MIT licence, Copyright (c) 2019 Amazon), which has the twenty-five joints that a headset reports, in the frame in
which it reports a controller. The page mirrors the right glove for the left hand.

  the glove     the hand made fuller, as cloth sits over it, smoothed so that knuckles and nails do not show through, with a little slack at the
                fingertips; it ends at the wrist, gathered by an elastic, with a short hem turned in
  the detail    a much finer copy with sunken seams down the sides of every finger, round each tip and round the thumb, three lines on the back,
                the small gathers of the elastic, creases at the knuckles and soft slack over the back of the hand; baked onto the light glove
  the cloth     its stitches are drawn by the page
"""
import json, math, os, struct, sys
CM = 0.01
FINGERS = {"thumb": ["metacarpal", "phalanx-proximal", "phalanx-distal", "tip"], **{f + "-finger": ["phalanx-proximal", "phalanx-intermediate", "phalanx-distal", "tip"] for f in ("index", "middle", "ring", "pinky")}}
FULLER = 0.24 * CM          # how much fuller than the hand the glove is
SLACK = 0.30 * CM           # how much longer at the fingertips
CUT = float(os.environ.get("CUT", 1.2)) * CM      # the glove ends this far back from where the hand model ends
HEM = [(0.10, 1.0, 0.025, 1), (0.25, 1.015, 0.02, 1), (0.38, 1.03, 0.01, 1), (0.45, 1.025, 0.0, 1), (0.48, 1.005, 0.0, 0), (0.45, 0.985, 0.0, -1), (0.30, 0.975, 0.0, -1), (0.0, 0.96, 0.0, -1)]      # along the arm from the end (cm): how wide (a share of the wrist), how deep its small gathers are (cm), and which way the cloth faces
ELASTIC = (-1.15, -0.05)    # where the elastic gathers the glove in, along the arm from the end (cm)
MAP, DETAIL = 2048, 2
CLOTH, LINING, DEEP = 1.0, 0.86, 0.16       # how light each is, before the baked shading
PLAIN = 0.97                # the inside takes no detail: all of it is laid on one small square in the corner of the picture


def read_glb(path):
    import numpy as np
    b = open(path, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); body = b[28 + n:]
    def acc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; kind = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}[a["componentType"]]; w = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]
        return np.frombuffer(body, kind, a["count"] * w, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(a["count"], w)
    q = j["meshes"][0]["primitives"][0]; at = q["attributes"]; skin = j["skins"][0]; names = [j["nodes"][k]["name"] for k in skin["joints"]]
    bind = np.linalg.inv(acc(skin["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1).astype(float))
    return acc(at["POSITION"]).astype(float), acc(q["indices"]).reshape(-1, 3).astype(int), acc(at["JOINTS_0"]).astype(int), acc(at["WEIGHTS_0"]).astype(float), names, bind


def sew(hand_file, out, look):
    import bmesh, bpy, numpy as np
    from mathutils import Vector, kdtree, noise
    from mathutils.bvhtree import BVHTree
    P, X, J, WG, names, bind = read_glb(hand_file)
    where = {n: Vector(bind[i][:3, 3]) for i, n in enumerate(names)}
    joint = lambda finger, part: where[f"{finger}-{part}"]
    bpy.ops.wm.read_factory_settings(use_empty=True)

    def smoothstep(a, b, x):
        t = np.clip((x - a) / (b - a), 0.0, 1.0); return t * t * (3.0 - 2.0 * t)

    def pleats(theta, count, seed, wander=0.6):      # folds round a ring, irregular as gathered cloth is
        phase = np.array([noise.noise(Vector((math.cos(t) * 1.3, math.sin(t) * 1.3, seed))) for t in theta]); size = np.array([0.6 + 0.4 * noise.noise(Vector((math.cos(t) * 2.1 + 7.0, math.sin(t) * 2.1, seed + 3.0))) for t in theta])
        wave = np.sin(count * theta + wander * math.tau * phase); return np.where(wave > 0, np.abs(wave) ** 0.7, -(np.abs(wave) ** 1.6)) * size

    # ------------------------------------------------------------ the hand, fuller, smoothed, with slack at the tips
    knuckle, wrist = joint("middle-finger", "phalanx-proximal"), where["wrist"]; along = (knuckle - wrist).normalized()
    curl = Vector(-bind[names.index("middle-finger-phalanx-proximal")][:3, 1]); palm_side = (curl - along * curl.dot(along)).normalized(); back = -palm_side; arm_axis = -along
    bm = bmesh.new(); deform = bm.verts.layers.deform.verify(); vs = [bm.verts.new(p) for p in P]; bm.verts.index_update()
    for v, j, w in zip(vs, J, WG):
        for a, b in zip(j, w):
            if b > 0: v[deform][int(a)] = v[deform].get(int(a), 0.0) + float(b)
    for t in X:
        try: bm.faces.new([vs[i] for i in t])
        except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=2e-5)
    loose = [v for v in bm.verts if not v.link_faces]; bmesh.ops.delete(bm, geom=loose, context="VERTS")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.join_triangles(bm, faces=bm.faces[:], cmp_seam=False, cmp_sharp=False, cmp_uvs=False, cmp_vcols=False, cmp_materials=False, angle_face_threshold=math.radians(50), angle_shape_threshold=math.radians(50)); bm.normal_update()
    print(f"  the hand: {len(bm.verts)} points, {len(bm.faces)} faces, {sum(len(f.verts) == 4 for f in bm.faces)} of them with four corners, {sum(e.is_boundary for e in bm.edges)} open edges")
    bm.verts.ensure_lookup_table()
    if sum((v.co - Vector(P.mean(0))).dot(v.normal) for v in bm.verts) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.normal_update()
    tips = {f: (joint(f, "tip"), (joint(f, "tip") - joint(f, chain[-2])).normalized()) for f, chain in FINGERS.items()}
    for _ in range(5):      # smoothed a little at a time, each time pushed back out by what smoothing took in
        before = [v.co.copy() for v in bm.verts]; bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True); bm.normal_update()
        for v, was in zip(bm.verts, before): v.co += v.normal * max(0.0, (was - v.co).dot(v.normal)) * 0.85
    bm.normal_update()
    for v in bm.verts: v.co += v.normal * FULLER
    bm.normal_update()
    for v in bm.verts:
        for tip, d in tips.values():
            reach = (v.co - tip).length
            if reach < 1.3 * CM and (v.co - tip).dot(d) > -1.2 * CM: k = 1.0 - reach / (1.3 * CM); v.co += d * SLACK * k * k + v.normal * 0.1 * CM * k
    bm.normal_update()
    # cut at the wrist: the cuff goes on from there
    end = max(v.co.dot(arm_axis) for v in bm.verts); cut_at = end - CUT; print(f"  the hand ends {(end - wrist.dot(arm_axis)) / CM:.2f} cm behind the wrist joint, the glove {(cut_at - wrist.dot(arm_axis)) / CM:.2f} cm")
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-7, plane_co=arm_axis * cut_at, plane_no=arm_axis, clear_outer=True); bm.verts.ensure_lookup_table(); bm.verts.index_update()
    boundary = [e for e in bm.edges if e.is_boundary]; loop = [boundary[0].verts[0]]; used = {boundary[0]}
    while True:
        here, nxt = loop[-1], None
        for e in here.link_edges:
            if e.is_boundary and e not in used: used.add(e); nxt = e.other_vert(here); break
        if nxt is None or nxt is loop[0]: break
        loop.append(nxt)
    print(f"  the cut at the wrist is a loop of {len(loop)} of {len(boundary)} edges")
    points, faces, weights, light = [], [], [], []
    def add(p, w, l): points.append(Vector(p)); weights.append(w); light.append(l); return len(points) - 1
    index = {v.index: add(v.co, {int(g): x for g, x in v[deform].items() if x > 0.0}, CLOTH) for v in bm.verts}; faces += [tuple(index[v.index] for v in f.verts) for f in bm.faces]
    def face(f, outward): a, b, c = (points[i] for i in f[:3]); faces.append(tuple(reversed(f)) if (b - a).cross(c - a).dot(outward) < 0 else tuple(f))
    WRIST = names.index("wrist")
    for i, p in enumerate(points):      # the last centimetre moves with the wrist, as the hem does, so the two cannot part
        t = float(smoothstep(cut_at - 1.1 * CM, cut_at - 0.1 * CM, p.dot(arm_axis)))
        if t <= 0.0: continue
        w = {g: x * (1.0 - t) for g, x in weights[i].items()}; w[WRIST] = w.get(WRIST, 0.0) + t; best = sorted(w.items(), key=lambda q: -q[1])[:4]; total = sum(x for _, x in best); weights[i] = {g: x / total for g, x in best}
    # ------------------------------------------------------------ the cuff
    centre = sum((points[index[v.index]] for v in loop), Vector()) / len(loop); centre -= arm_axis * (centre.dot(arm_axis) - cut_at); across = joint("index-finger", "phalanx-proximal") - joint("pinky-finger", "phalanx-proximal"); across = (across - arm_axis * across.dot(arm_axis)).normalized(); depth = arm_axis.cross(across).normalized()
    ang = [math.atan2((points[index[v.index]] - centre).dot(depth), (points[index[v.index]] - centre).dot(across)) for v in loop]; rad = [math.hypot((points[index[v.index]] - centre).dot(depth), (points[index[v.index]] - centre).dot(across)) for v in loop]
    turning = sum(((ang[(k + 1) % len(ang)] - ang[k] + math.pi) % math.tau) - math.pi for k in range(len(ang))); order = list(range(len(loop))) if turning > 0 else list(reversed(range(len(loop)))); steps = len(loop); ring = [points[index[loop[k].index]].copy() for k in order]
    gaps = [(ring[(k + 1) % steps] - ring[k]).length for k in range(steps)]; walked = np.concatenate([[0.0], np.cumsum(gaps)[:-1]]) / sum(gaps); theta = np.array(ang)[order][0] + math.tau * walked; smooth_r = np.array(rad)[order]
    for _ in range(12): smooth_r = (np.roll(smooth_r, 1) + 2.0 * smooth_r + np.roll(smooth_r, -1)) / 4.0
    way = [across * math.cos(t) + depth * math.sin(t) for t in theta]; radial = [w * r for w, r in zip(way, smooth_r)]
    for m in range(steps): p = points[index[loop[order[m]].index]]; q = centre + arm_axis * (p - centre).dot(arm_axis) + radial[m]; p.x, p.y, p.z = q
    start = len(points)
    for p in points:      # the elastic, sewn in a little before the end, gathers the glove in round the wrist; the hem, past it, stands out
        s = (p - centre).dot(arm_axis) / CM; squeeze = float(smoothstep(ELASTIC[0], ELASTIC[0] + 0.4, s) * (1.0 - smoothstep(ELASTIC[1] - 0.3, ELASTIC[1], s)))
        if squeeze > 0.0: q = p - ((p - centre) - arm_axis * (p - centre).dot(arm_axis)) * (0.05 * squeeze); p.x, p.y, p.z = q
    small = pleats(theta, 13, 16.0, 0.5); unrolled = {}; rings = [([index[loop[k].index] for k in order], 1)]
    for s, scale, gather, side in HEM:
        r = []
        for m in range(steps): r.append(add(centre + arm_axis * s * CM + radial[m] * scale + way[m] * (gather * small[m] * CM), {WRIST: 1.0}, CLOTH if side > 0 else LINING)); unrolled[r[-1]] = (float(theta[m]), s)
        rings.append((r, side))
    for (r0, f0), (r1, f1) in zip(rings, rings[1:]):
        for m in range(steps):
            quad = (r0[m], r0[(m + 1) % steps], r1[(m + 1) % steps], r1[m]); mid = sum((points[i] for i in quad), Vector()) / 4; o = mid - centre - arm_axis * (mid - centre).dot(arm_axis); face(quad, -o if f1 < 0 else o)
    last = rings[-1][0]; deep = add(centre - arm_axis * 0.9 * CM, {WRIST: 1.0}, DEEP)      # deep inside, a dark cone where the hand would be
    for m in range(steps): light[last[m]] = DEEP; face((deep, last[(m + 1) % steps], last[m]), arm_axis)
    sewn = [points[i].lerp(points[j], 0.4) for i, j in zip(rings[0][0], rings[1][0])]; sewn += sewn[:1]; palm = math.atan2(palm_side.dot(depth), palm_side.dot(across))
    print(f"  the glove: {len(points)} points, {len(faces)} faces")
    # ------------------------------------------------------------ a mesh with weights and lightness, laid flat in as few pieces as will lie flat
    me = bpy.data.meshes.new("glove"); me.from_pydata(points, [], faces); me.update(); obj = bpy.data.objects.new("glove", me); bpy.context.scene.collection.objects.link(obj)
    for n in names: obj.vertex_groups.new(name=n)
    for i, w in enumerate(weights):
        for g, x in w.items(): obj.vertex_groups[g].add([i], x, "REPLACE")
    tone = me.attributes.new("tone", "FLOAT", "POINT"); tone.data.foreach_set("value", light)
    def only(*o):
        bpy.ops.object.select_all(action="DESELECT"); [q.select_set(True) for q in o]; bpy.context.view_layer.objects.active = o[-1]
    me.uv_layers.new(name="UVMap"); outside = [all(light[v] == CLOTH for v in p.vertices) for p in me.polygons]; on_cuff = [o and all(v >= start for v in p.vertices) for p, o in zip(me.polygons, outside)]
    for p, o, c in zip(me.polygons, outside, on_cuff): p.select = o and not c; p.use_smooth = True
    only(obj); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.smart_project(angle_limit=math.radians(80.0), island_margin=0.010, scale_to_bounds=False); bpy.ops.object.mode_set(mode="OBJECT"); uv = me.uv_layers.active.data; strip = 0.03
    got = np.array([uv[l].uv[:] for p, o, c in zip(me.polygons, outside, on_cuff) if o and not c for l in p.loop_indices]); lo, big = got.min(0), (got.max(0) - got.min(0)).max()
    for p, o, c in zip(me.polygons, outside, on_cuff):
        if c:
            a = [(unrolled[v][0] - palm) % math.tau for v in p.vertices]; h = [unrolled[v][1] for v in p.vertices]
            if max(a) - min(a) > math.pi: a = [q + math.tau if q < math.pi else q for q in a]
        for k, l in enumerate(p.loop_indices):
            if not o: uv[l].uv = ((PLAIN + 1.0) / 2,) * 2
            elif c: uv[l].uv = (0.005 + (PLAIN - 0.01) * a[k] / math.tau, 0.005 + (strip - 0.01) * (h[k] - HEM[0][0]) / 0.36)
            else: u, v = uv[l].uv; uv[l].uv = ((u - lo[0]) / big * (PLAIN - 0.005), strip + (v - lo[1]) / big * (PLAIN - 0.005 - strip))
    def finer(o, levels, name):
        q = o.copy(); q.data = o.data.copy(); q.name = name; bpy.context.scene.collection.objects.link(q); m = q.modifiers.new("Finer", "SUBSURF"); m.levels = m.render_levels = levels; m.uv_smooth = "PRESERVE_BOUNDARIES"; only(q); bpy.ops.object.modifier_apply(modifier="Finer"); return q
    low = finer(obj, 1, "light"); high = finer(low, DETAIL, "detail")
    a3 = a2 = 0.0; lm = low.data; luv = lm.uv_layers.active.data
    for p in lm.polygons:
        i = list(p.loop_indices)
        for k in range(1, len(i) - 1): a, b, c = (lm.vertices[lm.loops[q].vertex_index].co for q in (i[0], i[k], i[k + 1])); d, e, f = (Vector(luv[q].uv) for q in (i[0], i[k], i[k + 1])); a3 += (b - a).cross(c - a).length / 2; a2 += abs((e - d).x * (f - d).y - (e - d).y * (f - d).x) / 2
    unit = math.sqrt(a3 * 1e4 / a2); print(f"  light glove {len(lm.vertices)} points, {len(lm.polygons)} faces, {a3 * 1e4:.0f} cm2, {a2 * 100:.0f} % of the picture used, {unit:.1f} cm to its side; detailed one {len(high.data.vertices)} points")
    # ------------------------------------------------------------ the detail: seams, gathers, creases, slack
    tree = BVHTree.FromPolygons(points, faces)
    def hit(o, d, reach=2.4 * CM): return tree.ray_cast(o, d, reach)[0]
    def frame(a, b): d = (b - a).normalized(); up = (back - d * back.dot(d)).normalized(); return d, up, d.cross(up).normalized()
    paths = []
    for f, chain in FINGERS.items():
        q = [joint(f, c) for c in chain]
        for sign in (-1, 1):
            pts = []
            for s in range(len(q) - 1):
                a, b = q[s], q[s + 1]; first = (0.55 if f == "thumb" else 0.05) if s == 0 else 0.0; end_ = 0.5 if s == len(q) - 2 else 1.0
                for k in range(9): t = first + (end_ - first) * k / 8; d, up, side = frame(a, b); g = hit(a.lerp(b, t), side * sign); pts += [g] if g else []
            paths.append(pts)
        a, b = q[-2], q[-1]; d, up, side = frame(a, b); c = a.lerp(b, 0.5); paths.append([g for k in range(25) if (g := hit(c, (side * math.cos(math.pi * k / 24) + d * math.sin(math.pi * k / 24)).normalized()))])
    a, b = joint("thumb", "phalanx-proximal"), joint("thumb", "phalanx-distal"); d, up, side = frame(a, b); c = a.lerp(b, 0.05); pts = []
    for k in range(49):
        phi = math.tau * k / 48; g = hit(c, (up * math.cos(phi) + side * math.sin(phi)).normalized(), 1.9 * CM)
        if g: pts.append(g)
        elif len(pts) > 2: paths.append(pts); pts = []
    paths.append(pts)
    for f in ("index-finger", "middle-finger", "ring-finger"):      # three lines down the back
        a, b = joint(f, "phalanx-proximal"), joint(f, "metacarpal"); pts = []
        for k in range(14):
            g = hit(a.lerp(b, 0.18 + 0.62 * k / 13) - back * 4.0 * CM, back, 9.0 * CM); far = None
            while g is not None: far = g; g = hit(g + back * 0.02 * CM, back, 8.0 * CM)
            if far is not None: pts.append(far)
        paths.append(pts)
    paths.append(sewn); dense = []
    for pts in paths:
        if len(pts) < 2: continue
        for _ in range(2): pts = [pts[0]] + [(pts[i - 1] + pts[i] * 2 + pts[i + 1]) / 4 for i in range(1, len(pts) - 1)] + [pts[-1]]
        run = 0.0
        for a, b in zip(pts, pts[1:]): seg = (b - a).length; n = max(1, int(seg / (0.02 * CM))); dense += [(a.lerp(b, k / n), run + seg * k / n) for k in range(n)]; run += seg
        dense.append((pts[-1], run))
    hm = high.data; count = len(hm.vertices); co = np.zeros(count * 3); hm.vertices.foreach_get("co", co); co = co.reshape(-1, 3); nrm = np.zeros(count * 3); hm.vertex_normals.foreach_get("vector", nrm); nrm = nrm.reshape(-1, 3); cm = co / CM; lift = np.zeros(count)
    kd = kdtree.KDTree(len(dense)); [kd.insert(p, k) for k, (p, _) in enumerate(dense)]; kd.balance(); found = [kd.find(Vector(p)) for p in co]; dist = np.array([f[2] for f in found]) / CM; run = np.array([dense[f[1]][1] for f in found]) / CM
    lift += -0.045 * np.exp(-(dist / 0.045) ** 2) + 0.03 * (1.0 + 0.22 * np.sin(run * math.tau / 0.34)) * np.exp(-((dist - 0.12) / 0.06) ** 2)
    C, A, S, D = (np.array(q) for q in (centre, arm_axis, across, depth)); rel = co - C; s = rel @ A / CM; th = np.arctan2(rel @ D, rel @ S); band = smoothstep(ELASTIC[0] - 0.05, ELASTIC[0] + 0.3, s) * (1.0 - smoothstep(ELASTIC[1] - 0.3, ELASTIC[1], s))
    wave = np.sin(th * 34 + 1.6 * np.sin(th * 6 + s * 2.0)); lift += band * (0.045 * np.where(wave > 0, np.abs(wave) ** 0.7, -(np.abs(wave) ** 1.6)) + 0.012 * np.sin(th * 64 + 2.0 * np.sin(th * 7 + s * 3.0))); into = smoothstep(-3.2, ELASTIC[0], s) * (1.0 - smoothstep(ELASTIC[0], ELASTIC[0] + 0.3, s)); lift += 0.05 * into * np.sin(th * 18 + 1.4 * np.sin(th * 5.0 + 1.0))
    B = np.array(back); facing = nrm @ B
    for f, chain in FINGERS.items():
        b = [np.array(joint(f, c)) for c in (["metacarpal"] + chain if f != "thumb" else chain)]
        for k in range(1, len(b) - 1):
            d = b[k + 1] - b[k - 1]; d = d / np.linalg.norm(d); t = (co - b[k]) @ d / CM; off = co - b[k] - np.outer((co - b[k]) @ d, d); near = np.exp(-(t / 0.45) ** 2) * (np.linalg.norm(off, axis=1) / CM < 1.4); at = near > 0.01; tt = t.copy()
            if at.any(): tt[at] += 0.08 * np.array([noise.noise(Vector(p * 1.7)) for p in cm[at]])
            lift += 0.028 * np.sin(tt * math.tau / 0.26) * np.exp(-(tt / 0.3) ** 2) * near * np.clip(facing, 0, 1) - 0.05 * np.exp(-(tt / 0.06) ** 2) * near * np.clip(-facing, 0, 1)
    lw = cm @ A; stretched = (cm - np.outer(lw, A)) * 0.5 + np.outer(lw * 0.16, A); lift += (0.075 * np.array([noise.noise(Vector(q)) for q in stretched]) + 0.03 * np.array([noise.noise(Vector(q * 2.1 + 5.0)) for q in stretched])) * np.clip(facing * 0.5 + 0.6, 0, 1) * (1.0 - smoothstep(-2.3, ELASTIC[0], s)) + 0.006 * np.array([noise.noise(Vector(p * 9.0)) for p in cm])
    co = co + nrm * (lift * CM)[:, None]; hm.vertices.foreach_set("co", co.ravel()); hm.update(); print(f"  seams sink {lift.min():.3f} cm at most, folds stand {lift.max():.3f} cm")
    # ------------------------------------------------------------ the light glove in triangles, and the detail baked onto it
    t = bmesh.new(); t.from_mesh(lm); bmesh.ops.triangulate(t, faces=t.faces[:], quad_method="BEAUTY", ngon_method="BEAUTY"); t.to_mesh(lm); t.free(); lm.update()
    bpy.data.objects.remove(obj, do_unlink=True); scene = bpy.context.scene; scene.render.engine = "CYCLES"; scene.cycles.device = "CPU"; scene.cycles.samples = 48; scene.render.threads_mode = "FIXED"; scene.render.threads = int(os.environ.get("THREADS", 6)); images = {}
    m = bpy.data.materials.new("bake"); m.use_nodes = True; node = m.node_tree.nodes.new("ShaderNodeTexImage"); lm.materials.clear(); lm.materials.append(m)
    for kind, name, colour in (("NORMAL", "glove_normal", (0.5, 0.5, 1.0, 1.0)), ("AO", "glove_occlusion", (1.0, 1.0, 1.0, 1.0))):
        im = bpy.data.images.new(name, MAP, MAP, alpha=False); im.colorspace_settings.name = "Non-Color"; im.generated_color = colour; images[name] = im; node.image = im; m.node_tree.nodes.active = node; only(high, low); bpy.ops.object.bake(type=kind, use_selected_to_active=True, cage_extrusion=0.2 * CM, max_ray_distance=0.4 * CM, margin=16, margin_type="EXTEND", use_clear=False, target="IMAGE_TEXTURES")
        px = np.array(im.pixels[:], dtype=np.float32).reshape(MAP, MAP, 4); c = int(MAP * PLAIN) - 2; px[c:, c:] = (0.5, 0.5, 1.0, 1.0) if kind == "NORMAL" else (0.62, 0.62, 0.62, 1.0); im.pixels.foreach_set(px.ravel()); im.filepath_raw = os.path.join(out, name + ".png"); im.file_format = "PNG"; im.save(); print("  baked", kind.lower())
    # ------------------------------------------------------------ written down: corners with place, direction, tangent, place on the picture, four joints
    lm.calc_tangents(uvmap="UVMap"); luv = lm.uv_layers.active.data; tone = lm.attributes["tone"].data; key, rows, tris = {}, [], []
    for p in lm.polygons:
        for l in p.loop_indices:
            q = lm.loops[l]; v = lm.vertices[q.vertex_index]; row = (*v.co, *q.normal, *q.tangent, q.bitangent_sign, *luv[l].uv, tone[q.vertex_index].value); k = (q.vertex_index, *(round(x, 3) for x in row[3:10]), *(round(x, 5) for x in row[10:12]))
            if k not in key: key[k] = len(rows); g = sorted(((e.weight, e.group) for e in v.groups if e.weight > 0), reverse=True)[:4]; s = sum(x for x, _ in g) or 1; rows.append((*row, *(e[1] for e in g), *([0] * (4 - len(g))), *(e[0] / s for e in g), *([0.0] * (4 - len(g)))))
            tris.append(key[k])
    np.array(rows, dtype=np.float32).tofile(os.path.join(out, "glove.bin")); json.dump({"corners": len(rows), "tris": tris, "joints": names, "bind": bind.transpose(0, 2, 1).reshape(-1, 16).round(6).tolist(), "size": round(unit, 2)}, open(os.path.join(out, "glove.json"), "w")); print(f"  written: {len(rows)} corners, {len(tris) // 3} triangles")
    if look:
        cloth = bpy.data.materials.new("cotton"); cloth.use_nodes = True; nt = cloth.node_tree; bs = nt.nodes["Principled BSDF"]; bs.inputs["Roughness"].default_value = 0.9; bs.inputs["Base Color"].default_value = (0.82, 0.80, 0.76, 1); tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = images["glove_normal"]; nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tx.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], bs.inputs["Normal"]); lm.materials.clear(); lm.materials.append(cloth); high.hide_render = True
        world = bpy.data.worlds.new("w"); world.use_nodes = True; world.node_tree.nodes["Background"].inputs[0].default_value = (0.16, 0.16, 0.17, 1); scene.world = world; sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 3; sun.data.angle = 0.5; scene.collection.objects.link(sun); cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); scene.collection.objects.link(cam); scene.camera = cam; cam.data.type = "ORTHO"; cam.data.ortho_scale = 0.27; scene.render.resolution_x, scene.render.resolution_y = 640, 640; scene.cycles.samples = 24; scene.view_settings.view_transform = "Standard"
        for name, d in (("back", back + arm_axis * 0.35), ("palm", palm_side + arm_axis * 0.1), ("thumb", across + back * 0.3), ("cuff", arm_axis + back * 0.5)):
            d = d.normalized(); mid = Vector((points[0] * 0)); mid = sum((v.co for v in lm.vertices), Vector()) / len(lm.vertices); z = d; up = -along if abs(z.dot(along)) < 0.8 else back; x = up.cross(z).normalized(); y = z.cross(x)
            from mathutils import Matrix
            R = Matrix((x, y, z)).transposed().to_4x4(); cam.matrix_world = Matrix.Translation(mid + d * 0.6) @ R; l = (d + x * 0.5 + y * 0.7).normalized(); sun.rotation_euler = l.to_track_quat("Z", "Y").to_euler(); scene.render.filepath = os.path.join(out, f"look_{name}.png"); bpy.ops.render.render(write_still=True)
    print("GLOVE OK")


def pack(folder, web):
    import gzip, numpy as np; from PIL import Image
    H = json.load(open(os.path.join(folder, "glove.json"))); R = np.fromfile(os.path.join(folder, "glove.bin"), dtype=np.float32).reshape(H["corners"], -1); body = b""
    def put(a):
        nonlocal body
        b = a.tobytes(); at = len(body); body += b + b"\0" * (-len(b) % 4); return [at, a.size]
    pos, nor, tan, uv, tone, joint, weight = R[:, :3], R[:, 3:6], R[:, 6:10], R[:, 10:12], R[:, 12], R[:, 13:17], R[:, 17:21]; unit = float(np.abs(pos).max() / 32000); w = np.round(weight * 255); w[:, 0] += 255 - w.sum(1)
    head = {"joints": H["joints"], "bind": H["bind"], "size": H.get("size") or H["tile"] * 2, "unit": unit, "pos": put(np.column_stack([np.round(pos / unit), np.zeros(len(R))]).astype(np.int16)), "nor": put(np.round(np.column_stack([nor, tone * 2 - 1]) * 127).astype(np.int8)), "tan": put(np.round(tan * 127).astype(np.int8)), "joint": put(joint.astype(np.uint8)), "weight": put(w.astype(np.uint8)), "uv": put(np.round(uv.clip(0, 1) * 65535).astype(np.uint16)), "tris": put(np.array(H["tris"], dtype=np.uint16))}
    j = json.dumps(head, separators=(",", ":")).encode(); j += b" " * (-(len(j) + 4) % 4); open(os.path.join(web, "glove.pack"), "wb").write(gzip.compress(struct.pack("<I", len(j)) + j + body, 9, mtime=0))
    n = np.asarray(Image.open(os.path.join(folder, "glove_normal.png")).convert("RGB")); o = np.asarray(Image.open(os.path.join(folder, "glove_occlusion.png")).convert("L")); size = int(os.environ.get("SIZE", 2048)); m = Image.fromarray(np.dstack([n[..., 0], n[..., 1], o])).resize((size, size), Image.LANCZOS); m.save(os.path.join(web, "glove.webp"), "WEBP", quality=88, method=6)      # red and green: which way the surface looks; blue: how much light reaches it
    print(f"{H['corners']} corners, {len(H['tris']) // 3} triangles;", ", ".join(f"{f} {os.path.getsize(os.path.join(web, f)) // 1000} kB" for f in ("glove.pack", "glove.webp")))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "pack": pack(*sys.argv[2:4])
elif __name__ == "__main__" and "--" in sys.argv:
    a = sys.argv[sys.argv.index("--") + 1:]; os.makedirs(a[1], exist_ok=True); sew(a[0], a[1], "--look" in a)
