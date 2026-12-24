# A/170 · Even sector cams 27A and 28A

Independent reading for t-127. The evidence is the right-hand plan on [A/170, 30 October 1847](../../drawings/a170-cams-circular-motion-even-axes.jpg) and chapter 7 of [Swade’s Technical Description](../../documents/swade-2020-technical-description.pdf), printed pp. 157–170. The comparison phases are the supplied 337 X 21 intervals also discussed on p. 163. I fitted to the scan before evaluating any timing. No cam was rephased, rescaled or trimmed to make it work.

[Closed outlines and radial data](outlines-cams.json) · [27A](cams-27A.png) · [28A](cams-28A.png) · [Frame and link](cams-frame.png) · [Joint details](cams-joints.png) · [Scale](cams-scale.png) · [Profiles and roller checks](cams-profiles.png)

**The outer boundary of each disc runs around B.** The two outlines are projections of plates at different heights. From the shaft outwards to the smaller radius, both plates have material in their respective planes. Between radii, only the larger plate does. Beyond the larger one is clear of both. The thin crescent between the two curves is not the whole cam. At the left and bottom shared arcs, two rims project onto one stroke.

**Timing check.** Registered to the pictured 66° attitude following Swade, the active roller limits give a return near **0.7–64.2°** and restore near **288.8–352.2°**. Both take about 63.5° of shaft rotation. The supplied strokes each take 60°. The difference survives any common shift of the phase origin. A small apparent conflict around 291.6° is comparable to the measurement uncertainty. The trace alone cannot certify clearance.

## 1. Scale and coordinates

The full JPEG is 11522 × 7394. The upper left pixel centre is (0, 0), x increases right and y down. Bearings start at sheet right and increase clockwise. All coordinates and all `parts.*.px` lists use that original frame. B’s ink arrow shows physical cam rotation **counterclockwise** from above. P is my name for the moving link pin.

| Scale check | Measurement | Result |
|---|---|---|
| Inverted inch edge above sheet, [4000,487,7600,576] | 12 to 0 ticks at x 4037.86 and 7570.94 | 3533.08 / 12 = 294.42 px/in |
| Same edge, all 13 full-inch ticks | linear regression of tick centres on index | 294.34 px/in |
| Centimetre edge, [4010,245,7580,318] | 0 to 30 cm at x 4066.64 and 7541.38 | 294.19 px/in end to end, 294.48 by regression |
| Pivot I to P | 2693.72 px, associated with 9.3125 in on A/159 by Swade p. 161 | 289.26 px per implied design inch |

I measured dark tick centres against a local background across a horizontal strip on each edge. Use **294.4 px per paper inch** (about 11.59 px/mm), allowing about ±1.5 px/in for the long-span scale. Individual marked inches range from 288.0 to 300.1 px. The ruler sits above the page and only directly calibrates the horizontal direction there. It cannot remove local distortion, shrinkage or different drawing scales.

I–P gives **9.150 paper inches**, 1.75% shorter than the dimension in the prose. Page 161 refers to A/159 and uses another part identifier. If that design length controls, use the separate 289.26 factor explicitly. There is no such dimension written beside the right-hand A/170 plan. I have not reconciled the scales by stretching a profile.

## 2. Ink, axes and solid sides

| Feature | Centre (x, y) px | Fitted radii px | Reading |
|---|---|---|---|
| B | 8837.90, 3958.30 | 219.64 | Fixed centre, rotating shaft. Ink centre and shaft circle agree. |
| I | 6527.80, 2890.40 | 215.83 / 142.98 | Fixed pivot of one rocker. The small hooked letter looks like J but matches the I row of the index. |
| 1F, reaches 27A | 8041.20, 1971.60 | 226.03 / 167.21 / 64.49 | Roller rim, arm end and visible pin. |
| 2F, reaches 28A | 7340.10, 4457.50 | 226.47 / 167.32 / 102.13 | Roller rim, hidden arm end and slotted head. |
| P | 6970.75, 5547.45 | 176.43 / 102.37 | Moving fork eye and slotted head. |

