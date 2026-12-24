# A/165 · Carry shaft drive

[Full-sheet outlines and contact samples](outlines-carry-drive.json) · [A/165](../../drawings/a165-details-plan-elevation.jpg) · [Contact graph](carry-drive-contact.png)

## Independent result

**One indexed turn of the horizontal shaft 2B per half cycle.** The bevel geometry then implies **about two turns of an upright carry axis** per half cycle. I found no statement of the arm turn count on A/165. The distinction between the two shafts matters.

Use the end view in Figure 5 as zero for the measured input angle q. Increase q clockwise on the engaged horizontal shaft 1A. Measure β counterclockwise on 2B from its registered position. Both arrows are visible in the lower left of the view. Each line in this table starts from a seated roller. The last columns distinguish contact from settling.

| Event | First bank, q | Second bank, q | Meaning |
| --- | ---: | ---: | --- |
| First push | 0.06° | 180.25° | A 7u tip meets 2u |
| First ordinary pair takes the load | 1.98° | 181.93° | 7N and 2F at the leading end of a run |
| Roller on the full rim | 2.97° | 183.10° | Roller fully lifted in the registered model |
| Roller can start descending | 101.46° | 281.42° | β about 349.74° |
| **First continuous path to the seat** | **103.41°** | **283.57°** | Last blocking flank clears |
| Maximum push if the roller has not completed the turn | 106.55° | 287.31° | β 358.09° and 358.77° |
| Last radial overlap of the leaving teeth | 108.13° | 288.36° | Their radial ranges separate even if still following the tooth |
| Next pickup | 180.25° | 360.06° | Opposite starter or repeat |

**Working estimate with a loaded detent**. Pickup is at the drawn position to within about 0.5°. I would put seating at about q = 104° and 284°, allowing roughly 1° for the geometric reading plus unknown settling time. A constant-pitch stroke would take 104.21°. After the last blocking flank clears, the drawing permits the roller to finish the turn. It does not impose a unique time for that last motion. If the tooth alone is followed, the maximum push falls short of a full revolution by 1.91° and 1.23° respectively. A radial overlap ending around 108° does not imply positive drive all the way to 108°.

### Relation to the machine crank

I take 1A one for one with the moving handle only while the pawl and coupling are engaged. The coaxial ratchet can change the idle handle angle. The nearly equal main bevels in [A/163](../../drawings/a163-elevation.jpg) give a separate 1:1 magnitude check against camshaft B. The vertical camshaft B and horizontal carrying shaft 2B are different shafts.

The position of Figure 5 is unambiguously close to **pickup**. The first pair of special flanks almost touch, the first ordinary pair is clear, and the single notch in 2D faces the roller shown separately on A/160. The key on 1A is at the top. An isolated crank end detail on A/159 has a key at left. The sheets do not establish that the two keys share one axial keyway, or that those views share a setting. I found no absolute unit or cycle-zero mark on A/165.

For comparison only, the [F/385/1](../../drawings/f385-1-timing-diagram-notation-of-units.jpg) position note at (3330,953)–(4470,1532) assigns the end of unit ten to the separate plans of cams on vertical B. It does not explicitly include the gearing on 1A. **If** Figure 5 shares that datum, add 72° to q. Pickup would then be **72.06° and 252.25°**, with the first clear path to home at **175.41° and 355.57°**, or approximately **176° and 356°** for the nominal pitch estimate. Otherwise add the independently established phase of Figure 5 to the q column. I did not use a published carry schedule, or move any ink to get those times.

![Contact of each bank from its drawn phase](carry-drive-contact.png)

## Count and ratio

| Element | End view evidence | Consequence |
| --- | --- | --- |
| 7N on 1A | 20 ordinary crowns per run, 40 in total. Crown centres 24.83°–115.11° and 204.82°–294.97°. | Mean steps about 4.75°, with two opposite runs. A complete circle at this pitch would have 76 stations. |
| 7P on 1A | Two projecting 7u tips at opposite ends. Screw bearings 119.35° and 299.12°. | Each tip starts the same 2C once in its half cycle. They are in a second axial plane. |
| 2F on 2B | 20 tooth positions containing metal on a **22-pitch** layout. Mean step over the first 18 is 16.35°. | Vacant stations 18 and 19 lie around 298.2° and 314.6°. Tooth 17 has an oblique cut. Tooth 20 is partly hidden. Indices start at the tooth just clockwise of +x. |
| 2C on 2B | One receiving tip 2u. Its screw is at 313.35°. | It bridges the missing part of the ordinary sequence in the starter plane. |
| 2D on 2B | One roller seat, one unbroken circular land outside it. | A return to that seat after the measured sweep means one revolution. |
| Crank ratchet on A/159 | 28 repeated saw cuts in the end detail. | Coaxial engagement. The count does not enter the gear ratio. |
| Upright bevels | Projected cone sides and hubs in A/163 and A/161. | About 2:1, large wheel on 2B driving smaller upright pinion. Individual counts unclear. |

