# A/169   ·   Odd figure locks and even warning lift

[Measured outlines and contact limits](outlines-cams-locks.json) · [Original scan](../../drawings/a169-cams-locking-odd-figure-wheels.jpg) · [Other sheet](outlines-cams-vertical.md)

## What changes in the two windows

![Independent rocker limits in both crank windows](cams-lift-lock-windows.png)

**68–80°**. The odd lock goes in at about 68.1–72.0° and stays in past 80°. The odd sector lifts one step at about 72.0–78.8° as the even warning axes drop at about 71.7–79.5°. The even figure axes hold. The contact evidence places the end of locking and the start of lift within a fraction of a degree of each other. It cannot establish a definite dead interval or the order within that fraction.

**174–187°**. The odd lock goes in at about 176.1–179.9°. The even figure axes drop at 179.9–187.2°, the odd sector takes its second step up at 180.3–186.5°, and the even warning axes rise at 180.3–187.4°. The odd lock starts moving out at about 185.3° and finishes near 189.3°. Thus roughly the last 1–2° of those movements overlap the start of unlocking. At 187° the lock is part way out. Rocker motion alone cannot date the instant the lock tip frees a wheel.

These are readings of the pushing surfaces. The opposing limits below give the spread and any contradictions. The four traces refer to different sets of columns. Neither sheet contains all the opposite-parity cams.

## Which axes

The title at (4690,1350)–(6280,2160) and the two-line legend at (6500,3410)–(8860,3920) distinguish **odd figure-wheel locks** from **even warning vertical motion**. The left examination of cam 15 is a separate construction study. I traced the assembled view on the right. All four working ends are sliding faces. None shows a complete separate roller and pin like 2E on A/168.

| Cams | Bank and linkage | Status |
| --- | --- | --- |
| 7A, 8A | Odd locks. 7L1 and 7L2 on the shaft also lettered 7A, through 7K to 13A. | Full pair on the sheet. The pivot is called 7A_axis in the data. |
| 15A, 16A | Even warning lift. 2V1 and 2V2 on 2D, through 2U to 4D. | Full pair on the sheet. These do not turn the warning axes for reset. |
| 5A, 6A | Even locks. 4P on 4A through 4O to 12A. | Notation only. 12A here is a bar. |
| 13A, 14A | Odd warning lift. 6T on 6D through 6S to 5D. | Notation only. |

Follow the arrows in [A/178-2](../../drawings/a178-2-vertical-motions-calculating-axes.jpg) clockwise-rotated for reading. The corresponding unrotated cam columns at about y 6000–7000 have x 6270–6970 for 7/8, 930–1630 for 15/16, 7600–8300 for 5/6 and 2250–2950 for 13/14. The other shaft circles on A/169 register the assembly. The peripheral mark at (9636,3286) reads 3G, also marked on A/168. I read the 7L1 tip as 7s, with some uncertainty about the small letter. The numbered arm and its contact are much clearer.

**F/385/1 comparison.** Four lock entries and four exits occur. I read increasing swing on 7L1 as entry because the long hold follows odd giving off, then ends before restoration. The other three holds are short. The assignment is probable. The lock symbols on the timing scan do not establish decimal-degree endpoints. If the opposite lock set is displaced by half a turn, its short hold around 72° ends with withdrawal about 77–81°, and its long hold around 180° continues to about 293°. That prediction is conditional. The 5A/6A contours are absent here. Even warning down in row 11, 72–79.2°, and up in row 26, 180–187.2°, agree with the contact limits to roughly half a degree. Odd warning motion belongs to the opposite half cycle.

**Output registration.** A/169 stops at the rockers. [A/159](../../drawings/a159-cams-driving-calculating-axes.jpg) shows 7K and 2U at their bar ends. The separate auxiliary_links_A159 field preserves those full-sheet coordinates and a local estimate of the engagement point. The near-vertical taper of 2U is obscured by the roller group. The interrupted bar edges mark the nose and jaws, with no reliable separate pin radius. The local x strokes below use those nominal lever vectors and assume the same starting attitude. The angular limits depend only on A/169.

![Output connections on A/159](cams-locks-outputs.png)

[Compare all eight labelled chains on A/178-2](cams-lift-lock-notation.png)

## Independent contact strokes