Centres and circular radii are generally good to about 1 px, large arc and roller tangency details to 2–3 px. I used robust circle fits to local dark-line centres. For B and the two roller outlines the JSON also retains a small second harmonic in the fitted radius to follow the scan, under 0.9 px amplitude. The roller-contact calculation uses separate round wheel fits. The inner circles identify visible interfaces. The slot edges run across the head only and give no through-hole diameter.

| Trace | Metal point | Clear of this part | Evidence and extent |
|---|---|---|---|
| 27A, lower | (9800,3958) | (10820,3958) | The A27 references at upper left, right and lower left identify the long outer arc. Its descending-radius flank continues dashed behind 2F. Follow it through the common low arc then up to 1F. Material lies toward B. |
| 28A, upper | (9800,3958) | (10410,3958) | The same metal point is inside both. The second point is above metal of 27A only. A28 labels the small-radius top/left and the bulge to the common bottom arc. 28A runs past 2F on its solid inner-radius edge. |
| 1F | (8240,1972) | (8290,2010) | Metal inward of the 226 px rolling rim around its centre. South-west rim is dashed behind 8X¹. Solid 167 px shoulder joins the tapered limb. |
| 2F | (7340,4259) | (7340,4202) | Continuous outer rolling rim. Dashed 167 px arc belongs to the branch below. The other dashed curve passes across the roller and continues as 27A. |
| 8X¹ and 8X² | (7174,2475), (6682,3820) | (7200,3050), (6900,3800) | Solid between paired limb edges. Both pairs spring from I. Air between the two branches. The branch at (7057,4560) is curved on both sides, with open space at (7050,4730). |
| Link | (6270,5549) | (6270,5390) | Solid between the two long horizontal strokes. Both stop at the fork outline. The torn stroke at the left truncates the view. |

The JSON closes each perimeter with an exact copy of the first point. `edges[i]` describes the segment to point i+1. The six primary objects are `27A`, `28A`, `1F`, `2F`, `follower_frame` and `link_visible`. The two cam profiles enclose B. Treat `B_shaft` as the separate central interface if separating plates and shaft. The detail and recess entries record boundaries already on those objects. The arm is a single closed silhouette with eye joins, curved neck, shank and fork. Long rails were fitted to transverse ink centroids, with a robust line fit and two quadratic fits on the short bowed edges. Intersections with the fitted bosses give the twelve principal joins in `corner_px`.

The visible link edge meets the eye near (6826.32,5446.12) and (6823.38,5644.46). The shared eye arc closes the **visible** region. `link_to_pin_proxy` separately extends the link to P for registration, using guessed edges. The bar continues left beyond the drawing break. Neither the far pin nor a fixed guide is on this view. The framing guides the downstream rack (pp. 157–158). P itself rocks on a 2693.72 px radius about I. Its y would change by about 37 px on the way through vertical. Forcing P into a horizontal slide would change the mechanism.

## 3. Stack and action

**28A above 27A**, certain by the stack order on pp. 159–160. The drawn 1F near the top of the page is on the lower track. The lower-left 2F runs on the upper track. The interruptions at their respective eyes support this reading. The upper cam covers the lower except where 27A projects outside it. Swade gives **0.75 in separation** for the pair (p. 161), about 221 px at ruler scale for comparison only. The plan has no z scale, absolute elevations, thicknesses or section. The reference faces for that spacing are unclear here. The drive link pin is outside the largest sweep. The arm pair and drive extension share a working plane, with the two rollers reaching their respective tracks (pp. 159–161). The separate vertical-motion stacking rule on p. 170 concerns other mechanisms.

The pictured near-contact on 27A is at about (8124,2182). At 2F the nearest 28A ink is near (7557,4382). Using the rounded fits, nominal normal gaps are −0.25 and +2.88 px respectively. The former is indistinguishable from contact. As 28A rises against 2F the frame rocks clockwise in this plan and P goes left, restoring the even sector drive. The 27A rise acts on 1F, returning the frame counterclockwise and P to the right. A swing of about 18.3° would move P left by roughly 857 px. This is the follower angle. Swade's 84° on p. 161 is the downstream restoring-arm swing.