The ordinary gear ratio in magnitude is **76/22 = 3.4545** while running. The distance between the centres is 2327.96 px. Dividing it in that ratio gives pitch radii of about 1805.35 and 522.60 px, between the root and crown radii of both wheels. The pitch check gives 360 × 22/76 = 104.21° for a full turn of 2B. Independent straight-line fits of β against local q from 12° to 100° gave 3.436 and 3.443. The limiting flank calculation used neither a constant speed nor the 104.21° span.

Over a whole cycle 2B makes two indexed turns. This is an average of two turns per revolution of 1A, with a dwell between runs. Under the bevel inference the upright carrying axes make about four turns per revolution of 1A. Do not cascade the eight bevel stations as a series of ratios. They are parallel takeoffs from one shaft.

## What is metal

![Ordinary teeth at left and the starting pair at right](carry-drive-overlay.png)

Figure 5 uses the full 11954 × 8292 scan. The origin is the upper left pixel centre. Angles on the unrotated drawing increase clockwise from right. I fitted the concentric circles independently before choosing centres (9552.4,5090.4) for 1A and (8220.5,6999.7) for 2B. Their line bears 124.90° from 1A. Figure 4 is a different projection with its own centres.

* **7N and 2F**. Follow the outside of each crest down both sides to the root arc. The smaller-radius side contains metal at that bearing. The spaces outboard of the roots between successive crowns are empty. On 7N the six large openings are through gaps. Keep the spokes and the continuous rim. The central shaft and sleeve occupy the hub. At 2F the long root arc through the two empty stations is partly hidden. There is a flat diagonal truncation on the tooth near (8305,6449)–(8364,6499). Filling in this corner would change release.
* **7P and 2C**. The narrow twin-ended member lies along two opposed spokes. The two slotted screws, the doubled lines at the bosses, the separate axial bands and the labelled tips distinguish the bar from the wheel. The single short nose extends from the ring of 2C through its screw boss. At pickup the first contact is about (8621,6637). The two tips have material on opposite sides of the common line. The crossing of 7u with 2F in the end view is an overlap in projection only.
* **Axial separation**. Near the mesh in Figure 4, the wide rear band of 2D lies near y 2243–2357, the 7N/2F tooth faces near 2392–2595, and the stepped 7P/2C tips near 2633–2836. The X marks on the rim indicate conventional tooth sections. The note below the view describes alternative boss lines for fitting a socket. It gives no motion count.
* **2D and 6J**. The large thin outer line of 2D turns inward at the left. The missing crescent is air. The disk is solid on the shaft side of that line. The dashed inset is a relieved step. The short circular notch fits centre (7479.18,6830.25), radius about 147 px. The notch centre is 760.53 px from the centre of the 695.32 px rim. The roller approaches from outside. A/159 shows the roller edge-on and A/160 supplies the circular view, including its spindle.
* **Bellcrank**. Metal lies between the long sides of 4G1 and between the short sides of 4G2. Both pivot at n. The load link at 4e connects to 7B and the assembly labelled 3P. I traced its external envelope only. Its preload, internal construction and elastic response cannot be read from these views.

![Register, roller on the bellcrank and separate gear planes](carry-drive-register.png)

## How I tested contact

I located both flanks on circles of radius 1787 px and 512 px, then followed their local ink centres in tangent sections toward root and crown. Median root radii are about 1745 and 470 px. The measured tip radii vary from 1834 to 1840 px and 557 to 561 px. I used the two banks separately. The special tips, the clipped tooth and the notch were traced separately from the repeating profiles.

