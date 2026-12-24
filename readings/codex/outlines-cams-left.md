# A/170 left · Even figure and warning followers

Independent reading for t-127. The drawn attitude is **72° on B**. At the two link pins I find about **854 px of rightward travel at PH** for giving off and **194 px at PK** for reset. The separate roller constraints give a range for each stroke. The small gap between the two warning strokes near 324° is visible on both constraints.

[Data and full outlines](outlines-cams-left.json) · [Crossing details](cams-left-crossings.png) · [Radius and contact plots](cams-left-limits.png) · [Warning rocker](cams-left-warning.png) · [Figure rocker](cams-left-figure.png)

| Driving rim | F/385/1 rows inclusive | B target | Measured B interval | Start, finish minus target | Measured duration |
|---|---|---|---|---|---|
| [26A](cams-left-26A.png) · 3F gives off | 27–35 | 187.2–252° | 186.69–250.13° | −0.51°, −1.87° | 63.44° |
| [25A](cams-left-25A.png) · 9F returns | 42–50 | 295.2–360° | 294.91–358.95° | −0.29°, −1.05° | 64.04° |
| [24A](cams-left-24A.png) · 8F resets | 42–45 | 295.2–324° | 294.85–322.09° | −0.35°, −1.91° | 27.24° |
| [23A](cams-left-23A.png) · 7F returns | 46–49 | 324–352.8° | 325.84–353.18° | +1.84°, +0.38° | 27.34° |

These are intersections of local tangents to the **roller limits**. Allow about ±0.5–1° on B at most ends and up to ±1.5° at the obscured or rounded joins. The hundredths support repeat calculations. The drawing does not resolve them physically. No profile, phase or pivot was moved to reduce timing errors.

The driven figure limits leave **44.78°** between giving off and return, against 43.2° on F. Return finishes about 1° before the end of row 50. The driven warning limits leave **3.75°** between reset and return, against zero on F. Reset ends early and return starts late. That separation is about half a unit. The chart below includes the retreating constraints as well.

![Radius against sheet bearing, rocker limits and angular clearance](cams-left-limits.png)

## Registration and measurements

I used the [original A/170 scan](../../drawings/a170-cams-circular-motion-even-axes.jpg), the [original F/385/1 scan](../../drawings/f385-1-timing-diagram-notation-of-units.jpg) and [Swade, chapter 7](../../documents/swade-2020-technical-description.pdf), especially printed pp. 159–163 and 170. Page numbers here are printed. Coordinates are full-sheet pixel centres, origin upper left, x right and y down. A/170 is 11522 × 7394 px. Bearing θ on a stationary sheet increases **clockwise from the rightward horizontal** through B. Intervals run forward through 0° when required.

- The F/385/1 note at (3330,953)–(4470,1532) sets the separate cam plans at the **end of the tenth unit**. Each of 50 units is 7.2°. Row n spans elapsed units n−1 to n. See even columns 3 and 5, lower half of F. The arrow at B points counterclockwise viewed from above. Main phase p therefore rotates the profile by 72° − p in sheet coordinates. Swade p. 163 uses 66° for the right-hand **sector** illustration with the museum timing and describes changes to the profiles. I have used F throughout this left-hand reading.
- The upper inch scale on A/170 spans x = 4037.86 to 7570.94 for 12 divisions, giving 294.42 px/in, or 294.34 from a fit to all 13 strokes. The metric endpoints differ by 3474.74 px over 30 cm, equivalent to 294.20 px/in. Paper conversion here uses 294.4 ± 1.5 px/in. The 1H to PH span of 2640.10 px over Swade’s 9 in gives 293.35 px/in as a separate design check. All fits use original pixels.
- I measured the circles by robust radial fits through dark stroke centres. Long sides use transverse ink centroids and straight-line fits. Two quadratic edges fit the neck at 9F, with about 0.3 px scatter. Circle and line fits typically scatter by 0.2–0.5 px. Allow ±1 px at clear circles, ±1.5 px at rims and ±2–4 px where strokes coincide or disappear. The assignment of a coincident stroke can remain uncertain even when its location is precise.
- For each cam, I inspected the ink unwrapped about B, following the same branch through crossings. I sampled every 0.1° and 0.5 px radially. I used local contrast, an ink-weighted centre near the selected peak, rejection of isolated excursions, interpolation across lost strokes and light angular smoothing (σ about 0.13°). Accepted radial samples out of 3600 were 3259, 2876, 3265 and 3549 for 23–26 respectively. The JSON includes the acceptance masks. The largest wholly interpolated stretch is about 2.1°. No nominal timing curve was used to generate the radii.
- Piece ends are intersections between the local median level and the fitted nearby slope. Nominally round parts retain their measured variation. For example, 23A’s high rim varies from 1905.6 to 1921.7 px across its 300° run. Forcing a perfect circle there would remove part of the observed rocker movement.