The main angle increases counterclockwise. Each row follows one rim. Positive rocker swing is clockwise from the attitude drawn. A push is the face advancing into the follower. Its mate allows the movement. An interval crossing 360° ends in the next revolution. Δx measures horizontal motion of the output nose at the bar, in scan pixels. Downstream leverage changes the final axial travel.

| Cam | Action | Surface | Main interval ° | 5 / 50 / 95% ° | Rocker start → end ° | Stroke ° | Δx px |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7A | in | push | 68.08–72.03 | 68.28 / 70.04 / 71.83 | -7.12 → +0.09 | +7.21 | +138 |
| 7A | out | release | 113.34–116.94 | 113.52 / 115.06 / 116.76 | +0.09 → -7.05 | -7.14 | -137 |
| 7A | in | push | 176.05–179.88 | 176.24 / 177.95 / 179.69 | -7.05 → -0.05 | +7.00 | +135 |
| 7A | out | release | 185.34–188.91 | 185.52 / 187.04 / 188.73 | -0.05 → -7.16 | -7.12 | -137 |
| 7A | in | push | 248.26–252.24 | 248.46 / 250.24 / 252.04 | -7.16 → +0.10 | +7.26 | +140 |
| 7A | out | release | 257.50–260.98 | 257.67 / 259.16 / 260.81 | +0.10 → -6.86 | -6.96 | -134 |
| 7A | in | push | 356.12–359.92 | 356.31 / 358.00 / 359.73 | -6.86 → +0.08 | +6.94 | +133 |
| 7A | out | release | 5.23–8.82 | 5.41 / 6.95 / 8.64 | +0.08 → -7.12 | -7.20 | -138 |
| 8A | in | release | 68.48–72.71 | 68.69 / 70.44 / 72.50 | -6.71 → +0.45 | +7.16 | +138 |
| 8A | out | push | 113.37–117.14 | 113.56 / 115.32 / 116.95 | +0.45 → -6.60 | -7.05 | -135 |
| 8A | in | release | 176.42–180.00 | 176.60 / 178.33 / 179.82 | -6.60 → +0.46 | +7.06 | +136 |
| 8A | out | push | 185.33–189.29 | 185.53 / 187.36 / 189.09 | +0.46 → -6.83 | -7.29 | -140 |
| 8A | in | release | 248.45–252.03 | 248.63 / 250.39 / 251.85 | -6.83 → +0.30 | +7.13 | +137 |
| 8A | out | push | 257.20–260.90 | 257.38 / 259.10 / 260.71 | +0.30 → -6.67 | -6.97 | -134 |
| 8A | in | release | 356.34–0.06 | 356.53 / 358.32 / 359.87 | -6.67 → +0.56 | +7.24 | +139 |
| 8A | out | push | 5.32–9.22 | 5.52 / 7.37 / 9.03 | +0.56 → -6.71 | -7.28 | -140 |
| 15A | down | release | 71.85–79.05 | 72.21 / 75.26 / 78.69 | +0.19 → -9.21 | -9.40 | +169 |
| 15A | up | push | 180.32–187.38 | 180.67 / 183.75 / 187.03 | -9.21 → +0.19 | +9.40 | -169 |
| 16A | down | push | 71.73–79.48 | 72.12 / 75.81 / 79.09 | +0.34 → -9.24 | -9.58 | +172 |
| 16A | up | release | 180.06–186.68 | 180.39 / 183.48 / 186.35 | -9.24 → +0.34 | +9.58 | -172 |

## Does the pair close?

At the drawn angle, the gap is the minimum signed radial separation with the arm held as drawn. Negative means the traced lines cut into each other. The last column gives the largest change over the revolution if the test uses only the short end face or a different roller sampling.

| Cam | Follower | Constraint | Pivot px | Gap px at 72° | Limit ° at 72° | Max face effect ° |
| --- | --- | --- | --- | --- | --- | --- |
| 7A | 7L1 | minimum | [6684.7, 6228.4] | 0.973 | -0.054 | 0.368 |
| 8A | 7L2 | maximum | [6684.7, 6228.4] | 0.139 | 0.008 | 0.678 |
| 15A | 2V1 | minimum | [6002.71, 2987.14] | 0.9 | -0.045 | 0.287 |
| 16A | 2V2 | maximum | [6002.71, 2987.14] | -0.103 | -0.006 | 0.465 |

