# A/159 · Opposite cams and the 5x heel

**The even lock strokes take about 3.8° out and 3.6° in.** The 4P1 rise turns the spindle clockwise and pulls the lower end of 4O left. The 4P2 rise reverses that movement. These numbers come from the individual rising flanks in the general plan. Neither flank identifies which of the four lock events it represents.

**A/159 cannot set the phase of a half-turn copy.** It shows working flanks brought to individual followers. Several same-cam comparisons rule out a single shaft angle for the whole plate. Local durations give a useful test of a proposed schedule. They leave the starting angles free.

**The 5x heel is still there.** With the A/159 arm registered on 5E and its roller, the A/168 pair still demands two incompatible rocker angles, about 5.1° apart at worst. There is no separate trace of the two rims at the offending phase here.

[Full pixel traces, inverse contact samples and comparisons](outlines-cams-opposite.json) · [Even locks](opposite-locks.png) · [Warning and sector arms](opposite-lifts.png) · [Circular arms](opposite-circular.png) · [Heel registration](opposite-clash.png)

## What is drawn

I used the original [general plan](../../drawings/a159-cams-driving-calculating-axes.jpg), [elevation](../../drawings/a160-elevation-table-of-symbols.jpg), [vertical notation](../../drawings/a178-2-vertical-motions-calculating-axes.jpg), [circular notation](../../drawings/a178-1-circular-motions-calculating-axes.jpg) and [F/385/1](../../drawings/f385-1-timing-diagram-notation-of-units.jpg). The reference profiles and angles are my earlier pixel measurements of the original A/168, A/169 and A/170 plans in this directory. The general plan was traced separately. No partner curve was used to complete a missing flank.

The origin is the upper left of the full 11746 × 8852 scan. The right B centre is (8652.19, 4267.74), the left B centre (3547.10, 4291.58). Both arrows advance B counterclockwise. Bearings run clockwise from the page right, so a fixed follower samples increasing bearings as B advances. Values above 360° on 2A keep its trace continuous. Each listed flank has increasing radius. Its mate drives the other direction. I can see no isolated falling flank to time in these fragments.

For each rim the **metal lies on the B side** of the heavy overlay line at that cam's elevation. The clear side runs outward to the follower. The short arcs continue into the slope and the small letters pair across this space. The projecting pad is metal inside the two fine traces. The hollow behind its tip is clearance. The roller has a circular outer working surface, with a pin or bearing inside. Dashed displaced circles represent other poses. Neither the area swept between them nor the space between neighbouring rims is a solid part. The tint shows just the inner margin of the cam.

The JSON provides open paths in `parts[name].px`, in increasing bearing order. The first and last points are drawing breaks. Joining them would invent a chord. `profiles` records each bearing, radius, confidence and ink support. Arms are closed at the bosses with the working ends retained. Back edges hidden by a neighbour, the wrap around 5E and connections within the shared left frames are less certain. The fitted pivot circles locate axes. They do not specify bores. An absent station profile is null.

## Contact measured from the ink

I use a separate zero for each local view, with the rim exactly as printed. The initial follower angle is whatever places it on the low land. The solid arm is the zero for rocker angle and can be shown at the other end of the stroke. Negative crank offsets mean the event precedes the printed rim position. For 13A the high break is at 6e, so the bulk of its stroke precedes zero. The other warning ramp starts just beyond its resting face.