## Reading the metal

Each cam occupies its own height. From its perimeter **inward toward B** is cam metal out to the shaft boundary. Beyond that perimeter is clear of that cam. The evidence is the exterior tangency of all four large roller circles, the closures around B, and the way each profile continues through other levels. A line inside another profile can belong to a second complete cam. Cutting out the projected overlap would remove metal needed under the roller at other phases. B itself is shown as a circle with an arrow. No running fit follows from this convention.

The stack order in this view is 26A, 25A, 24A, 23A from top down. Swade pp. 159–161 identifies the roller pairs, the integral third arm and a 1.25 in separation within each pair for the forked extension. The plan does not fix plate thickness, roller width, separation reference faces or absolute z. On the drawing 7F and 9F pass under their arm ends, while 8F and 3F have dashed arm eyes behind them. The 8F rim also disappears locally under 26A.

| Feature | Centre x, y | Outer radius | Inner feature radius | Reading |
|---|---|---:|---:|---|
| B | 3419.50, 3974.79 | 218.51 | — | Cam shaft, fixed centre |
| K | 4055.13, 1739.16 | 189.76 | 132.72 | Warning pivot and boss |
| 1H | 2416.45, 6306.50 | 214.64 | 142.23 | Figure pivot and boss |
| 7F | 2888.60, 1903.03 | 227.30 | 167.58 / 64.34 | 23A, arm eye / plain pin |
| 8F | 4779.67, 2666.91 | 227.55 | 170.35 / 102.32 | 24A, eye / head |
| 9F | 1462.00, 4829.96 | 226.21 | 166.66 / 64.11 | 25A, eye / plain pin |
| 3F | 3955.24, 5451.76 | 227.11 | 170.38 / 102.36 | 26A, eye / head |
| PK | 3959.30, 2626.10 | 165.32 | 86.53 | Moving link pin on 3Z³ |
| PH | 1982.40, 3702.32 | 176.16 | 92.05 | Moving link pin on 6J¹ |

All dimensions in this table are px. PK and PH are local names. At 9F the little pin circle fits (1460.24,4831.18), about 2.1 px from the large ring centre. I retained both and used the rolling circle for contact. Head diameters do not establish shank sizes.

The **K frame** is continuous from 7F along 3Z¹ through the pivot to 3Z² and 8F. The short wedge of material between the two lines running down to the dashed PK eye is 3Z³. The acute space to its right under 3Z² is open. The **1H frame** follows 6J¹ to PH, branching through a curved neck to 9F, with 6J² extending to 3F. The opening between the two long arms is clear. The paired long sides and arcs that close around each pin establish which side is metal. The large roller rings include material inside them around the pins. The links are shown only as far as the zigzags on the left. Transverse fork marks are recorded separately. Their depths are unclear.

## Rim assignments

The table gives the radial geometry in increasing sheet bearing. High and low entries give median radius in px. Rise and fall refer to radius in the scan. Contact angles on the rotating machine are calculated separately.

| Cam | High | Fall | Low | Rise |
|---|---|---|---|---|
| 23A | 177.65–118.01° · 1913.52 | 118.01–145.63° | 145.63–150.42° · 1654.81 | 150.42–177.65° |
| 24A | 207.12–209.87° · 1906.93 | 209.87–237.71° | 237.71–180.01° · 1654.05 | 180.01–207.12° |
| 25A | 84.04–271.46° · 1910.06 | 271.46–332.58° | 332.58–20.99° · 1342.35 | 20.99–84.04° |
| 26A | 249.12–291.84° · 1912.69 | 291.84–354.78° | 354.78–186.50° · 1341.86 | 186.50–249.12° |

![Nine local checks on A/170](cams-left-crossings.png)

### [23A](cams-left-23A.png) · 7F · Warning return