The difference between maximum and minimum permitted rocker angle is the available angular slack. A negative value means that the two traced surfaces cannot both be obeyed by a rigid follower. Small crossings could come from the line widths, the scan, or the choice of working edges. No averaging or collision correction was applied.

| Pair | Min ° | Median ° | Max ° | Min at main ° | Max at main ° |
| --- | --- | --- | --- | --- | --- |
| 7A / 8A | -0.547 | 0.363 | 1.26 | 69.4 | 7.3 |
| 15A / 16A | -0.329 | 0.127 | 0.997 | 169.8 | 186.4 |

The largest lock crossing is near the first requested entry. Following only the short 7L2 face would change the 8A limit by up to 0.68° of rocker angle. The adjoining side can touch a ramp first. The small crossings and the roughly 1° of slack on some leaving strokes make a single exact lock trajectory unjustified.

## Samples in the two windows

Each column is a signed rocker limit in degrees. The two limits in each pair enclose possible motion when they are in order. The JSON windows include every 0.1° sample, including both endpoints.

| Main ° | 7A | 8A | 15A | 16A |
| --- | --- | --- | --- | --- |
| 68 | -7.07 | -6.78 | +0.01 | +0.41 |
| 69 | -5.42 | -5.86 | +0.01 | +0.37 |
| 70 | -3.58 | -3.97 | -0.00 | +0.38 |
| 71 | -1.74 | -1.94 | -0.01 | +0.35 |
| 72 | -0.05 | +0.01 | -0.04 | -0.01 |
| 73 | +0.02 | +0.19 | -1.42 | -1.10 |
| 74 | +0.02 | +0.37 | -2.83 | -2.25 |
| 75 | +0.02 | +0.39 | -4.17 | -3.44 |
| 76 | +0.01 | +0.38 | -5.45 | -4.68 |
| 77 | +0.00 | +0.38 | -6.71 | -5.96 |
| 78 | +0.01 | +0.38 | -7.94 | -7.28 |
| 79 | +0.01 | +0.40 | -9.11 | -8.63 |
| 80 | +0.01 | +0.41 | -9.17 | -9.03 |
| 174 | -7.16 | -6.66 | -9.01 | -9.31 |
| 175 | -7.13 | -6.67 | -9.00 | -9.31 |
| 176 | -7.15 | -6.65 | -9.02 | -9.32 |
| 177 | -5.30 | -5.61 | -9.03 | -9.31 |
| 178 | -3.46 | -3.71 | -9.00 | -9.29 |
| 179 | -1.63 | -1.68 | -8.98 | -9.30 |
| 180 | -0.07 | +0.48 | -9.02 | -9.16 |
| 181 | -0.05 | +0.47 | -8.28 | -7.92 |
| 182 | -0.05 | +0.47 | -6.91 | -6.52 |
| 183 | -0.05 | +0.45 | -5.52 | -5.13 |
| 184 | -0.05 | +0.46 | -4.18 | -3.71 |
| 185 | -0.05 | +0.47 | -2.89 | -2.22 |
| 186 | -1.46 | -0.69 | -1.58 | -0.62 |
| 187 | -3.52 | -2.49 | -0.31 | +0.14 |

## How to read the measurements

[F/385/1](../../drawings/f385-1-timing-diagram-notation-of-units.jpg) gives the position of the separate cam plans as the end of unit ten in the note at (3330,953)–(4470,1532). With 50 units in a turn, unit i occupies (i−1) × 7.2° to i × 7.2°. This fixes the drawing at **72°**. I followed the shaft arrow at B and used the F rows for comparison only.

The scan is 11074 × 8132 px. Pixel centres start at upper left, x right and y down. Sheet angles run clockwise from +x about B at [7718.44, 4315.6]. I fitted a straight line to the thirteen inch marks from x 3974.87 to 7508.11 at y 250–675. Scale is 294.35 ± 1.5 px per paper inch. The ruler calibrates paper distances. The drawing and paper may be distorted, so the contact test stays in scan coordinates.

The cam profiles use radial ink sections at 0.1° spacing and 0.5 px radial sampling. I followed the labelled branches across intersections, estimated centres across the dark strokes, rejected jumps, filled interrupted stretches and lightly smoothed the samples. In profiles the ink_centroid_accepted flag separates local ink measurements from interpolated positions. An accepted centroid can still lie on a shared line. Allow about ±1.6 px on clear rims, about 3–6 px across broken or mixed stretches and more where a hidden join is conjectural. The uncertainty on each part is a reading allowance. It does not bound a wrong line assignment.

