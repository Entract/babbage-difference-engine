# A/171 · Plan outlines for t-125

Independent tracing of the [original scan](../../drawings/a171-addition-carriage-driving-axes.jpg). The [coordinate file](outlines.json) contains the full closed polylines, the major corners, a reading uncertainty for each trace and the evidence for each edge. All coordinates are in the 11,154 × 8,148 source raster. The upper left pixel centre is (0, 0), x increases rightward and y downward. Positive rotation is clockwise on the page.

## Four checks from the outlines

### A. Spacing of the V bottoms

I used the intersection of each pair of short flanks, at the end of the V nearest W. The beak occupies V1. Its own independently fitted tip is (2190.82, 4877.47), within 0.25 px of the V1 intersection. [Head and beak overlay](outline-head.png)

| Seat | Bottom (x, y) | Radius from W | Bearing clockwise from left | Separation from previous seat |
|---|---|---:|---:|---:|
| V1 | 2191.06, 4877.43 | 550.15 | +16.119° | — |
| V2 | 2181.08, 4920.18 | 549.62 | +11.544° | **4.58° ± 0.32°** |
| V3 | 2169.50, 5036.29 | 550.11 | −0.637° | **12.18° ± 0.24°** |
| V4 | 2183.62, 5142.82 | 547.67 | −11.870° | **11.23° ± 0.24°** |

Looking down the list, the stationary radii turn counterclockwise. To bring the next bottom to the original beak bearing requires clockwise rotation of the lever. Cumulative separations from V1 are 4.58°, 16.76° and 27.99°. I retained the unequal intervals and radii.

### B. Pad rotation relative to the solid pad

Each dotted perimeter was fitted separately in page coordinates. I rotated that trace back about W, minimizing the robust distance to the solid pad boundary. I used the visible lower portion below y = 4650 for the first copy to avoid using a reconstructed bevel as evidence. There was no free translation, change of scale or constraint to the seat angles. [Solid pad and four positions](outline-poses.png)

| Dotted copy, top to bottom | Lower left point (x, y) | Clockwise from solid | Median and 90th percentile mismatch after rotation, px |
|---|---|---:|---:|
| 1 | 3330.74, 4784.13 | **4.66° ± 0.20°** | 0.47 / 1.11 |
| 2 | 3366.92, 4916.12 | **16.66° ± 0.20°** | 0.55 / 1.61 |
| 3 | 3379.82, 5046.05 | **28.12° ± 0.22°** | 0.32 / 2.28 |
| 4 | 3342.57, 5236.54 | **44.87° ± 0.25°** | 0.36 / 2.39 |

The first three agree with the cumulative V spacings within reading uncertainty. The fourth lies another 16.75° clockwise from copy 3. No extra notch was assumed. The residuals in this table measure differences between drawings of the pad after registration. They include differences in the drawn shapes.

### C. L1 centring

**Centred to the resolution of this drawing.** The point estimate is **0.095° clockwise** of the local tooth gap bisector, about **0.93 px toward the upper tooth** at the tip. I would quote **+0.10° ± 0.18°**. The sign of a real offset is unresolved. [Wedge and tooth gap](outline-lock.png)

The two bevel fits meet at (2167.81, 5996.48). A circle about F through this point has radius 559.50 px. It cuts the fitted facing flanks at (2170.61, 5975.71) and (2165.65, 6019.19). Their bearings clockwise from left are 8.748° and 4.265°. Their midpoint is 6.506° and the tip bears 6.601°. Using the two root corners gives +0.097° as a check. This test uses the local gap at the tip radius, independent of any nominal tooth pitch or blade centreline.

### D. Claw to outer nib

**20.1 ± 3 px** in plan. The closest point on the claw is the corner at (2457.51, 5609.13). Its perpendicular falls inside the nib flank from (2437.23, 5614.78) to (2455.50, 5643.47), at (2440.52, 5619.95). The segment minimum is 20.14 px. Testing only corner pairs would overestimate it. [Enlarged gap with endpoints](outline-gap.png) · [Claw and both horns](outline-horns.png)