| Cam | Pivot · arm · end | Driven motion | Rise bearing ° | Lands px | Rocker CW ° | Local crank ° | Duration ° |
|---|---|---|---:|---:|---:|---:|---:|
| 5A | 4A · 4P1 · 4c | out | 346.49 → 350.20 | 1764.5 → 1908.3 | 0.01 → 7.49 | 1.01 → 4.83 | 3.83 |
| 6A | 4A · 4P2 · 4e | in | 43.27 → 47.19 | 1778.1 → 1905.2 | 7.12 → 0.04 | 1.09 → 4.73 | 3.65 |
| 13A | 6D · 6T1 · 6e | up | 254.13 → 261.52 | 1722.9 → 1907.4 | -9.54 → -0.03 | -7.50 → -0.13 | 7.37 |
| 14A | 6D · 6T2 · 6a | down | 318.83 → 326.68 | 1743.0 → 1908.4 | 0.07 → -9.30 | 0.98 → 8.42 | 7.44 |
| 11A | 6E · 6H1 · 6a | down high to low | 131.96 → 138.97 | 1683.6 → 1910.8 | -0.09 → 11.53 | 0.59 → 7.81 | 7.22 |
| 1A | 3G · 3R1 · 3s | up | 304.16 → 311.41 | 1750.7 → 1908.1 | -8.08 → 0.00 | 0.98 → 8.05 | 7.07 |
| 2A | 3G · 3R2 · 3m | down | 360.25 → 367.93 | 1761.5 → 1910.7 | 0.05 → -8.33 | 0.85 → 8.17 | 7.32 |
| 17A | J · 7W1 · 11C | sector return | 249.22 → 312.45 | 1340.2 → 1908.8 | 18.55 → -0.08 | -0.26 → 63.69 | 63.95 |
| 18A | J · 7W2 · 12C | sector restore | 161.96 → 226.08 | 1340.5 → 1903.8 | -0.17 → 18.30 | -0.57 → 63.86 | 64.43 |
| 20A | 1H · 5A1 · 4C | give off | 71.29 → 134.44 | 1343.9 → 1905.8 | -0.01 → 18.38 | -0.21 → 63.78 | 63.99 |
| 21A | K · 1Y1 · 5C | warning return | 256.65 → 284.42 | 1654.1 → 1908.5 | -12.33 → 0.13 | 0.42 → 28.01 | 27.59 |
| 22A | K · 1Y2 · 6C | warning reset | 316.91 → 344.47 | 1655.8 → 1907.9 | 0.07 → -12.27 | -0.04 → 27.59 | 27.63 |
| 10A i | 5E · 5I2 · 2E | low to middle | 201.00 → 206.89 | 1701.7 → 1804.4 | 11.42 → 5.71 | -0.01 → 6.32 | 6.32 |
| 10A ii | 5E · 5I2 · 2E | middle to high | 200.86 → 206.84 | 1804.4 → 1905.3 | 5.72 → 0.08 | -0.06 → 6.65 | 6.70 |
| 3A | 8G · 8N1 · 8x | down | 27.55 → 35.09 | 1754.4 → 1905.4 | -0.02 → 7.96 | 0.83 → 9.36 | 8.53 |
| 4A | 8G · 8N2 · 8r | up | 84.59 → 92.36 | 1770.4 → 1909.1 | 7.83 → 0.05 | 0.84 → 8.41 | 7.57 |
| 7A | 7A · 7L1 · 7s | in | 90.76 → 94.59 | 1773.5 → 1909.4 | -6.98 → -0.04 | 0.92 → 4.75 | 3.83 |
| 8A | 7A · 7L2 · 7c | out | 147.24 → 151.23 | 1786.4 → 1910.4 | -0.09 → -7.36 | 0.92 → 5.45 | 4.53 |
| 15A | 2D · 2V1 · 2e | up | 189.69 → 197.11 | 1721.4 → 1905.9 | -9.38 → -0.05 | 0.67 → 7.94 | 7.27 |
| 16A | 2D · 2V2 · 2a | down | 246.20 → 254.14 | 1741.2 → 1908.0 | -0.12 → -9.50 | 0.16 → 8.10 | 7.94 |

**Even locks first.** A/178-2 connects 5A through c to 4P1 and 6A through e to 4P2. From the 4A spindle (10756.38, 4791.35) the output at about (10818, 5822) points down. Its odd counterpart 7K points up. Thus compare 5A with 8A for withdrawal and 6A with 7A for entry. Comparing the physical order in the stack instead gives closer shapes in several places. The odd figure output 3Q also points the opposite way to 8M, so 1A drives lift and 2A drop. The two warning outputs point the same way.

**Method.** I sampled radial darkness around each candidate, followed the nearest continuous ink and fitted the two breaks and the intervening curve. The long circular ramps retain their varying slope. Short masked portions use the continuation between visible samples. The scanned line centre on most clear runs is within about 1–2 px. Allow 3–5 px on dashed, thin or shared sections, and more on clipped arm roots. The fit residual fields measure agreement with retained ink peaks only.

At each sampled rocker angle I rotated the complete working end about its pivot. For each boundary point between the two land radii I inverted the rising edge at that radius, subtracted the moved point's bearing and took the earliest hit on the local branch. I used the outer half of the roller circle where present. Only the local lands were continued for this test. I extrapolated the 5–20% and 80–95% stroke samples linearly to either end. The JSON includes near-end samples and actual contact points in the fixed sheet frame. A long face may change the point of contact near a dwell, so the estimates differ from the first or last faint touch. For instance 5A goes through 5%, 50%, 95% at +1.19°, +2.87°, +4.64°. For 6A they are +1.28°, +3.01°, +4.56°. Allow roughly 0.6° at a clean contact boundary, 1–1.5° at a difficult one, plus the unknown absolute phase. The decimals allow comparison between fits.