For main angle p, rotate each sampled follower position clockwise by its trial swing around its own pivot. Evaluate its distance from B minus the rim radius at the point's sheet bearing **plus p − 72°**, modulo 360°. This maps the point back onto the drawn cam. Solve for zero minimum gap by bisection separately on each side of the rocker. Arm segments were sampled at intervals no greater than 2.8 px around the working end, with nearby side edges included. The roller on A/168 uses a 0.5° angular grid. I screened candidate points against the limits from the short faces, then checked against the wider outline at 1° main increments and 0.2° in the two windows. The separate check changes the worst radial residual by less than 0.3 px on the samples tested. That checks the numerical sampling only.

Use the median of adjacent dwells as the stroke endpoints. The table extends the measured 5–95% crossing interval by one eighteenth at either end. This is a comparable estimate of motion limits for rounded corners. Read the main intervals to about 0.5–1° where both faces agree, with larger uncertainty on conflicting edges. Decimal places preserve the numerical comparison. In the JSON, profiles are indexed by sheet bearing and contact tracks by main phase, both starting at zero. The point arrays close by repeating the first vertex. Each edge tag describes the segment starting at the corresponding vertex.

**Metal and gaps.** On each cam the metal is on the B side of the rim, except for the shaft interface. Leave the space between superposed outlines unfilled when separating the parts. The contact ends and arms are solid between their two sides, with the space behind each concavity open. Close their roots at the boss. The boss surrounds a separate shaft. The roller body encircles its pin and the bar lies between its parallel ink lines. Hidden strokes continue behind other parts. An artificial join at a broken view carries no evidence of an end wall. The notes and edge tags in parts give the local exceptions. The labels field gives bounding boxes in the original scan.

## Registered tracings

![Arms and pivots](cams-locks-arms.png)

![7A and 8A on the scan](cams-locks-7A-8A.png)

### 7A on 7L1

Sheet bearings below are distinct from the main-shaft times. Rise and fall refer to radius in the direction of increasing sheet bearing.

| Change | Sheet ° | Following dwell ° | Median r px | Dwell range px |
| --- | --- | --- | --- | --- |
| rise | 14.34–18.04 | 18.04–20.17 | 1912.05 | 1911.42–1912.37 |
| fall | 20.17–23.59 | 23.59–86.30 | 1770.3 | 1768.65–1773.83 |
| rise | 86.30–90.07 | 90.07–128.31 | 1912.36 | 1909.86–1912.94 |
| fall | 128.31–131.71 | 131.71–194.20 | 1771.39 | 1767.43–1773.60 |
| rise | 194.20–197.98 | 197.98–200.28 | 1909.75 | 1908.88–1909.92 |
| fall | 200.28–203.71 | 203.71–266.62 | 1770.3 | 1768.29–1776.43 |
| rise | 266.62–270.35 | 270.35–272.47 | 1912.5 | 1911.70–1912.60 |
| fall | 272.47–275.81 | 275.81–14.34 | 1775.99 | 1773.15–1778.91 |

| Sheet ° | Ink | Basis for following this rim |
| --- | --- | --- |
| 0.00–14.40 | dashed | Fine dotted circle, 1776 px. |
| 14.40–23.60 | dashed | A7 on the right, two short dashed ramps to one narrow common crest. |
| 23.60–86.30 | dashed | Continue behind the shallower 8A recess. |
| 86.30–90.10 | dashed | A7 above the 7L1 nose. Rising line behind other cams. |
| 90.10–128.30 | shared | Broad outer land. Continuous high arc shared with 8A and 15A. |
| 128.30–131.70 | dashed | Short dashes inward to deeper dotted circle. |
| 131.70–194.20 | dashed | Below the termination of the 8A recess. Cross the solid 15A ramp. |
| 194.20–203.80 | dashed | A7 at left. Short dashed rise and fall between dotted base and outer land. |
| 203.80–266.60 | dashed | Below 8A beside 2V2, keep the dotted circle. |
| 266.60–275.80 | dashed | A7 at top beside A8. Short crest and two ramps. |
| 275.80–360.00 | dashed | Dotted circle crosses 15A then 16A. Continue past 8A recess. |

### 8A on 7L2

Sheet bearings below are distinct from the main-shaft times. Rise and fall refer to radius in the direction of increasing sheet bearing.