I tested the complete closed polylines, including the dashed tip. The nearest external nib is the small projection just left and below the claw. The tooth extending behind the claw and the internal nib belong to other outlines. The gap is a projected distance between ink centres at the drawn position. The sheet alone gives no tolerance on working clearance.

## Fitting and limits

I sampled greyscale profiles normal to the ink at about one pixel intervals, estimated each stroke centre from its dark core and fitted straight edges with robust regression. On curves I started with circular arcs, fitted smooth normal corrections where the sweep departed from a circle and joined adjacent fits at their intersections or tangencies. I fitted ring radii from radial dark strokes with robust rejection of crossing lines. I used the plan's fitted W and F centres throughout.

| Reference | Centre (x, y) | Radii in px | Reading allowance |
|---|---|---|---|
| W | 2719.58, 5030.17 | 147.57, 185.84, 215.50 | ±1 px |
| C | 3092.10, 4308.50 | 133.84 shaft, 187.58 collar | ±0.8 px |
| Left wheel F | 2723.60, 6060.80 | 460.53 and 496.03 on barrel, 551.5 at root | ±1.5 px |
| Detent | 2089.10, 5141.18 | 38.63 and 61.25 | ±0.8 px |
| Support slot end | 2005.07, 5381.66 | 25.5 | ±1.5 px |

The larger partial arc near the detent has radius about 82.2 ± 2 px. I assigned it provisionally to the support lug. The dashed circle of radius about 43.4 px at the slot end is concentric with the smaller one. The straight slot sides align with the smaller radius.

Curve sampling targets less than 0.3 px sag on the starting circles, with points at most about 15 px apart on corrected sweeps. In a repeat pass across solid segments, the median absolute displacement from the local ink centre was 0.14 px, the 95th percentile 0.68 px and the 99th 1.31 px. This is a fit check on the same scan, with some shared outlines counted twice. Crossing strokes, joined lines at the upper left of the bridge and small patches covered by writing prevent a blanket 1.5 px accuracy claim. I narrowed the sampling strip at the claw tip to exclude the adjacent letter. The narrow fits agree within 0.1 px at that corner. Including the letter moves the apparent corner by several pixels.

Uncertainties are practical reading allowances. A transverse error of 1 px subtends about 0.104° at a seat and 0.102° at the lock. I combined the endpoint allowances and rounded up for occupied corners and broken ink. Pad allowances also reflect the mismatch between copies. Extra decimals preserve the geometric checks. Inferred closures have no measurable manufacturing uncertainty.

## Guide to the traces

| Overlay | What to use | Where the reading is limited |
|---|---|---|
| [Limb and W](outline-limb.png) · [pad](outline-poses.png) | `lever_limb`, `lever_pad`, `W_boss`, `pad_dots_1` through `pad_dots_4` | Limb interrupted behind two crossings. The line at the pad top is dashed. Copy 1 loses the top behind the arm. |
| [Head and latch](outline-head.png) | `lever_head`, `detent`, `detent_pivot_inner`, `detent_pivot_outer` | V1 and the beak share ink. The head includes the neck up to W. |
| [Horns and claw](outline-horns.png) | `horns_bridge` traces both horns in one perimeter including the step. `horn_stem` and `warning_claw` are separate. | The claw curves merge with the bridge near the root. The trace closes at the left side of the stem. The actual buried end is unclear. |
| [Arm and C](outline-arm.png) | `carry_bar`, `carry_block`, `C_shaft`, `C_key`, `C_collar` | Both bar edges continue as dashes under the block. The adjacent arm hides the last stretch of the right side toward C. |
| [Tooth](outline-tooth.png) · [nibs](outline-gap.png) | `figure_tooth`, `figure_outer_nib`, `figure_inner_nib` | The bases close on the root or barrel circles. Those cuts separate samples from their parent metal. |
| [Support and spring](outline-latch.png) | `support_with_lug` is the probable combined profile. `detent_support` and `support_pivot_lug` preserve the two readings separately. `spring_case` includes the rounded foot. `spring_box` isolates the straight portion. | Junction of lug to beam, ownership of the small `detent_contact` rectangle, and split between case and tail are unclear. Internal spring turns are excluded. |
| [Lock](outline-lock.png) | `L1` is the solid wedge. `L1_gap` records the local space between teeth. | The left cut across the measurement patch is artificial. |
| [Reset](outline-reset.png) · [zero stop](outline-zero.png) | `K` and `S1` are complete projected outlines. `K_foot` and `S1_finger` preserve the internal seams. | The hidden tangent across support P is inferred. The dashes inside the zero stop continue a tooth. |