## 4. Radius against angle

I sampled the local ink darkness along rays every 0.1° from B, at 0.5 px radial spacing. Sparse observed points along each limb selected the appropriate peak among the two profiles, the roller marks and the lettering. Around that peak I measured a weighted line centre, rejected local outliers and interpolated across interruptions. A light angular smoothing (σ 0.13°) suppresses scan noise. I retained the small departures from circularity. No constraint used the expected dwell radii, phase schedule or opposite cam shape to generate a missing flank.

The JSON gives 3600 radii per cam at θ = 0.1° × index and the corresponding Cartesian trace. A local constant and a linear fit to the adjacent sloping part of each flank give these break estimates. I used the median roughly 1–4° into each flat and a line roughly 1–4° into each ramp. Moving these fit windows changes the intersections by a few tenths of a degree. Allow **±0.6°** for the measured breaks, more if a different interpretation of a rounded corner is used. Values crossing zero continue clockwise.

| Cam | Paper bearing θ | Span | Radius from B, px | Approximate main phase on the fixed centre ray |
|---|---|---|---|---|
| 27A | 247.18→111.40° | 224.23° | high, median 1915.77, range 1911.53–1918.86 | 65.03→289.26° |
| 27A | 111.40→172.08° | 60.67° | falling | 289.26→349.93° |
| 27A | 172.08→184.64° | 12.57° | low, median 1347.51, range 1347.14–1348.19 | 349.93→2.50° |
| 27A | 184.64→247.18° | 62.53° | rising | 2.50→65.03° |
| 28A | 158.42→26.19° | 227.77° | low, median 1345.44, range 1342.96–1349.53 | 62.85→290.63° |
| 28A | 26.19→88.73° | 62.54° | rising | 290.63→353.17° |
| 28A | 88.73→95.24° | 6.50° | high, median 1913.36, range 1912.08–1913.73 | 353.17→359.67° |
| 28A | 95.24→158.42° | 63.18° | falling | 359.67→62.85° |

The short **high** arc of 28A lies on the long high arc of 27A at the bottom. The short **low** arc of 27A lies on the long low arc of 28A at the left. Both coincide in projection. A flat radius here means a drawn dwell with small residual runout. The ramps were traced independently.

### Radius samples

| θ | 27A px | 28A px | θ | 27A px | 28A px |
|---|---|---|---|---|---|
| 0° | 1916.9 | 1344.6 | 180° | 1347.2 | 1347.2 |
| 15° | 1915.9 | 1344.2 | 195° | 1446.2 | 1346.2 |
| 30° | 1914.5 | 1381.8 | 210° | 1582.9 | 1345.0 |
| 45° | 1913.0 | 1522.6 | 225° | 1715.4 | 1343.2 |
| 60° | 1913.4 | 1655.6 | 240° | 1844.8 | 1343.5 |
| 75° | 1911.7 | 1784.5 | 255° | 1915.1 | 1343.9 |
| 90° | 1913.4 | 1913.4 | 270° | 1915.8 | 1345.2 |
| 105° | 1915.8 | 1815.6 | 285° | 1916.8 | 1345.6 |
| 120° | 1830.7 | 1675.3 | 300° | 1918.4 | 1346.0 |
| 135° | 1696.3 | 1542.3 | 315° | 1917.2 | 1347.2 |
| 150° | 1558.4 | 1416.4 | 330° | 1917.3 | 1347.0 |
| 165° | 1416.3 | 1347.9 | 345° | 1917.2 | 1345.9 |

## 5. Roller check against 337 X 21

The paper bearing of 1F from B is 248.148°, that of 2F is 161.567°. For a stationary centre at bearing β, the cam ray passing it at main phase p is θ = β + p − 66° modulo 360°. The final column of the preceding table uses this simple conversion. It is only a first check. A finite roller touches the flank away from that ray and its centre moves as the follower turns.