| Change | Sheet ° | Following dwell ° | Median r px | Dwell range px |
| --- | --- | --- | --- | --- |
| fall | 68.40–71.59 | 71.59–79.94 | 1782.59 | 1781.87–1783.90 |
| rise | 79.94–83.84 | 83.84–140.41 | 1912.43 | 1909.66–1913.68 |
| fall | 140.41–143.55 | 143.55–187.79 | 1784.69 | 1782.86–1793.13 |
| rise | 187.79–191.80 | 191.80–248.33 | 1910.14 | 1908.37–1911.56 |
| fall | 248.33–251.53 | 251.53–259.82 | 1784.35 | 1784.06–1785.32 |
| rise | 259.82–263.87 | 263.87–320.40 | 1913.76 | 1910.89–1914.76 |
| fall | 320.40–323.53 | 323.53–331.73 | 1787.44 | 1786.74–1788.32 |
| rise | 331.73–335.68 | 335.68–68.40 | 1911.47 | 1908.28–1915.35 |

| Sheet ° | Ink | Basis for following this rim |
| --- | --- | --- |
| 0.00–68.40 | shared | Outer high except where the A8 dips peel away. A8 below A7 on lower right. |
| 68.40–83.90 | dashed | Short dip marked A8, 1783 bottom above 7A low. |
| 83.90–140.40 | shared | High over tip of 7L1, shares outer arc. |
| 140.40–143.55 | dashed | A8 beside 7L2, follow the lower radial branch of the close double line. The higher one belongs to the follower. |
| 143.55–187.80 | dashed | Wide notch, long dashes between 7A low and outer high. |
| 187.80–191.85 | dashed | Across solid 15A by e. Do not follow 2V1. |
| 191.85–248.30 | shared | High at upper left, hidden under 2V2. |
| 248.30–263.90 | dashed | A8 at top. Follow short recess behind a and across 16A rise. |
| 263.90–320.30 | shared | Upper right high. |
| 320.30–335.85 | dashed | A8 on right. Last short recess. |
| 335.85–360.00 | shared | Shared high across zero. |

![15A and 16A on the scan](cams-locks-15A-16A.png)

### 15A on 2V1

Sheet bearings below are distinct from the main-shaft times. Rise and fall refer to radius in the direction of increasing sheet bearing.

| Change | Sheet ° | Following dwell ° | Median r px | Dwell range px |
| --- | --- | --- | --- | --- |
| fall | 186.18–193.11 | 193.11–297.77 | 1728.58 | 1726.60–1731.93 |
| rise | 297.77–304.95 | 304.95–186.18 | 1912.31 | 1908.28–1915.50 |

| Sheet ° | Ink | Basis for following this rim |
| --- | --- | --- |
| 0.00–186.15 | shared | A15 high beside e. Remain high when 8A drops behind 2V1. |
| 186.15–193.20 | solid | Straight slant from the end of 2V1 face, through 8A rise to lowest radius. Shares direction with short end of arm. Do not start at the shoulder around 189. |
| 193.20–297.80 | dashed | A15 long dashes on inner arc, inside fine 16A. |
| 297.80–305.00 | dashed | A15 arrow near top right. Climb through 7A to common high. |
| 305.00–360.00 | shared | Outer ring with 16A then 8A. |

### 16A on 2V2

Sheet bearings below are distinct from the main-shaft times. Rise and fall refer to radius in the direction of increasing sheet bearing.

| Change | Sheet ° | Following dwell ° | Median r px | Dwell range px |
| --- | --- | --- | --- | --- |
| rise | 245.45–253.48 | 253.48–351.24 | 1914.15 | 1910.50–1915.50 |
| fall | 351.24–357.50 | 357.50–245.45 | 1743.63 | 1741.42–1747.38 |

| Sheet ° | Ink | Basis for following this rim |
| --- | --- | --- |
| 0.00–245.45 | solid | Fine continuous inner ring. At 2a it turns outward above the 15A low. |
| 245.45–253.55 | solid | A16 at 2V2, diagonal crosses 8A dashes and projects onto a continuation of the face. |
| 253.55–351.35 | shared | Outer arc interrupted only by superposed markings. Remain high across 8A recess. |
| 351.35–357.30 | solid | Solid slope marked A16 on right. Cross dotted 7A to inner fine ring. |
| 357.30–360.00 | solid | Back to the continuous circle. |