## Reading the coordinate file

Use `parts[name].px` for the full outline. It repeats its first vertex at the end. `edges[i]` describes the segment from `px[i]` to `px[i+1]`. **solid** follows visible ink, **shared** indicates a coincident boundary, **dashed** follows a hidden line, **dotted** interpolates a position copy, **join** closes a sample on a parent rim or at a local cut, and **guess** indicates an unobserved continuation. Transitions between evidence types are approximate. Allowances in `uncertainty_px` refer to readable edges. See `notes` for local exceptions. The sample closures, supporting measurements and overlapping detail traces are not additional moving pieces.

### Corner index

Major corners and curve junctions in traversal order, rounded to 0.1 px. The JSON retains all intermediate curve points. For circles see the reference table above.

| Trace | ± px | Landmarks (x, y) |
|---|---:|---|
| `C_key` | 1.5 | (3063.0, 4422.2) → (3130.1, 4422.5) → (3129.3, 4465.9) → (3063.1, 4465.5) |
| `carry_block` | 1.5 | (2882.2, 3857.8) → (3034.4, 3721.4) → (3070.4, 3719.0) → (3056.7, 3757.3) → (2962.4, 3828.6) |
| `carry_bar` | 1.5 | (2991.7, 3748.7) → (3032.2, 3722.6) → (3041.0, 3766.7) → (3104.2, 4084.0) → (3111.8, 4122.0) → (3020.5, 4135.1) → (2995.4, 3799.2) |
| `lever_head` | 1.5 | (2189.4, 4822.3) → (2251.0, 4847.5) → (2219.2, 4982.0) → (2509.8, 4980.8) → (2506.6, 5063.4) → (2216.8, 5038.6) → (2240.2, 5181.1) → (2175.9, 5200.2) → (2166.7, 5166.4) → (2183.6, 5142.8) → (2158.8, 5128.9) → (2151.0, 5052.2) → (2169.5, 5036.3) → (2150.3, 5016.6) → (2158.7, 4933.4) → (2181.1, 4920.2) → (2165.6, 4898.2) → (2167.6, 4888.5) → (2191.1, 4877.4) → (2177.7, 4854.8) |
| `lever_limb` | 1.5 | (2874.4, 4880.3) → (3417.4, 4553.2) → (3403.1, 4619.2) → (2919.9, 4950.8) |
| `lever_pad` | 1.8 | (3309.8, 4733.4) → (3382.5, 4686.7) → (3417.2, 4554.3) → (3385.8, 4510.5) → (3374.3, 4532.6) |
| `horns_bridge` | 1.5 | (2554.5, 5337.3) → (2901.1, 5328.6) → (2932.6, 5451.4) → (2903.0, 5464.4) → (2874.9, 5397.1) → (2617.2, 5415.5) → (2600.6, 5473.9) → (2547.6, 5455.9) → (2527.3, 5491.8) → (2499.9, 5480.0) |
| `horn_stem` | 1.5 | (2685.8, 5243.0) → (2757.3, 5242.3) → (2749.9, 5428.0) → (2696.5, 5428.1) |
| `warning_claw` | 2 | (2622.9, 5366.8) → (2441.7, 5545.0) → (2457.5, 5609.1) → (2478.1, 5619.0) → (2488.2, 5610.9) → (2483.7, 5504.1) → (2617.0, 5415.2) → (2695.0, 5427.0) → (2695.0, 5378.0) |
| `figure_tooth` | 1.4 | (2683.2, 6610.8) → (2680.3, 6652.0) → (2687.8, 6674.3) → (2717.9, 6675.4) → (2726.5, 6652.0) → (2726.9, 6612.3) |
| `figure_outer_nib` | 1.5 | (2426.3, 5663.7) → (2407.6, 5610.2) → (2415.2, 5604.4) → (2437.2, 5614.8) → (2455.5, 5643.5) |
| `figure_inner_nib` | 1.5 | (2447.0, 5692.5) → (2491.3, 5734.1) → (2503.2, 5726.6) → (2480.5, 5669.7) |
| `detent` | 1.6 | (2127.0, 4856.0) → (2172.8, 4845.1) → (2190.8, 4877.5) → (2151.9, 4896.1) → (2108.3, 5082.9) → (2065.4, 5197.7) → (2063.1, 5277.4) → (2090.2, 5263.6) → (2140.4, 5366.2) → (2074.9, 5397.9) → (2023.6, 5294.2) → (2036.9, 5110.6) |
| `detent_contact` | 1.5 | (2063.3, 5277.2) → (2090.3, 5263.7) → (2101.0, 5285.4) → (2073.5, 5298.5) |
| `detent_support` | 1.8 | (1943.6, 5309.0) → (2505.5, 5005.8) → (2608.4, 5214.8) → (2022.2, 5473.4) → (1919.1, 5452.1) → (2017.0, 5404.0) → (1993.8, 5358.5) → (1896.0, 5406.3) |
| `support_pivot_lug` | 2 | (2011.2, 5167.0) → (2151.0, 5087.7) → (2197.8, 5170.5) → (2054.7, 5249.2) |
| `spring_case` | 1.6 | (1954.9, 5330.8) → (2229.4, 5195.5) → (2288.5, 5315.8) → (2014.1, 5450.2) |
| `spring_box` | 1.5 | (2090.4, 5263.9) → (2229.4, 5195.5) → (2288.5, 5315.8) → (2149.1, 5384.1) |
| `L1` | 1.3 | (1872.2, 5915.1) → (2095.4, 5940.4) → (2167.8, 5996.5) → (2083.5, 6035.7) → (1861.5, 6011.3) |
| `L1_gap` | 1.4 | (2137.9, 5970.3) → (2178.5, 5977.0) → (2173.6, 6019.7) → (2133.0, 6017.0) |
| `K` | 1.6 | (3289.4, 4909.6) → (3332.9, 4895.8) → (3479.0, 5392.8) → (3362.8, 5502.1) → (3244.9, 5390.1) → (3283.8, 5253.0) → (3318.4, 5200.1) |
| `K_foot` | 1.5 | (3353.8, 5274.2) → (3473.6, 5388.4) → (3362.8, 5502.1) → (3244.9, 5390.1) |
| `S1` | 1.4 | (3160.2, 5787.0) → (3315.0, 5726.9) → (3536.4, 5725.6) → (3536.4, 5813.4) → (3285.1, 5813.6) → (3175.2, 5815.5) |
| `S1_finger` | 1.4 | (3160.2, 5787.0) → (3314.8, 5727.1) → (3314.9, 5813.8) → (3285.1, 5813.6) → (3175.2, 5815.5) |
| `pad_dots_1` | 2.5 | (3330.7, 4784.1) → (3406.4, 4744.2) → (3453.4, 4612.3) → (3425.7, 4566.2) → (3412.0, 4588.1) |
| `pad_dots_2` | 2.5 | (3366.9, 4916.1) → (3450.1, 4894.2) → (3523.7, 4774.9) → (3506.6, 4728.4) → (3487.3, 4747.3) |
| `pad_dots_3` | 2.5 | (3379.8, 5046.1) → (3465.7, 5039.9) → (3557.5, 4942.4) → (3549.9, 4891.2) → (3527.8, 4904.2) |
| `pad_dots_4` | 2.5 | (3342.6, 5236.5) → (3426.8, 5256.7) → (3547.0, 5186.9) → (3555.4, 5135.1) → (3532.2, 5140.8) |