| Clockwise θ | Stroke | Confidence | Evidence |
|---|---|---|---|
| 0–84.04° | solid | certain | A23 at right. Follow the outer continuous arc to where 25 joins from inside. |
| 84.04–118.01° | shared | probable | Same as 25 high. Both broken across 6J2 near 91–102. Assign the inward departure to the A23 mark in 6J1. |
| 118.01–145.63° | dashed | probable | A23 by the diagonal under 6J1. Short dashes fall in radius from the shared outside. Stop at the A24 level. The stroke going on inside that circle follows the shank. |
| 145.63–150.42° | shared | unclear | Short broken arc shared with 24 low. Only its entry and exit distinguish it. |
| 150.42–177.65° | dashed | probable | A23 on left. Broken slope returns to long high, through 9F arm in projection. |
| 177.65–207.12° | shared | probable | Continuous outer arc also 25, interrupted across the left link. |
| 207.12–209.87° | shared | unclear | Also 25 and short 24 crest. Single outside stroke. |
| 209.87–249.12° | shared | probable | 25 and 23 remain on outside. A28 appears at about 234.5. No distinct fifth line. |
| 249.12–271.46° | shared | probable | 26 joins 23 and 25. One continuous arc at 7F. |
| 271.46–291.84° | shared | probable | 25 peels inward, 26 still on outer arc with 23. |
| 291.84–299.3° | solid | probable | 26 leaves. Follow outer level toward 8F. |
| 299.3–323° | dashed | probable | Breaks at 3Z2 then dots through 8F and its slotted pin. Remains on the large circle. |
| 323–360° | solid | certain | Unbroken outside continues to A23 at right. |

### [24A](cams-left-24A.png) · 8F · Warning reset

| Clockwise θ | Stroke | Confidence | Evidence |
|---|---|---|---|
| 0–54.85° | solid | certain | A24 right on middle circle. Keep the level as 25 crosses it. |
| 54.85–145.63° | dashed | probable | Long dashes under 25 and short dots through 3F and arm. Same radius through 6J1. |
| 145.63–150.42° | shared | unclear | One broken circle for both the 23 trough and 24. |
| 150.42–180.01° | dashed | probable | Continue on middle radius after 23 diverges. Dashes open out approaching the left. |
| 180.01–207.12° | dashed | certain | A24 at upper left. Long dashes diverge from middle level toward outer. |
| 207.12–209.87° | shared | unclear | Two sets of dashes terminate on one solid 23 and 25 high arc. Crest width inferred. |
| 209.87–229.11° | dashed | probable | Down from short high through 4J. Hold the falling dashed slope at the crossing with fine solid 26. |
| 229.11–237.71° | dashed | probable | Shorter dashes continue inward after 26 crossing, land at the middle circle. |
| 237.71–299.35° | dashed | probable | Middle circle, fine dashes under 25 and 26, cuts 3Z3 and then 25. |
| 299.35–318.6° | dashed | probable | Longer dashes, close under 8F, meet falling 26. Avoid switching to the oblique. |
| 318.6–360° | solid | certain | Unbroken middle circle going to right A24. |

### [25A](cams-left-25A.png) · 9F · Figure return

| Clockwise θ | Stroke | Confidence | Evidence |
|---|---|---|---|
| 0–20.99° | shared | probable | Low circle also 26 until the outer departing line next to A25. |
| 20.99–54.85° | solid | certain | Separate rising edge, A25 at lower right. Cross middle A24. |
| 54.85–64.8° | solid | certain | Same slope beyond A24 toward 3F. |
| 64.8–71.2° | dashed | probable | Oblique dashes within 3F, not the circular roller boss. |
| 71.2–84.04° | solid | probable | Continue to the large arc at bottom. |
| 84.04–118.01° | shared | probable | Also 23 high, broken behind 6J2 near 91–102. |
| 118.01–120° | solid | probable | Remain on large radius as dashed 23 dives inward. |
| 120–129° | dashed | probable | Long dashes behind the lower portion of 6J1. |
| 129–177.65° | solid | probable | Continue outer level through 9F tangency. Local break behind the arm around 154–159. |
| 177.65–249.12° | shared | probable | Coincident 23. Broken behind horizontal link around 183–189. Also 24 near 207–210. A28 mark unexplained. |
| 249.12–271.46° | shared | probable | Joined also by rising 26. A25 beside the branch leaving the upper edge. |
| 271.46–299.35° | dashed | certain | A25 at top, broken falling stroke through 3Z3, continue through A24. |
| 299.35–332.58° | dashed | certain | A25 on right. Long dashes inside the fine A26 line lead to the low circle. |
| 332.58–354.78° | dashed | probable | Dashes continue along low circle until the solid 26 branch joins. |
| 354.78–360° | shared | probable | Unbroken low circle common with 26. |