1. At each 0.01° of input I rotated the driving outline about 1A. For each boundary sample, I measured distance and bearing from 2B, then intersected that radius with the receiving tooth. The angles that put the sample inside metal form an excluded interval of β. The end of that interval in the direction of rotation is the push limit. The next flank bounds the other side of the gap. This was done separately in the two axial planes.
2. Follow the continuous tooth sequence from the drawn gap. The leading 7N tooth acts on 2F index 20. Then come 21 and 0 through 17. The last ordinary driver is index 0 or 20 depending on the bank. During handover a second near-tie between starter and ordinary pair appears around 9.3–10.4° on bank one. This is within the drawing uncertainty. There is no intervening stop.
3. I tested the full closed polygons at 0.5° steps and 0.1° near pickup and exit. On the scans, the lower and upper gear limits occasionally cross. Minimum angular slack on 2B was −0.142° near q 46.23° and −0.453° near q 220.77°. At pitch radius this amounts to about 1.3 and 4.1 px of conflict. Median slack from 5° to 102° in each bank was +0.167° and +0.015°. These are measurements of the drawing. The contours are uncorrected and do not certify interference-free manufacture.
4. I also swept the penultimate driver tooth against the cut tooth at fixed q. At local 103° the blocked output angles were 356.22–358.08° and 356.01–358.67°. A wheel placed directly at 360° already looks clear, yet cannot rotate continuously to it from the driven position. Those intervals shrink away at about 103.4° and 103.6°. Both complete outlines are clear at 104° with β = 360°, by about 10.6 and 7.7 px.
5. The A/160 roller radius is 146.22 px. Its centre bears 193.55° from 2B, against 192.85° for the A/165 scallop. I aligned the roller centre to the fitted seat and translated the rocker pivot by the same amount, preserving its measured arm vector. I solved for the smallest rocker swing clearing the lip and then the rim. The notch half-angle is 10.41°. The roller swings about 4.54° and rides the full rim from β 10.54° to 349.74°. Its final approach is therefore available while the last pair is still engaged. Once the blocking flank clears, the roller can complete the last few degrees if loaded. Speed, friction, inertia and preload set the exact stopping instant.

## Crank and output evidence

![Crank, ratchet and bevel envelopes](carry-drive-context.png)

The [A/163 elevation](../../drawings/a163-elevation.jpg) gives the bevel pair at each column. At the first station the small pinion axis is near x 3123.4 and the common outer corner near x 3180. The shaft centre is near y 2394.5 and the corner near y 2281. The radii inferred at this corner are 56.6 and 113.5 px. Repeating the construction at the eight stations gives ratios from 2.00 to 2.07. I read nominal 2:1 with about ±0.08 uncertainty in the projected estimate. [A/161](../../drawings/a161-general-plan-driving-calculating-part.jpg) at the rightmost station shows the crossing axes and the direction arrow. A/163 uses abbreviated bevel profiles. The hidden lower sides in the JSON are mirrored estimates. Neither sheet resolves actual tooth spaces well enough for counts.

The [general notation A/178](../../drawings/a178-general-notation-of-motions.jpg) ties 7P to 2C, 7N to 2F and 6J to 2D on the common branch 2B. It lists the table and first through sixth differences as carry destinations. A/163 depicts eight stations including the far end. I have kept the visible eighth station separately without assuming an eighth active carry destination. [A/159](../../drawings/a159-cams-driving-calculating-axes.jpg) shows the starting mechanism and bolt. [A/160](../../drawings/a160-elevation-table-of-symbols.jpg) shows the roller and linkage. The handle assembly and release detail are context for an engaged drive. A hand crank moving freely with the bolt withdrawn cannot be timed from this tooth engagement.

![Notation and upstream coupling](carry-drive-input.png)

## Data and limits

The JSON separates full sheets by the sheet field and projections by view. Arrays in parts close with the first point repeated. Each edge tag starts at the same-index point. Subtract the listed voids or seats when separating metal. A detail is already part of a larger outline or lies in a different layer. An envelope is an external projection, unsuitable as a filled cross-section. The table of individual teeth closes at an internal root chord. Use the complete rim for contact. The two sample tables use local q from 0 to 108.5° in 0.1° increments. Add q_origin_deg for the second half. Null means that no corresponding constraint applies. The computed push after the first possible seat is hypothetical.

The principal uncertainties are the phase origin, the hidden side of 2F index 20, the hairline end of tooth 17, the alternative hub contours, the loading of the roller, and the exact bevel counts. Clear tooth edges are readable to about 2–3 px, hidden sides to about 5 px, and partly obscured assembly silhouettes to about 4–8 px. Extra decimals in the tables identify the numerical tests. They do not express drawing accuracy.
