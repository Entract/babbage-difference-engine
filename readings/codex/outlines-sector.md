# A/171 · Sector, drives and wheel supports

Blind plan reading for t-125 from the [original sheet](../../drawings/a171-addition-carriage-driving-axes.jpg). The [coordinate file](outlines-sector.json) contains the closed traces, edge evidence, individual tooth widths, angle lists and sweep results. I used my earlier [carry outlines](outlines.json) for the W sweep and [elevation readings](heights.md) for the ruler and height comparisons. No dimensions from a model enter these tests.

**Coordinates** are full-scan pixels, indexed from the upper left pixel centre of the 11,154 × 8,148 sheet. Positive x points right and positive y down. Bearings start at image right and increase clockwise. All turns below are relative to the drawn outlines with the target held still.

## Contact and mesh checks

### A · Restoring arm against lug a

**83.6° clockwise, about ±0.4°.** The right edge of nT2 first touches the inner corner of the separate lug at (4152.82, 6796.48). The contacting point on the unturned arm is (3961.25, 6251.68), radius 433.19 px from the common centre. The blade extends beyond this radius. Using only its two tip corners misses this contact. [Arm, boss, lug and rotated blade](sector-boss.png)

At the 81° indicated on the shaft, the traced shapes still have **19.5 px** between them if the sector stays at its drawn angle. The 83.6° is a relative angle to a stationary lug. It does not by itself establish the shaft stroke or the phase of a moving sector. T and the lug have 44–46 px of common height in the [opened-out elevation](heights-06-sectors.png) as drawn.

### B · Left drive arm against the next inner nib

**81.6° clockwise, about ±0.4°**, to the first projected contact. Both opposed blades give nearly the same answer. The 0.24° difference is too small to establish which touches first on a working part. [Drive and next two contacts](sector-motion.png)

| Moving blade | Next nib | Turn | Original blade corner | Point on nib at contact |
|---|---|---:|---|---|
| NE | SE | 81.580° | (3113.50, 5851.95) | (2987.29, 6415.91) |
| SW | NW | 81.823° | (2334.62, 6270.29) | (2460.92, 5705.57) |

The two close nibs in the NE and SW quadrants are already behind the blades for a clockwise turn. They start 7.46 and 6.39 px away and recede. I tested each blade against all four inner nibs. The two blue outlines show the independently calculated contact angles. With a rigid pair the second blade stops slightly short at the first contact.

The contact calculation is planar. The drawn raised E1 clears the inner nib vertically by about 32–33 px. After the measured 0.30 inch drop the overlap is approximately 55–56 px, so the projected contact can act. See the [section through the drive](heights-05-wheel.png).

For A and B I stepped the traced polygons in 0.25° increments, bracketed the first intersection and bisected it, retaining the nearest pair of points on the clear side. A 3 px combined edge allowance at radii of 433–442 px corresponds to about 0.4°. This allowance is much larger than the numerical rotation increment after bisection.

### C · Side clearance at working pitch

**Neither mesh resolves a positive gap.** The signed estimates per flank are **−0.013 mm left** and **−0.008 mm right**. Allow about **±0.08 mm per flank** on the drawing. Those small negative signs describe overlapping ink-centre fits. I would treat both meshes as drawn effectively line to line. There is no defensible measurement of actual running backlash here.

| Pair and sample | Teeth, wheel + sector | Pitch radius px | Pitch px | Mean width, wheel px | Mean width, sector px | Per flank px | Per flank mm |
|---|---|---:|---:|---:|---:|---:|---:|
| [Left / shallow](sector-meshl.png), all | 40 + 12 | 588.172 | 92.390 | 46.076 | 46.625 | −0.156 | −0.0134 |
| Left, reduced | 24 + 10 | 588.172 | 92.390 | 46.011 | 46.493 | −0.057 | −0.0049 |
| [Right / deep](sector-meshr.png), all | 40 + 12 | 588.766 | 92.483 | 46.428 | 46.248 | −0.096 | −0.0083 |
| Right, reduced | 28 + 10 | 588.766 | 92.483 | 46.395 | 46.348 | −0.130 | −0.0112 |

Both figure wheels have 40 crowns. Independent linear fits to the unwrapped bearings give 8.997° per tooth on each wheel and 9.016° within each sector run. I used the common 9° spacing and equal working radii, half each measured centre distance. Those distances are 1176.34 and 1177.53 px. For each tooth I sampled both flank centres in a ±4 px radial band about working pitch, fitted their offsets and used the angular difference times the working radius as circular width. The two pitch crossings are vertices in every tooth outline. For each pair I subtracted both mean widths from the circular pitch, divided by two for a centred tooth, then multiplied by 25.4 / 294.46 mm per pixel. The [inch rule](heights-08-travel.png) gives a scale allowance of about 2%.