## Phase and the half-turn test

F/385/1 at (3330,953)–(4470,1532) assigns the end of unit 10 to the **separate** plans. That supplies 72° on the reference sheets at 7.2° per unit. The crossed starting instructions at about (3950,2890)–(7310,4650) refer to A/159 when describing the disengagement of the sector bars and the manual lift. They do not index these individual edges. The two-unit bolt note by the left view is a duration.

Registering the **same numbered** rises gives a falsifiable check. For a rise at bearing p on a separate plan and g here, the pose inferred from the low break is 72° + p − g modulo 360°. 10A's first step gives 72.28° and 16A gives 71.25°. But 3A gives 179.13°, 15A gives 180.08°, and 4A gives 251.17°. The second step by the 5E roller gives 180.77°. The measured arms also require opposite excursions from the two opposed rising flanks. A common 72°, 0° or other global zero cannot satisfy them.

In the next table the **candidate cycle** is the active contact interval on the corresponding separate plan shifted by exactly 180°. Each lock rise is tested against all four possibilities. The next column uses the candidate start and the independently measured A/159 duration. Its difference from the candidate end is the duration error. Neither of those assumed starts is a measured A/159 crank reading.

For the literal pixel test I put both scans at equal hypothetical pose and turn the reference rim 180° about B, retaining native pixel scale. Δ bearing is the signed error of the low break. A positive value means clockwise. If the fragment represents crank T, add T − 72° to that error and wrap. Raw px is the median absolute radial error on the rising interval. Since follower stations differ, I also rotate the low breaks into coincidence and report residual median and maximum without changing slope, radius or angular length. Δ width is the difference of the two angular rise spans. The latter measurements test form independently of the unobserved indexing.

| A/159 vs partner | Candidate cycle ° | End if started there ° | Δ duration ° | Δ bearing ° | Raw px | Δ width ° | Aligned px med / max |
|---|---:|---:|---:|---:|---:|---:|---:|
| 5A vs 8A | 5.33 → 9.29 | 9.16 | -0.13 | -21.30 | 55.9 | -0.29 | 8.5 / 20.1 |
| 5A vs 8A | 77.20 → 80.90 | 81.03 | +0.13 | -93.33 | 55.9 | -0.33 | 7.3 / 21.1 |
| 5A vs 8A | 185.32 → 189.22 | 189.15 | -0.07 | -165.24 | 55.9 | -0.23 | 3.1 / 24.2 |
| 5A vs 8A | 293.37 → 297.14 | 297.20 | +0.06 | +86.55 | 55.9 | -0.18 | 5.1 / 20.1 |
| 6A vs 7A | 68.26 → 72.24 | 71.91 | -0.33 | -43.35 | 66.1 | +0.19 | 13.1 / 16.7 |
| 6A vs 7A | 176.12 → 179.92 | 179.77 | -0.15 | -151.07 | 66.1 | +0.22 | 14.1 / 17.8 |
| 6A vs 7A | 248.08 → 252.03 | 251.73 | -0.30 | +136.97 | 66.1 | +0.15 | 10.1 / 13.1 |
| 6A vs 7A | 356.05 → 359.88 | 359.70 | -0.18 | +29.07 | 66.1 | +0.14 | 9.0 / 11.7 |
| 13A vs 15A | 0.32 → 7.38 | 7.69 | +0.31 | +136.36 | 87.8 | +0.21 | 9.4 / 11.8 |
| 14A vs 16A | 251.73 → 259.48 | 259.17 | -0.31 | -106.62 | 71.6 | -0.18 | 0.9 / 2.0 |
| 11A vs 9A | 176.68 → 184.03 | 183.90 | -0.13 | -116.10 | 127.4 | -0.09 | 3.4 / 7.1 |
| 1A vs 4A | 71.52 → 79.18 | 78.59 | -0.59 | -139.60 | 72.3 | -0.28 | 5.8 / 21.3 |
| 2A vs 3A | 359.91 → 7.24 | 7.23 | -0.01 | +45.57 | 77.0 | +0.10 | 4.9 / 7.9 |
| 17A vs 27A | 180.70 → 244.23 | 244.65 | +0.42 | -115.42 | 295.6 | +0.69 | 16.8 / 21.0 |
| 18A vs 28A | 108.83 → 172.23 | 173.26 | +1.03 | -44.23 | 271.7 | +1.59 | 21.4 / 27.0 |
| 20A vs 26A | 6.69 → 70.13 | 70.68 | +0.55 | +64.79 | 294.3 | +0.54 | 9.4 / 13.8 |
| 21A vs 23A | 145.84 → 173.18 | 173.43 | +0.25 | -73.77 | 134.5 | +0.54 | 2.8 / 4.8 |
| 22A vs 24A | 114.85 → 142.09 | 142.48 | +0.39 | -43.10 | 123.2 | +0.45 | 2.4 / 4.1 |
| 12A ? vs 10A | 252.01 → 258.77 | 258.32 | -0.45 | +179.72 | 156.6 | +0.06 | 2.3 / 3.6 |
| 12A ? vs 10A | 0.30 → 6.50 | 6.99 | +0.49 | +71.23 | 53.4 | +0.48 | 7.8 / 12.4 |
| 19A ? vs 25A | 114.91 → 178.95 | 179.37 | +0.42 | -39.03 | 274.2 | +1.08 | 18.5 / 22.0 |