### [26A](cams-left-26A.png) · 3F · Figure giving off

| Clockwise θ | Stroke | Confidence | Evidence |
|---|---|---|---|
| 0–20.99° | shared | probable | Inner low edge also 25. |
| 20.99–185.7° | solid | certain | A26 above 3F. Keep the innermost circle at the 25 departure, through 3F tangency and across 6J1. |
| 185.7–188.3° | inferred | unclear | Low to rise near PH. Short missing or mixed ink at shank transition. Intersection from neighbouring slopes. |
| 188.3–229.11° | solid | certain | Fine rising edge above PH beside A26. Cuts dashed 24. |
| 229.11–249.12° | solid | probable | Keep rising past 24 to the top. A28 sits in the adjacent space. |
| 249.12–271.46° | shared | probable | Single outer stroke with 23 and 25. |
| 271.46–291.84° | shared | probable | Remain with 23 when 25 falls away. |
| 291.84–311° | solid | certain | A26 above right. Follow fine inward slope from outer arc beside 3Z2. |
| 311–318.6° | solid | probable | Fine line across lip of 8F breaks its rim. Continue through meeting of 24 and 8F. |
| 318.6–354.78° | solid | certain | A26 on right. Continue oblique inside 24 until it lands on 25 low. |
| 354.78–360° | shared | probable | Low edge coincides with 25. |

### Where the ink leaves a choice

- At (2054,4910)–(1981,4792) I can see one broken middle arc. The two flanks of 23A lead to it. The uninterrupted oblique edge continuing through this area belongs to 6J¹. I cannot isolate two separate rims there.
- Near (1723,3107)–(1768,3025) the dashes of 24A end against the common outer arc. Its very short crest is inferred. A 24A line crossing calculated at about 207.5° within that arc would only measure the difference between two fits to the same ink.
- The upper-left inscription at (2230,2380)–(2415,2535) reads **A28** to me. It sits between the outer line shared by 23A and 25A and the fine rising 26A line. Swade pp. 159–160 places 28A in the sector pair at right. I have left the inscription unresolved. I cannot extract another closed cam from it.
- 26A’s corner beside PH is mixed with the end of 6J¹ and its pin construction. I used the incoming low circle and the continuing slope to bridge it. Near 8F I completed the missing part of the roller from its fitted circle. A transverse stroke of 3Z³ near the 24A crossing may be partly cam ink.
- At the four isolated crossings I followed 24A through each intersection. At 54.85° (4371,5326) the 25A rising line crosses it. At 229.11° (2288,2669) the 26A rising line crosses a broken 24A flank. At 299.35° (4231,2531) the broken 25A descending line cuts the middle circle. At 318.60° (4662,2880) the fine 26A descending line leaves the lip of 8F and cuts the middle circle. The directions and dash patterns on either side support that reading. The two close approaches of a roller edge and a cam edge do not define additional lobes.

## Roller limits and strokes

For each phase p in 0.1° steps I rotated the drawn roller centre around K or 1H by trial angle φ, positive clockwise. I then rotated this point around B by **p − 72° clockwise** to express it in the stationary cam outline. I solved for the outside position with nearest segment distance equal to the measured roller radius. Each roller gives a one-sided constraint. I checked the solutions again against all 3600 segments of each exported polygon. Maximum numerical residual was under 0.008 px. This measures solver and coordinate rounding error only.

| Rim | Bound on clockwise φ | Drawn signed gap, px | φ limit at 72° | Contact bearing at 72° | Full-cycle range of φ |
|---|---|---:|---:|---:|---|
| 23A · 7F | K minimum | −0.38 | +0.018° | 255.54° | −12.518 to +0.504° |
| 24A · 8F | K maximum | +1.90 | +0.093° | 315.96° | −12.083 to +0.394° |
| 25A · 9F | 1H maximum | +0.08 | +0.003° | 156.07° | −0.127 to +18.604° |
| 26A · 3F | 1H minimum | +0.59 | −0.019° | 69.97° | −0.158 to +18.652° |