Individual width standard deviations are 0.56 and 0.55 px on the left, 0.44 and 0.47 px on the right, wheel then sector. The reduced sample omits the first two sector teeth at each mesh and the wheel regions most affected by superposed parts. The exact omissions are in `measurements.meshes`. Nearby strokes can influence both fits in the same direction. A systematic shift of only 0.45 px at each of four flank centres would change the half difference by about 0.078 mm. The quoted allowance accounts for that sensitivity.

**Local phase check.** I also laid out the measured pitch arcs on a common tangent with positive distance clockwise around S2, reversing the wheel sense. At the left mesh, F1 tooth 4 lies between shallow teeth 1 and 2. The two local gaps in increasing tangent order are −0.021 and −0.066 px. At right, deep tooth 2 lies between F2 teeth 18 and 17, giving −0.020 and +0.048 px. Each is under 0.006 mm in magnitude. Several of these outlines share the same ink. This check is especially sensitive to that coincidence.

### D · Supports and sweeps

**O, P and Q clear the sector and the observed carry lever sweep. The drive tips are effectively tangent to the comb ends in plan. Their heights separate them.** [Support outlines and drive](sector-posts.png)

| Support | End radius from F1 | Minimum post radius from F1 | Margin to entire sector disk | Minimum gap to moving carry lever | Minimum gap to E1 through first contact | Full E1 circle gap |
|---|---:|---:|---:|---:|---:|---:|
| O | 442.08 | 637.94 | 991.57 | 247.39 | 0.27 | −0.32 |
| P | 441.68 | 632.49 | 449.06 | 107.44 | 35.08 | −0.72 |
| Q | 442.02 | 636.37 | 13.97 | 945.24 | 18.06 | −0.38 |

All table entries are pixels. Negative full-circle gaps are possible radial overlaps smaller than the uncertainty in a dashed endpoint. With the drawn sense of drive and the first 81.58° of travel, **O** is closest, near 48.55°. P and Q do not meet that portion of the sweep. The full-turn test covers all possible phases, including positions outside that interval.

- **Sector.** The maximum measured tooth radius is 616.00 px. Q's outside post corner at (3172.88, 6878.22) is the nearest support point, 629.97 px from S2. Even a complete sector disk clears it. The arm and lug lie inside this bound.
- **Carry lever.** I swept the long limb, pad, head, boss, stem, bridge, horns and claw from solid to the farthest dotted position, 0 to +44.867° about W. The closest approach is the pad to P at the last pose. At steps no larger than 0.25°, the furthest point of the lever can move less than 2 px between a sampled angle and a nearest intermediate angle. K is mounted at the outer end of P. Its finger is a separate outline.
- **Drive.** E1 reaches radius 442.40 px from F1. For the full-turn comparison I used the perpendicular distance to the dashed end segment of each finger, including points between corners. The actual posts begin well beyond the drive.
- **Heights.** Each dashed end extends under the wheel into the recess inside the lower rim. The three similar footprints and the common comb elevation support the reading of fixed bearing fingers. O enters from the upper left, P from the upper right and Q from below right. The finger top beneath the first wheel coincides with the lower barrel edge to about 1 px. The [right profile](heights-07-stops.png) shows it at y 1848.1–1886.3, the finger above at 1550.3–1592.6, and the barrel at 1595.9–1848.9. On the [left section](heights-05-wheel.png) the barrel runs 1602.0–1857.9 and E1 runs 1621.9–1676.7, or 1710.2–1765.0 after lowering. Registering by the local barrel edges gives about **181 px raised and 93 px lowered** from the blade underside to the finger below. Clearance above the blade to the preceding finger is about **23 px raised and 112 px lowered**. Allow roughly 5 px for registration and travel. No separate elevation assigns a different height to O or P. The common finger heights are an inference.

## Traces and reading limits

[Sector and numbered crowns](sector-fan.png) · [Slot and stop M2](sector-stop.png) · [Right wheel](sector-right.png) · [Lock L2](sector-lock.png)

| Axis | Fitted centre | Main radii in px |
|---|---|---|
| S2 and T2 | (3752.40, 6631.20) | Solid shaft 148.97, solid intermediate step 197.53, dashed ring 232.32, solid T2 boss 249.91, exposed sector arc about 272.3 |
| F1 and E1 | (2723.60, 6060.80) | Shaft 148.55, blade boss 197.08, step 229.61 dashed under the blades |
| F2 and E2 | (4778.20, 6053.00) | Shaft 148.95, blade boss 197.63, step 230.25 dashed under the blades |
| W | (2719.58, 5030.17) | Carry pivot from the previous plan reading |