The final three rows deliberately reuse a neighbouring edge. They are sensitivity tests only. A compatible duration alone cannot identify the cam. For the physical stack comparison the median error after aligning the starts is 1.6–7.0 px for 5A vs 7A, 4.5–10.8 px for 6A vs 8A, 3.1 px for 1A vs 3A and 6.5 px for 2A vs 4A. All individual values and both break errors are in `comparison.by_number_additional`. An angular copy at the same follower station would require matching clocking as well as local form. I would keep the half-cycle timing provisional and retain separate measured shapes at the actual pivots.

## Which marks belong to which cam

| Cam | Assignment | Evidence and limits |
|---|---|---|
| 5A | high | c below 4c. The lower of two slants is the rim. It ends on the r1909 arc, not on the back of 3R2. |
| 6A | high | Beside 4e. Almost vertical ramp at x9947 left of the dashed alternative toe. Outer land continues SW. |
| 13A | probable | e under 6e. Its low arc is the short inner arc east of 2a. Ramp passes into the curving neck at the right end of the contact. Outer arc also used by a. Check the unusual position against 6e. |
| 14A | high | a just below 6a, beneath 3R1. Use the southerly of two parallel strokes. |
| 11A | high | a between 5x and 6a. Follow the lower of the two arcs at the middle of the ramp. The outer flat crosses 7L2. No second full-height ramp discernible by 5x. |
| 1A | high | s just below dashed displaced 3R1. Solid lower stroke under it, ending across 6T2. |
| 2A | high | m below 3m. Outer of the pair in image space is the pad. Use the smaller radius up to the high arc where it crosses the 4A boss. |
| 17A | probable | e by 11C and 1F. Dashed low roller and solid high roller on J. Long pale rise crossing the 4J edge. High arc runs into s. |
| 18A | probable | c near 12C and 2F, repeated north of 4F. The visible slope leads straight from the west roller to the upper left high arc. Alternative common c for 3C discussed separately. |
| 20A | probable | a at 4C and 3F. SW rise toward the elbow below 3C. Sparse around two long frame edges. |
| 21A | probable | v next to displaced 5C, 7F. Low roller drawn dashed. Ends under Y3 and Z3. |
| 22A | probable | s by 6C and 8F. Low arc ends on the roller. High arc merges with e. |
| 10A i | high | Solid i edge beside two displaced circles of the upper roller. |
| 10A ii | probable | Dashed line by i at the upper roller, ending on dashed r1906 continuation of e. Assigned to the second 10A step. The 12A interpretation is tested separately. |
| 3A | high | x by 8x. Short sector of outer arc below the curve at the right of the page. |
| 4A | probable | r by 8r. Shallower of two crossing ramps at the foot of the plate. High arc shared with 7A. |
| 7A | probable | Steeper rise beside 7L1, from short horizontal land under r into the common high arc. |
| 8A | high | c by 7c. Its low arc continues across 5I1 and its rise is the upper short slant. |
| 15A | probable | e following the large solid ramp tangent to upper roller, across 2U. Its height matches 15A and exceeds either single roller step. |
| 16A | high | a by 2a, left ramp at the top. Outer dwell shared with e. |