The drawn gap uses φ = 0. The contact bearing uses each fitted limit. Positive gap means free space. Near the reversal I used local line intersections to avoid picking arbitrary thresholds on imperfect dwells. The sloping fit uses 2–6° into the stroke and the level fit uses 2–6° on the dwell side. For the very short warning reversal I used the median over 323.4–325.4°. Moving the sloping window between 1.2–5° and 2.8–7.8° changed the intersections by at most 0.21°. A roller can round a sharp corner or skip a concavity, so the precise first touch at an ink corner differs from the tangent estimate.

| Constraint | Outward phase on B | Back phase on B | Outward minus F start / end | Back minus F start / end |
|---|---|---|---|---|
| 25A · 9F | 187.97–249.77° | 294.91–358.95° | +0.77 / −2.23° | −0.29 / −1.05° |
| 26A · 3F | 186.69–250.13° | 294.67–358.18° | −0.51 / −1.87° | −0.53 / −1.82° |
| 23A · 7F | 295.30–323.02° | 325.84–353.18° | +0.10 / −0.98° | +1.84 / +0.38° |
| 24A · 8F | 294.85–322.09° | 326.65–354.52° | −0.35 / −1.91° | +2.65 / +1.72° |

In elapsed F units, the driving limits give 25.929–34.740 and 40.960–49.854 for the figure pair, 40.951–44.735 and 45.256–49.053 for the warning pair. The two independent warning limits each show a short pause, 2.82° on 23A and 4.56° on 24A. The actual change of loaded flank depends on play and load. A/170 alone does not specify a unique instant of transfer.

### Travel at the link pins

I took the difference of the median limit at the two ends of the stroke. The long home samples use 5–179° for 1H and 5–286° for K. The far samples use 255–290° for 1H and 323.4–325.4° for K. Rotating the measured pin about the same pivot gives endpoint differences in scan axes. These are rocker angles and pin displacements. The downstream racks and pinions determine shaft rotation.

| Constraint | Home → far φ | Rocker change | Pin Δx, Δy in px | Paper Δx |
|---|---|---:|---|---:|
| 25A · 9F | +0.002 → +18.576° | +18.574° | +852.12, −2.58 | +73.52 mm |
| 26A · 3F | −0.070 → +18.604° | +18.674° | +856.66, −2.93 | +73.91 mm |
| 23A · 7F | +0.113 → −12.476° | −12.589° | +195.62, −0.05 | +16.88 mm |
| 24A · 8F | +0.250 → −12.077° | −12.328° | +191.56, +0.85 | +16.53 mm |

**Giving off turns 1H clockwise. Reset turns K counterclockwise.** Both pins travel right on their arcs and left on return. The small y values compare endpoints only. I would carry about 18.6° and 12.5° respectively with at least ±0.2° reading uncertainty on stroke. The return reverses the corresponding displacement.

### Compatibility of the two limits

The signed angular interval at each phase is upper minus lower. Over a revolution the figure pair has minimum −0.160° at 188.9°, median +0.089°, maximum +0.381° at 242.7°. The warning pair has minimum −0.209° at 134.9°, median +0.168°, maximum +0.630° at 338.8°. The plot enlarges the moving windows, so the worst warning crossing falls outside its plotted interval. At negative values no single rigid φ clears both measured discs. The conflicts are small relative to stroke and comparable to several pixels on this sheet. They prevent a claim of exact conjugacy. The source cannot separate drafting variation, reproduction distortion, fitting error and intended play. I have left these discrepancies in the data.

## Data guide

- `parts` contains 33 closed outlines. For a cam, vertex i is at θ = 0.1i° around B, followed by a repeat of the first vertex. Each edge tag covers point i to i+1. Frame perimeters include their eye arcs. Separate details locate bosses, heads, pins and slots. Only the two partial links have conventional broken ends. A detail marked `join` can also close an eye or slot at its parent.
- `profiles` holds the measured radii, the ink acceptance mask, evidence intervals, median levels, and a simple centre-ray phase for comparison. That last phase ignores roller motion. The `labels` entries are full-sheet pixel boxes.
- `roller_check.tracks` stores both φ limits and contact bearings at every 0.1° of **main phase**, starting at 0°. Contact bearings are in the stationary scan frame. Use `radius_px` on each roller as the circular working radius. `phase_closest_to_rim_break_and_contact_azimuth_deg` gives the nearest sampled approach to each of the four physical rim transitions, ordered out start, out finish, back start, back finish.