Allow about 1 px on the hub centres and rings, 1.5 px on the partial sector arc. I traced the interrupted shaft circles through the key positions as inferred arcs. The drawing resolves the concentric steps better than their ownership. In particular the 232.32 px dashed line alone does not identify a through bore.

- `S2_full` is the continuous toothed perimeter with slot and cutaway. `S2_web` closes at the tooth roots. The underside limit `S2_rim_back` follows the dashed curve at roughly 507.7 px radius. Its closing chord and that of `S2_hub_arc` are data closures only. Metal continues across the dashed curve. The plain root interval between the runs spans a missing tooth station. No extra crown is inserted there.
- The exposed left cut runs from (3233.20, 6442.00) to (3496.95, 6536.88). The round base returns to (3816.50, 6895.86). The tail and slot continue through (3867.54, 7110.84), (3913.26, 7097.02), (3892.39, 7034.26), (3929.77, 7019.16) and (3982.49, 7133.59). `S2_slot` denotes the recess. The sides of the lug and recess share ink. The line across the slot mouth is inferred. The separate short oblique stroke inside the slot bounds `M2_lug`, leaving the shallow end strip above it clear.
- The isolated quadrilateral `S2_a` is the drive lug. The little letter at the far end of T2 lies on the restoring arm. The line across the arm near its end is the dashed rim. `E1` and `E2` each include two opposed blades and their boss. `O`, `P` and `Q` include the full projection to the dashed end. Each has a separate post and finger trace to retain the seam.
- The [shallow sample](sector-shallow.png) and [deep sample](sector-deep.png) are tooth 6 of their respective runs. Their root closures lie inside the continuous rim. The left mesh crossings, the claw and the zero stops obscure some wheel strokes. The right tooth numbered 38 is partly dashed under the stop. Use the clean samples for tooth shape.

## Angular readings

Crown centres are the bearings of the midpoints of the short crown flats. The sector runs are numbered separately, clockwise from the start of each row. Right wheel numbering starts immediately clockwise of +x. Allow about ±0.15° on clean crown angles, up to ±0.25° at a crossing. Digits beyond these allowances are retained for comparison.

**Shallow run**

- 1–10   204.41°, 213.63°, 222.61°, 231.62°, 240.57°, 249.60°, 258.58°, 267.65°, 276.62°, 285.60°
- 11–12   294.71°, 303.75°

**Deep run**

- 1–10   321.53°, 330.71°, 339.63°, 348.55°, 357.57°, 6.63°, 15.69°, 24.69°, 33.71°, 42.73°
- 11–12   51.73°, 60.75°

**Right wheel**

- 1–10   2.00°, 11.05°, 20.08°, 29.10°, 38.08°, 47.13°, 56.08°, 65.09°, 74.12°, 83.03°
- 11–20   92.18°, 101.11°, 110.19°, 119.09°, 128.10°, 137.10°, 146.12°, 155.11°, 164.14°, 173.12°
- 21–30   182.08°, 190.85°, 199.86°, 208.89°, 217.92°, 226.92°, 235.82°, 244.84°, 253.92°, 262.95°
- 31–40   271.98°, 281.03°, 290.07°, 299.06°, 308.16°, 317.02°, 326.01°, 335.02°, 344.07°, 353.11°

**Right wheel nibs** use the short end flat for the tip angle and the two barrel intersections for the base angle. Allow about ±0.2°. The nib flanks are not mirror images.

| Quadrant | Outer tip | Outer base | Inner tip | Inner base |
|---|---:|---:|---:|---:|
| SE | 55.66° | 55.51° | 55.60° | 55.65° |
| SW | 145.76° | 145.58° | 145.89° | 145.92° |
| NW | 235.54° | 235.31° | 235.44° | 235.58° |
| NE | 325.62° | 325.39° | 325.57° | 325.61° |

## Point lists and method

`parts[name].px` has the ordered points and repeats the first point at the end. `edges[i]` describes the edge between points i and i+1. The labels distinguish visible, dashed, shared, inferred and sample-closing edges. `uncertainty_px` is a practical reading allowance for that trace. The notes flag hidden boundaries and artificial closures. Subtraces of the same piece overlap in plan.

I fitted ink centres on short normal profiles with robust straight fits and corrected arc fits. I used individual flank and crown readings for each tooth. The approximate 9° grid located search windows. I retained local variation. Curve subdivisions target less than 0.3 px deviation from the starting circle. The 1.5 px tracing target applies where the line is identifiable. At a shared stroke, a dash gap or a covered edge the true boundary can remain uncertain by more, especially at the first few teeth of each run. Line fit precision does not determine physical fit.