For the second check I used the actual two arms I–1F = 1770.47 px and I–2F = 1765.12 px. At each 0.1° main-shaft step I rotated each roller centre about I, transformed it into cam coordinates and solved for the outside position at which the shortest distance to the rim equals 226.05 or 226.50 px. Each roller was solved independently on the working branch about the pictured attitude. I checked the exported contacts against all segments of the exported profiles at 0.5° spacing. The largest numerical distance residual was below 0.01 px. That checks the computation, while the much larger physical uncertainty remains.

With clockwise frame movement positive, 27A sets an **upper** angle limit, 28A a **lower** limit. I intersected lines fitted locally to each limiting angle's dwell and moving intervals, excluding the immediate corner. Allow approximately ±1° on these effective breaks, plus any common error in identifying the original pictured phase with modern 66°. These are contact limits, not a unique solution for a loose follower.

| Interval | 337 X 21 | Measured 27A limit | Measured 28A limit |
|---|---|---|---|
| Return | 6–66°, 60° | **0.70–64.23°, 63.53°** | 0.54–64.06°, 63.52° |
| Long dwell | 66–294°, 228° | 64.23–290.09°, 225.86° | 64.06–288.83°, 224.77° |
| Restore | 294–354°, 60° | 290.09–351.41°, 61.32° | **288.83–352.23°, 63.40°** |
| Short dwell | 354–6°, 12° | 351.41–0.70°, 9.29° | 352.23–0.54°, 8.31° |

Taking each **driving** rise in turn, the measured return starts about 5.3° early and ends 1.8° early. The restore starts about 5.2° early and ends 1.8° early. The gaps between active rises are about 224.6° and 8.5°. Swade pp. 162–163 says the modern cam profiles were worked back from required motions, visually compared to the old drawings, and the timing windows shortened for locking. This offers context for the differences. I did not edit the ink to eliminate them.

**Conjugacy check.** The most negative upper-minus-lower difference is −0.081° of frame angle near shaft phase 291.6°. The calculated conflict runs about 290.2–293.3°. That minimum corresponds to about 2.5 px at the roller centres, comparable to centre, ink and scan errors taken together. At 341.5° the positive separation reaches about 0.698°, around 21.5 px of roller-centre motion. The latter is substantial. The nominal drawings allow more than one position there. Neither value should be used directly as a machining clearance. [The lower graph](cams-profiles.png) displays this difference. The JSON gives both limiting positions and contact bearings at 0.5° spacing.

## 6. Unsettled points and discrepancies

- The ruler measures the photographed drawing. The discrepancy with the 9.3125 in figure on p. 161 cannot be assigned uniquely to scale, reproduction, draughting or revision.
- At the two shared arcs only one stroke can be measured. Behind 2F the hidden 27A flank has intermittent dashes. The frame branch behind 2F and 1F’s obscured rim are also partly reconstructed. The nearby labels and continuity constrain the assignment much better than the hidden clearances.
- The true bore and bolt shank sizes, fork depth, cam thicknesses, roller widths, axial assembly dimensions, hidden end of the link, omitted link length and downstream guide position are unresolved. A/170 supplies no fixed rack-guide coordinates here.
- The lettered arms appear as 8X¹ and 8X² in this plan and its index. Swade uses 7W identifiers when discussing A/159. Page 162 points to A/170 left for the sector restore, whereas the sector caption, drawing and pp. 159, 163 put it on the right.
- Page 163 gives the illustrated orientation as the return end at 66°. A high-radius arc by itself cannot define that datum precisely. The same page describes a further 294° without rotation, yet the given restore begins at 294°, only 228° after 66°. It also associates even sector engagement with odd-to-even giving. I used the explicit intervals requested for the comparison and retained the discrepancy.
- No speed law, initial keyway indexing or measured tolerance follows from the trace. The small negative gap and larger free interval need checking against the intended manufactured geometry if this is to become a positive-drive mechanism. Both remain in the data.