### Sector rollers and missing traces

A/159 has similar looking 9E leaders at both rollers. I identify the upper centre (6688.45,3579.13) by 5a, the 5I2 arm, the A/168 detail and A/178-2's 10A chain. I use 2E for that roller. The lower one (6588.49,3995.59), on 6H2 about 6E, is 9E by the A/168 detail. Follow the arms if the indexing conflicts.

* The dashed centres (6791.13,3600.90) and (6888.07,3634.11) agree with the 5E roller radius of rotation within 1.8 px. They represent +5.82° and +11.50° at 5E. The low and middle radii of the two short ramps differ by about 103 px. The high radius of the first equals the low radius of the second within a pixel. Both begin within 0.1° of local zero if presented to the upper roller in turn. This is why I assign both to 10A, with lower confidence for the dashed step.
* **12A is unresolved.** The 6H2 roller bears at 187.5° about B, close to the overlapping 2e. Presented to that roller, the same two steps give +11.83° to +18.13° and +11.76° to +18.46° locally. Both are hypotheses. I cannot isolate two additional steps or a return on that bearing. The visible large e beside it agrees in lift with 15A.
* **9A is unresolved here.** By 5x the nearest definite short slope is marked c and has only the lock lift. The full-height a by 6a fits 11A. If applied to 5I1 instead, the latter gives −11.45° to −3.97° locally. No distinct x flank can be tracked through the overlap. In particular there is no identifiable falling edge of 10A where the conflict occurs.

### Circular motion

A/178-1 associates the odd trains with 11C and 12C on J, 3C and 4C on the H station, and 5C and 6C on K. The corresponding even F rollers are drawn in the same projections. See the C leaders to 1F, 2F, 9F, 3F, 7F and 8F. The shared arcs carry contact letters. They lack separate angular keys for the two sets. The odd labels in the table therefore identify candidate uses of that ink. For the H arms I follow A/178-1 at the roller. The local 5A arm indices on A/159 appear exchanged. Follow 3C on the left and 4C at the bottom right to avoid that ambiguity.

The dashed positions at 11C and 12C give 18.44° and 18.42° on J. The corresponding figures for 3C and 4C give 18.48° and 18.41° on 1H. The roller geometry supports an excursion of this size. The dashed low centre of 3C, (2111.97,4915.11), lands at the inner arc beneath the c rise. **19A has no separately traceable ramp.** Applying the one nearby c line to 3C would give +4.41° to +68.87°. Applying it to 12C gives −0.57° to +63.86°. I cannot assign the extra five degrees to the machine.

## Rechecking 9A and 10A

The A/159 5x working edge runs from (7277,5281) to (7355,5346). Its return corners are (7394.7,5479.4) and (7342,5492.5). The heel is the first point. I held the A/168 rims and centre spacing fixed. I placed 5E on 5E and lined up the pivot-to-roller rays, using the full A/159 pad and its own roller radius. The two measured arm lengths are 1032.85 and 1032.88 px. The general plan shows the rocker about 11.38° counterclockwise from the separate plan after aligning the B–5E baseline. That difference is a rocker displacement.

| Test on the A/168 rims | Peak crank ° | Required minimum from 9A ° | Allowed maximum from 10A ° | Conflict ° | Heel / far corner radial gap at 0.8° px |
|---|---:|---:|---:|---:|---:|
| A/168 control | 1.0 | -4.46 | -9.36 | 4.90 | -94.4 / 2.3 |
| A/159 at native size | 0.9 | -4.43 | -9.49 | 5.06 | -91.9 / 1.7 |
| A/159 scaled by 0.99764 from B–5E | 0.9 | -4.33 | -9.59 | 5.25 | -95.9 / -3.3 |

I sampled −5° to +8° at 0.1° intervals and solved both rocker limits against the full separate profiles. Negative radial gap means intrusion at the 10A roller limit. With rigid alignment the heel is within 1.47 px of its A/168 counterpart and the next corner within 1.73 px. Moving to the other corner alone loses roughly 94 px of interference at 0.8°. The native-size and scaled tests both preserve the conflict. The actual conflict lies near a 9A rise and a 10A **fall**. The two rising roller steps on A/159 give no new clocking for that fall. These results establish a conflict in this planar contact interpretation only. The sheet supplies no clear relief cut or independent phase adjustment here.