Selected landmarks below follow the traversal order of each trace. Each sample tooth lists the pitch points between its root and crown corners. The JSON includes the intervening curve points.

| Trace | ± px | Landmarks (x, y) |
|---|---:|---|
| `S2_web` | 1.8 | (3233.2, 6442.0) → (3496.9, 6536.9) → (3816.5, 6895.9) → (3867.5, 7110.8) → (3913.3, 7097.0) → (3892.4, 7034.3) → (3929.8, 7019.2) → (3982.5, 7133.6) |
| `S2_a` | 1.5 | (4152.8, 6796.5) → (4224.6, 6817.7) → (4206.6, 6858.0) → (4133.7, 6836.5) |
| `S_shallow_t06` | 1.6 | (3539.4, 6122.1) → (3525.7, 6088.5) → (3524.7, 6060.2) → (3551.6, 6050.0) → (3568.8, 6072.4) → (3580.6, 6106.8) |
| `S_deep_t06` | 1.6 | (4303.8, 6673.9) → (4339.4, 6676.7) → (4365.2, 6687.3) → (4361.9, 6717.1) → (4334.0, 6722.6) → (4298.8, 6717.2) |
| `T2` | 1.5 | (3825.6, 6392.3) → (3952.5, 6152.1) → (3994.1, 6171.7) → (3890.8, 6423.1) |
| `M2` | 1.6 | (3752.6, 7194.1) → (3919.8, 7116.7) → (3897.9, 7051.1) → (3936.3, 7033.2) → (4023.7, 7222.9) → (3810.8, 7320.8) |
| `M2_lug` | 1.6 | (3919.9, 7117.1) → (3897.9, 7051.1) → (3936.3, 7033.2) → (3965.4, 7096.3) |
| `E1` | 1.5 | (2862.8, 5921.3) → (3101.6, 5830.9) → (3113.5, 5851.9) → (2913.9, 6009.6) → (2583.7, 6199.7) → (2346.0, 6289.7) → (2334.6, 6270.3) → (2533.3, 6112.4) |
| `E2` | 1.5 | (4918.1, 5913.4) → (5157.0, 5823.6) → (5167.1, 5841.8) → (4968.9, 6001.2) → (4637.9, 6192.2) → (4398.9, 6281.0) → (4387.3, 6261.1) → (4586.8, 6102.8) |
| `O` | 2 | (1881.0, 5659.1) → (2154.4, 5760.1) → (2338.6, 5827.7) → (2278.7, 5989.0) → (2095.3, 5921.2) → (1821.6, 5819.9) |
| `P` | 2 | (3299.8, 5332.6) → (3099.3, 5545.3) → (2967.6, 5683.6) → (3088.7, 5798.2) → (3219.6, 5659.6) → (3419.6, 5447.9) |
| `Q` | 2 | (3014.3, 6948.1) → (2897.8, 6679.3) → (2820.1, 6501.2) → (2978.4, 6431.6) → (3056.1, 6609.9) → (3172.9, 6878.2) |
| `L2` | 1.5 | (3924.5, 5907.8) → (4146.9, 5933.6) → (4219.5, 5989.4) → (4131.3, 6029.5) → (3913.7, 6005.2) |
| `F2_outer_SE` | 1.6 | (5044.0, 6472.7) → (5062.2, 6501.2) → (5087.6, 6512.4) → (5093.8, 6508.3) → (5074.5, 6451.7) |
| `F2_outer_SW` | 1.6 | (4358.4, 6318.6) → (4330.7, 6336.3) → (4319.7, 6359.1) → (4325.5, 6367.1) → (4378.9, 6348.6) |
| `F2_outer_NW` | 1.6 | (4480.5, 5655.4) → (4461.5, 5602.0) → (4470.8, 5594.6) → (4492.4, 5605.3) → (4510.9, 5634.3) |
| `F2_outer_NE` | 1.6 | (5197.3, 5786.2) → (5226.5, 5767.5) → (5236.9, 5745.4) → (5231.1, 5736.9) → (5176.3, 5755.9) |
| `F2_inner_SE` | 1.6 | (5054.5, 6422.8) → (5010.3, 6381.0) → (5000.1, 6387.9) → (5022.4, 6444.7) |
| `F2_inner_SW` | 1.6 | (4407.7, 6328.2) → (4451.0, 6282.5) → (4443.0, 6272.1) → (4384.8, 6294.5) |
| `F2_inner_NW` | 1.6 | (4499.8, 5684.9) → (4544.6, 5726.7) → (4556.8, 5718.7) → (4535.4, 5660.5) |
| `F2_inner_NE` | 1.6 | (5147.3, 5775.8) → (5105.2, 5820.6) → (5112.8, 5831.9) → (5170.2, 5809.2) |
