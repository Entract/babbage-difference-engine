# Difference Engine No. 2 · One revolution of the calculating drive

Independent reading for t-126. [F/385/1](../../drawings/f385-1-timing-diagram-notation-of-units.jpg) is the primary sheet (**F**). [A/171](../../drawings/a171-addition-carriage-driving-axes.jpg) supplies travel inscriptions and the plan view (**A**). Page numbers below are printed pages of [Swade, Technical Description](../../documents/swade-2020-technical-description.pdf), pp. 24–46, chapter 7 on the drive and Appendix 10.5, p. 221. The latter reproduces **337 X 21** (**M**, zero-based PDF index 230). I kept the original, the descriptive text and the museum schedule separate.

[Machine-readable ledger](timing.json) · [F first half](timing-f1.png) · [F second half](timing-f2.png) · [F headings and margin](timing-marks.png) · [A travel marks](timing-travel.png) · [M calculation](timing-museum.png) · [M output and key](timing-output.png)

## A. Phase and evidence

**One cycle is 50 units or 360° of the main shaft.** Each unit is 7.2°. Odd differences give to even at u = 0 (0°), even to odd at u = 25 (180°). The sheet numbers the rows 1–50, so row 26 runs from elapsed 25 to 26. The next row 1 starts at 50. The side count restarts at 1 on row 26. F's right margin names the two additions. A shows the second arrangement, with even on the right, odd on the left (pp. 31–32). The note about the plans of the cams on vertical B refers to the **end of the tenth unit**, 72°, a drawing reference distinct from the beginning of a cycle.

Use cumulative input rotation. For an engaged direct crank, one turn anticlockwise facing the handle advances the cycle once. With the optional reversing reduction, four clockwise turns do that (pp. 150–152, 155–156). Divide accumulated forward handle degrees by 1 or 4 before taking the remainder modulo 360. The vertical cams rotate CCW from above (p. 170). Losing the turn count at the reduced handle loses the half-cycle. Neither diagram fixes a velocity curve within each stroke, the initial helix phase or individual pad-contact angles.

### How to read the record

- Pixel boxes are [left, top, right, bottom], x right and y down from the full source's upper left. F is 7961 × 6442 and A is 11154 × 8148. M boxes refer to the full upright 2850 × 2040 rendering of p. 221 (Poppler, one-based page 231, scale-to 2850), before cropping or enlargement. The JSON gives source dimensions, headings and individual boxes for both versions, including separate boxes for paired lock marks.
- On F I measured the dark horizontal rules at 300 px intervals across the calculating lanes, using the intensity centroid of the strongest rows in each 240 px strip. At x = 300, 1500, 3000 the u = 0 rule lies at y ≈ 871, 877, 881. The corresponding u = 25 values are 2689.5, 2695.5, 2702.1 and u = 50 values are 4511.9, 4519, 4529.9. Interpolate between local rules in each half, about 73 px/unit. There is **no** ruled fractional grid (p. 188). The row labels, arrow ends and matching sequences establish nominal boundaries. Typical uncertainty is ±0.25 u for a clear short vertical action, ±0.4 u for long arrows, ±0.5 u for reset endpoints and up to ±0.65 u at C engagement. These are reading allowances, not machining tolerances. Fractional estimates locate the ink. Their degree conversions carry no extra precision.
- Time always runs downward. The arrowhead can be at the top. F's marks are recorded literally. For F, short arrows with a decimal are vertical, long arrows indicate rotation, and dashed lines or loops usually allow intermittent, digit-dependent work. A separate column in the ledger gives the physical interpretation from A and the prose. F has no comparably explicit handedness key in this scan. Applying M's key to F throughout would hide discrepancies.
- M's printed key gives single ↑ clockwise (CW), ↓ anticlockwise (CCW), double heads rise or fall, interrupted lines for part-cycle work, horizontal arrows for sequence, transverse bars for additions and diagonals for carry-generated warnings. Rotational directions below are seen from above. Read a range like 357–5 through zero. The degree numbers on M are transcribed, with equivalent units in JSON. Its small numerals are more reliable than measuring the printed lengths.
- A window for a loose wheel or lever is the time available. For a zero digit the full shaft swing can transfer zero teeth. An unwarned lever can be missed entirely. The order of arrows tying lanes together indicates cause and sequence, without specifying the time of each successive tooth.

| F columns even / odd | Sign | Component and travel | Corresponding horizontal lift bar, even / odd |
|---|---|---|---|
| 1 / 9 | A | Sector shaft R carrying T. Drop .68 in, then two .34 in lifts. T swings 84° each way per p. 161. | 24E / 23E |
| 2 / 10 | sloping A | Sectors S follow R vertically, free to turn 0–81°. A's 81° in the R circle marks this maximum. T has 3° additional clearance. | same as R |
| 3 / 11 | Δ | Figure shaft and drive arms E. Drop and return .30 in, sweep 81° each way. Zero stops S1/S2 move vertically with the drive (pp. 32–33). | 10G / 7G |
| 4 / 12 | sloping Δ | Loose figure wheels stay at level. One tooth is 9°, zero to nine teeth transfer, one tooth per successful carry. | none |
| 5 / 13 | W | Unwarning axis. .34 in vertical and 17° out and back on A. The detent supports turn with W. | 4D / 5D |
| 6 / 14 | sloping N-like sign | Carry levers, nW on A. They follow W vertically. Nib, carry arm and detent drive different angular steps, with no numerical lever travel assigned here. | same as W |
| 7 / 15 | C | Carry driving shafts. Two turns per burst per p. 42. A shows the sense, F gives no number of turns. | none |
| paired 3–4 / 11–12 | L and reversed F | Figure wheel and quadrant lock. Lower and slide in, lift and slide out. No figure for the throw on F or A (pp. 30–31, 173). | 12A / 13A |

Column 8 is a separator. The paired L marks do not double the number of lock operations. Slide connections are from pp. 175–178. The even sector bar 24E goes left to lower, right to lift (p. 187). The sheet gives no independent slide clocks for the bars. The fixed sector stop M engages by lifting the sector at zero, without a separate lock drive. A manual fourth detent setting and movable reset stops are setup operations (p. 42).

## B. Evens into odds, in order

These are the **F** intervals. O and E below mean odd and even groups. The motion IDs also appear on the second plate. The starting lock correction at 25 is shared with the end of the preceding half.

| Elapsed u | Main shaft | Simultaneous events and order |
|---|---|---|
| 25–26 | 180–187.2° | Both groups show L then free. O sector axis and sectors finish the .34 in lift. E sectors and axis fall .68 in to mesh both columns. E figure drive and stops fall .30 in. E W and levers rise .34 in clear of the previous carry. The coupled actions share the 1 u changeover. |
| 26–35 | 187.2–252° | O restoring shaft returns while its loose sectors stay parked. E drive turns, picks up its wheels and gives to zero. E loose sectors turn, driving O wheels. O outer nibs can warn the levers on 9→0. All share 9 u (64.8°) of opportunity. The margin also associates printing-rack transfer with this addition, without a distinct stroke. |
| 35–36 | 252–259.2° | L on both. E sector axis and sectors rise .34 in leaving only the giver engaged. E figure shaft and stops rise .30 in. O W and levers drop .34 in. O lock frees near 36. E lock stays in. These changes share 1 u (7.2°). C onset is less precise than this division. |
| ≈36–41 | ≈259.2–295.2° | O C works, E C turns idle. O levers and wheels can carry and re-warn. E wheels remain locked for these 5 u (36°) before restoration. |
| ≈41–44.75 | ≈295.2–322.2° | E lock releases. E T sweeps to the lug, sectors return to zero and restore E wheels. The raised E figure drive returns independently. E W sweeps its levers to the reset stops. All overlap the ongoing O carry for about 3.75 u (27°). |
| ≈44.75–45.25 | ≈322.2–325.8° | E restore and O carry continue across about 0.5 u (3.6°) between the two E reset arrows. The exact pause is unclear. |
| ≈45.25–49.25 | ≈325.8–354.6° | E W and levers return while E restoration and O carry continue, about 4 u (28.8°). |
| ≈49.25–50 | ≈354.6–360° | Restoration and carry finish at the boundary on F, about 0.75 u (5.4°) after the apparent reset return. Both L marks recur. The O warning lift and E final sector lift belong to the changeover into the next half. |

Thus the F restoration window overlaps the carry window for **9 u = 64.8°**. Reset here is on **E**, the preceding receiver. O's new warnings are cleared in the following first half after O W rises. In the first half F places the two O reset strokes near 16–20 and 20.5–24.5. The visible gap is small enough that the prose's immediate reversal remains a plausible reading at this scale.

### Same passage on the museum diagram

M begins moving parts before 180°. The table includes events that cross either boundary. It gives the same ordering for the opposite half displaced by 180°, with parity exchanged, opposite rotational hands and different lock strokes. The complete intersection list for both cycles is in `overlap_segments` in the JSON. Each row partitions the main-shaft clock at the next change of active intervals. Add the durations containing both IDs for any pairwise overlap.

| Main shaft | M actions | Overlap or separation |
|---|---|---|
| 174–187° | O lock enters at 174°, E at 175°. O sectors lift 176–183°. E sector and figure drops and E warning lift 177–185°. | Vertical groups share 177–183°, 6°. The previous C still turns through 178°. E lock finishes withdrawing at 186°, O at 187°. |
| 186–246° | E drive, giver, sectors and O receiver, with O restoring shaft returning. O warning loop reaches the W drop mark near 247°. | Common 60°. The nominal opening degree overlaps the last 1° of O withdrawal. Take-up and actual tooth contact are unspecified. |
| 246–259° | O lock in 246–250°, E in 247–251°. O W down 247–255°. E sector and figure lifts 248–255°. O lock out 255–259°. | Both vertical groups move together for 7°. O lock finishes 2° before the carry contact window. |
| 254–358° | Both C turn. O contact opportunities run 261–348°. | 1° of C motion during the end of O descent and 1° during the next O lift. The 87° contact window is inside the 104° drive. |
| 289–294° | E lock withdraws 289–293°. E restoration starts 294°. | 1° gap after withdrawal. C and potential carries continue throughout. |
| 294–354° | E restoring shaft, sector, figure return and lifted drive return. E W resets 294–322°, pauses to 326° and returns 326–354°. | Restore shares 60° with C and **54°** with possible O carry. Reset shares 28 + 28° with restore and 28 + 22° with possible O carry. |
| 348–360° and through zero | Last O contact window ends 348°, E restoration 354°. O lock begins entry 354°, E 355°. E sector completes lift 356–3°. O W rises, O figure and sectors drop 357–5°. C stops at 358°. | 6° from last possible carry to first lock entry. First 4° of O lock entry overlap C rotation. Both locks are held across zero. |

## C. Shaft turning, lever access and contact

| Source and quantity | Even receives | Odd receives | Duration per burst |
|---|---|---|---|
| F, rounded C stroke by crossbar | ≈11–25 u / 79.2–180° | ≈36–50 u / 259.2–360° | ≈14 u or 100.8° |
| Swade p. 163, named carry phase | 10–25 u / 72–180° | 35–50 u / 252–360° | 15 u or 108° |
| M, C actually driven | 10.278–24.722 u / 74–178° | 35.278–49.722 u / 254–358° | 14.444 u or 104° |
| M, possible carries at levers and wheels, p. 41 | 11.25–23.333 u / 81–168° | 36.25–48.333 u / 261–348° | 12.083 u or 87° |

On F both C lanes have long solid downward arrows. Upper left and right cap-to-crossbar y ranges are about 1641–1670 and 1648–1675. Lower ones are about 3456–3479 and 3453–3478. These put the beginning marks **inside** rows 11 and 36 (about u 10.5–10.94 and 35.25–35.8). End heads meet the half rules. The C start may precede the dashed carry lanes by part of a unit. Rounding the crossbar to 11 or 36 is a convention, not a written starting time. The long nominal phase can include the preceding W drop and correction.

**Both C groups turn during both bursts.** Each shaft makes two turns per burst, 720° of output and four turns per cycle including the idle pass (pp. 40–42, 163–166). In A both are CCW. In M even is CCW and odd CW. The set with W up turns idle while the other can do work. Both are stationary between bursts for 76° on M. The first turn services two groups of levels. The second catches propagation across the 15/16 break. Swade's full turn of the register pinion on p. 165 describes a different shaft. The 104° is input duration. No 720° numeral is visible beside C on F.

| Receiving W | F down | F next up | M down | M next up |
|---|---|---|---|---|
| Even | 10–11 u / 72–79.2° | 25–26 u / 180–187.2° | 67–75° | 177–185° |
| Odd | 35–36 u / 252–259.2° | 50–51 u / 360–367.2° | 247–255° | 357–5° |

In each M burst the shaft starts 1° before descent ends and stops 1° after ascent starts. The lever window starts 6° after descent, 7° into shaft rotation. It ends 9° before ascent, 10° before the shaft stops. Thus a lever can be low without being struck. The claw can still warn on secondary carries while low (p. 40). A nib crossing is needed to warn and pad intersection is needed to carry. Neither follows just from reaching the start of a window.

## D. Figure wheel locks

**Four paired corrections per ordinary group.** The heavy and faint L signs fall at the ends of rows 10, 25, 35 and 50. The following reversed F signs fall near the transition into free motion. The repeated F below the bottom line confirms the wrap. Each entry here is a single episode controlling a figure column and its drive quadrant. The left group below is the even group of F, regardless of which column is left in the A plan.

| Group | F L → free, u | F equivalent ° | M entry ° | M fully held ° | M withdrawal ° |
|---|---|---|---|---|---|
| Even | 10→11 | 72–79.2 | 67–71 | 71–74 | 74–78 |
| Even | 25→26 | 180–187.2 | 175–179 | 179–182 | 182–186 |
| Even | 35→41 | 252–295.2 | 247–251 | 251–289 | 289–293 |
| Even | 50→1 | 360–7.2 | 355–359 | 359–2 | 2–6 |
| Odd | 10→16 | 72–115.2 | 66–70 | 70–110 | 110–114 |
| Odd | 25→26 | 180–187.2 | 174–178 | 178–183 | 183–187 |
| Odd | 35→36 | 252–259.2 | 246–250 | 250–255 | 255–259 |
| Odd | 50→1 | 360–7.2 | 354–358 | 358–3 | 3–7 |

F's two marks bound a change of state. Entry duration, dwell and withdrawal are **unclear on F**. A reversed F probably means free (pp. 187–188). M values above come from the corners of the IN, hatched and OUT blocks. Several numerals touch a horizontal line, especially around 180°. I read these as probable. The two long holds secure the respective givers while their sectors go to intermediate height, through the early part of the opposite carry. Wheel rotation starts on the drawn release boundary or very close to it.

**Seventh difference exception on M.** Its separate lane shows 66–70 in, held to 110, out 110–114, then 174–178 in and held through the second half until withdrawal at 3–7. The collapsing link bypasses the common odd release, so the two later corrections do not form new engagements (pp. 184–187). This exception is absent as a separate F lane.

## E. Differences, ambiguities and scope

1. **Handedness.** F repeats the same role arrows after swapping groups. Both givings have Δ shaft and giving wheel ↑, loose sector ↓ and receiver ↓. A's two external meshes make both figure wheels turn the same way, CW for the right giver drawn, while the receiving claw needs CCW. Swade discusses this conflict on p. 38 and assumes the receiving sense needed for warning. M reverses alternating columns (pp. 162, 166). Its first transfer is CCW figure / CW sector / CCW figure, second CW / CCW / CW. A's C arrows and F's two downward C strokes agree in sense if M's key is applied, while M reverses odd C. F gives W reset ↓ then ↑ in both halves. Swade pp. 44–45 describe CW then CCW in the original layout. On M the odd reset is CCW then CW and the even reset CW then CCW. The ledger keeps all three readings.
2. **Warning travel and a faint arrow.** The upper W and lever cells, e.g. [2550,870,2918,995], show .36 with a second .34 crowded against the shaft of the arrow. Similar overwriting appears around 25 and 35. A shows .34 twice, M and p. 173 give .34. The order of correction is less certain than the two visible forms. In col. 13 there is a pale segmented line ending in a downward head near 50 [2630,3485,2696,4535]. Possible abandoned copy of the adjacent N stroke, show-through or a literal W movement. There is no equally clear mate in col. 5, and no such M sweep. It remains in `uncertain_F`.
3. **Figure shaft return.** Swade p. 187 reports a missing, later corrected even return. This scan does show a thin continuous downward stroke in col. 3 near u 41–50 alongside the broken wheel line in col. 4. M labels the drive return cam 25. I cannot date or attribute the correction from the scan.
4. **Duration and phase.** The tables give every corresponding F and M interval. M starts the major vertical changes ahead of the nominal divisions. It compresses the 64.8° nominal sweeps to 60° and separates the W reset strokes by 4°. Swade pp. 163 and 189 describe shortening to accommodate the locks. The M cam 1 lift output begins at 68° and ends at 75°, while pp. 188–189 give 67–75° for the cam rise and 64–73° for the mating fall. Follower contact and clearance distinguish those numbers. They cannot all be one motion boundary.
5. **Locks.** F's short 7.2° allowance, Swade's 10° reconstructed from the old lock cams (4 + 2 + 4°, p. 189) and the M short episodes of 11° or 13° (4 + 3 or 5 + 4°) differ. F has no finite cam profile. The near-simultaneous lock loads described on pp. 151–152 have slightly staggered boundaries on M.
6. **Carry versus restoration.** F and the general account on p. 43 bring carry and restoration to the same half boundary. M ends usable carry at 168/348°, restore at 174/354° and C at 178/358°. Page 40 narrates C following descent. M overlaps the end of descent by 1°. Page 41 associates coplanarity with 81–168° and 261–348°, while M's W plateau is longer. No exact contact depth follows from the plateau. Page 43 initially describes sectors fully down at restoration, then says they were lifted immediately after giving. F and M both put the partial lift before the restoring sweep.
7. **Initial position.** Page 32 describes the A snapshot at 180° with drives and sectors fully raised and restoring arms already back. On F the vertical change occupies the next row and the preceding group's T returns during give-off. On M the lifts and drops straddle 180° and T returns over 186–246°. The locked state is common to the descriptions. The exact height and angle at the datum are not interchangeable.
8. **Sector wording.** Page 163 gives a 66° end of even T return, 354° end of restore and 354–6° dwell. It also says no rotation for the next 294° and associates the even sectors with odd-to-even giving. On M even T has 228° from 66° to 294° before its restore, and the loose even sectors turn during even-to-odd giving. F also distinguishes free sectors from restoring shafts. The 81° in A and 84° in the prose concern different parts per p. 161.
9. **Extent of the machine.** F groups the parities without a separate seventh-lock lane. Swade pp. 162–166 describe eight original carry/warning sets and seven fitted sets with the last omitted, as well as a separate intermittent gear drive for C. M supplies printer, stereotype and drive details that have no complete counterpart on this F sheet.

### Small marks and margin evidence

The odd wheel lane has two apparent ¾ notes over reversed F signs near u 1 and 16. A possible circled ⅔ sits by the even lever return. They could qualify timing, but their referents are unclear. Even if they are units (5.4° and 4.8°), neither establishes the start and end of an independent stroke. See `small_marks_F` for boxes. Repeated parenthesised numbers such as 5) and 13) sit by individual arrows, including opposite strokes. I transcribed these as possible cross-references in `adjacent_tag` and did not add their numbers to the motions.

The margin at [7240,941,7870,3330] names the transfers, including printing racks on the second. The output additions near [4520,248,6380,2380] are fragmentary. Five staggered L-like marks lie by four apparent rack/sector labels. Their precise mapping and individual releases are unclear. A vertical stereotype-sector note allows ¼ unit down. The paper-drum heading replaces a struck-through printing-roller heading. The inking annotation says back in ¾. A possible 11¼ unlocking instruction lies far from row 11. The list near [350,5330,1510,5910] has numbers but no clear origin. See `marginal_F` for positions, tentative degree spans and alternatives. These fragments do not establish another calculation lock schedule.

The long setup passage near [3960,2860,7250,4548] has cancellation strokes. It describes stopping at 50, zeroing and setting by hand at 20 and 45, matching M's 144° and 324° hand-set notes. Those are setup choices. The automatic cycle does not require the operator to set the wheels on each turn. The separate `auxiliary_M` list transcribes readable output and drive actions, including rack, print-sector and punch locks. A missing limit stays null, especially for variable pattern motion, clutch and hand-feed events. A common origin for the F printer fragments and the M printer schedule is unclear.

## Full motion ledger

For each horizontal pair of time columns the first value is start and the second end. F and M times both refer to the main shaft. The component travel belongs to the part. A star means the available window depends on contact or the value held. Boxes here use F pixels. The linked JSON supplies M boxes, exact converted units, caveats, references, cam numbers and lock marks. The first digit of the ID selects the half-cycle.

### First half · odd gives

| ID | F col., group and sign | Action | Travel | F ink | F u | F ° | M ° | M direction | F box | F confidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 1a1 | 1 even A | lift fully clear to sector stop M | 0.34 in | short ↑ | 0–1 | 0–7.2 | 356–3 | lift | [376, 865, 576, 970] | certain |
| 1a2 | 2 even italic A | lift fully clear to sector stop M | 0.34 in | short ↑ | 0–1 | 0–7.2 | 356–3 | lift | [555, 865, 766, 970] | certain |
| 1b1 | 9 odd A | drop to full mesh | 0.68 in | short ↓ | 0–1 | 0–7.2 | 357–5 | drop | [1828, 865, 2035, 970] | certain |
| 1b2 | 10 odd italic A | drop to full mesh | 0.68 in | short ↓ | 0–1 | 0–7.2 | 357–5 | drop | [2014, 865, 2209, 970] | certain |
| 1b3 | 11 odd Δ | drop drive and zero stops | 0.3 in | short ↓ | 0–1 | 0–7.2 | 357–5 | drop | [2188, 865, 2382, 970] | certain |
| 1c5 | 13 odd W | lift clear after previous carry | 0.34 in | short ↑ | 0–1 | 0–7.2 | 357–5 | lift | [2546, 865, 2750, 970] | probable |
| 1c6 | 14 odd italic N | lift clear after previous carry | 0.34 in | short ↑ | 0–1 | 0–7.2 | 357–5 | lift | [2729, 865, 2924, 970] | probable |
| 1d | 1 even A | return restoring arm clear | 84° | solid ↓ | 1–10 | 7.2–72 | 6–66 | CCW | [376, 934, 576, 1625] | probable |
| 1e | 11 odd Δ | give off with drive arm | 81° | solid ↑ | 1–10 | 7.2–72 | 6–66 | CCW | [2188, 934, 2382, 1625] | probable |
| 1f | 12 odd italic Δ | give off to zero ∗ | 0–9 teeth (0–81°) | dashed ↑ | 1–10 | 7.2–72 | 6–66 | CCW | [2361, 934, 2567, 1625] | probable |
| 1g | 10 odd italic A | take value from giver ∗ | 0–9 teeth (0–81°) | dashed ↓ | 1–10 | 7.2–72 | 6–66 | CW | [2014, 934, 2209, 1625] | probable |
| 1h | 4 even italic Δ | receive through sector ∗ | 0–9 teeth (0–81°) | dashed ↓ | 1–10 | 7.2–72 | 6–66 | CCW | [915, 934, 1114, 1625] | probable |
| 1i | 6 even italic N | warn on crossing 9 ∗ | v1 to v2 | loop with small ↓ | 1–10 | 7.2–72 | 6–67 | CW | [1279, 934, 1480, 1625] | probable |
| 1j1 | 9 odd A | lift to giver only | 0.34 in | short ↑ | 10–11 | 72–79.2 | 68–75 | lift | [1828, 1581, 2035, 1697] | certain |
| 1j2 | 10 odd italic A | lift to giver only | 0.34 in | short ↑ | 10–11 | 72–79.2 | 68–75 | lift | [2014, 1581, 2209, 1697] | certain |
| 1j3 | 11 odd Δ | lift drive and zero stops | 0.3 in | short ↑ | 10–11 | 72–79.2 | 68–75 | lift | [2188, 1581, 2382, 1697] | certain |
| 1k5 | 5 even W | drop horns and lever pads into service | 0.34 in | short ↓ | 10–11 | 72–79.2 | 67–75 | drop | [1093, 1581, 1300, 1697] | probable |
| 1k6 | 6 even italic N | drop horns and lever pads into service | 0.34 in | short ↓ | 10–11 | 72–79.2 | 67–75 | drop | [1279, 1581, 1480, 1697] | probable |
| 1le | 7 even C | turn, active | 2 turns (720°) | solid ↓ | 11–25 | 79.2–180 | 74–178 | CCW | [1459, 1627, 1664, 2713] | probable |
| 1lo | 15 odd C | turn, idle but driven | 2 turns (720°) | solid ↓ | 11–25 | 79.2–180 | 74–178 | CW | [2903, 1627, 3105, 2713] | probable |
| 1m | 6 even italic N | poll and trip, including ripple ∗ | v2 to v3, secondary v1 to v2 possible | dashed ↓ | 11–25 | 79.2–180 | 81–168 | CW | [1279, 1662, 1480, 2712] | probable |
| 1n | 4 even italic Δ | take carry from level below ∗ | 0 or 1 tooth (9°) | dashed ↓ | 11–25 | 79.2–180 | 81–168 | CCW | [915, 1662, 1114, 2712] | probable |
| 1o | 9 odd A | restore via lug | 84° | solid ↑ | 16–25 | 115.2–180 | 114–174 | CCW | [1828, 2022, 2035, 2716] | probable |
| 1p | 10 odd italic A | return sector to stop ∗ | 0–9 teeth (0–81°) | dashed ↑ | 16–25 | 115.2–180 | 114–174 | CCW | [2014, 2022, 2209, 2716] | probable |
| 1q | 11 odd Δ | return raised drive arm | 81° | solid ↓ | 16–25 | 115.2–180 | 114–174 | CW | [2188, 2022, 2382, 2716] | probable |
| 1r | 12 odd italic Δ | recover value from sector ∗ | 0–9 teeth (0–81°) | dashed ↓ | 16–25 | 115.2–180 | 114–174 | CW | [2361, 2022, 2567, 2716] | probable |
| 1s5 | 13 odd W | sweep to reset stop | 17° | solid ↓ | 16–20 | 115.2–144 | 114–142 | CCW | [2546, 2026, 2750, 2350] | probable |
| 1s6 | 14 odd italic N | sweep to reset stop ∗ | stop limited, v3 via v2 to v1 over reset pair | solid ↓ | 16–20 | 115.2–144 | 114–142 | CCW | [2729, 2026, 2924, 2350] | probable |
| 1t5 | 13 odd W | return after reset | 17° | solid ↑ | 20.5–24.5 | 147.6–176.4 | 146–174 | CW | [2546, 2340, 2750, 2679] | probable |
| 1t6 | 14 odd italic N | return after reset ∗ | stop limited, v3 via v2 to v1 over reset pair | solid ↑ | 20.5–24.5 | 147.6–176.4 | 146–174 | CW | [2729, 2340, 2924, 2679] | probable |

### Second half · even gives

| ID | F col., group and sign | Action | Travel | F ink | F u | F ° | M ° | M direction | F box | F confidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 2a1 | 9 odd A | lift fully clear to sector stop M | 0.34 in | short ↑ | 25–26 | 180–187.2 | 176–183 | lift | [1828, 2679, 2035, 2794] | certain |
| 2a2 | 10 odd italic A | lift fully clear to sector stop M | 0.34 in | short ↑ | 25–26 | 180–187.2 | 176–183 | lift | [2014, 2679, 2209, 2794] | certain |
| 2b1 | 1 even A | drop to full mesh | 0.68 in | short ↓ | 25–26 | 180–187.2 | 177–185 | drop | [376, 2679, 576, 2794] | certain |
| 2b2 | 2 even italic A | drop to full mesh | 0.68 in | short ↓ | 25–26 | 180–187.2 | 177–185 | drop | [555, 2679, 766, 2794] | certain |
| 2b3 | 3 even Δ | drop drive and zero stops | 0.3 in | short ↓ | 25–26 | 180–187.2 | 177–185 | drop | [745, 2679, 936, 2794] | certain |
| 2c5 | 5 even W | lift clear after previous carry | 0.34 in | short ↑ | 25–26 | 180–187.2 | 177–185 | lift | [1093, 2679, 1300, 2794] | probable |
| 2c6 | 6 even italic N | lift clear after previous carry | 0.34 in | short ↑ | 25–26 | 180–187.2 | 177–185 | lift | [1279, 2679, 1480, 2794] | probable |
| 2d | 9 odd A | return restoring arm clear | 84° | solid ↓ | 26–35 | 187.2–252 | 186–246 | CW | [1828, 2751, 2035, 3434] | probable |
| 2e | 3 even Δ | give off with drive arm | 81° | solid ↑ | 26–35 | 187.2–252 | 186–246 | CW | [745, 2751, 936, 3434] | probable |
| 2f | 4 even italic Δ | give off to zero ∗ | 0–9 teeth (0–81°) | dashed ↑ | 26–35 | 187.2–252 | 186–246 | CW | [915, 2751, 1114, 3434] | probable |
| 2g | 2 even italic A | take value from giver ∗ | 0–9 teeth (0–81°) | dashed ↓ | 26–35 | 187.2–252 | 186–246 | CCW | [555, 2751, 766, 3434] | probable |
| 2h | 12 odd italic Δ | receive through sector ∗ | 0–9 teeth (0–81°) | dashed ↓ | 26–35 | 187.2–252 | 186–246 | CW | [2361, 2751, 2567, 3434] | probable |
| 2i | 14 odd italic N | warn on crossing 9 ∗ | v1 to v2 | loop with small ↓ | 26–35 | 187.2–252 | 186–247 | CCW | [2729, 2751, 2924, 3434] | probable |
| 2j1 | 1 even A | lift to giver only | 0.34 in | short ↑ | 35–36 | 252–259.2 | 248–255 | lift | [376, 3390, 576, 3519] | certain |
| 2j2 | 2 even italic A | lift to giver only | 0.34 in | short ↑ | 35–36 | 252–259.2 | 248–255 | lift | [555, 3390, 766, 3519] | certain |
| 2j3 | 3 even Δ | lift drive and zero stops | 0.3 in | short ↑ | 35–36 | 252–259.2 | 248–255 | lift | [745, 3390, 936, 3519] | certain |
| 2k5 | 13 odd W | drop horns and lever pads into service | 0.34 in | short ↓ | 35–36 | 252–259.2 | 247–255 | drop | [2546, 3390, 2750, 3519] | probable |
| 2k6 | 14 odd italic N | drop horns and lever pads into service | 0.34 in | short ↓ | 35–36 | 252–259.2 | 247–255 | drop | [2729, 3390, 2924, 3519] | probable |
| 2lo | 15 odd C | turn, active | 2 turns (720°) | solid ↓ | 36–50 | 259.2–360 | 254–358 | CW | [2903, 3433, 3105, 4540] | probable |
| 2le | 7 even C | turn, idle but driven | 2 turns (720°) | solid ↓ | 36–50 | 259.2–360 | 254–358 | CCW | [1459, 3433, 1664, 4540] | probable |
| 2m | 14 odd italic N | poll and trip, including ripple ∗ | v2 to v3, secondary v1 to v2 possible | dashed ↓ | 36–50 | 259.2–360 | 261–348 | CCW | [2729, 3476, 2924, 4542] | probable |
| 2n | 12 odd italic Δ | take carry from level below ∗ | 0 or 1 tooth (9°) | dashed ↓ | 36–50 | 259.2–360 | 261–348 | CW | [2361, 3476, 2567, 4542] | probable |
| 2o | 1 even A | restore via lug | 84° | solid ↑ | 41–50 | 295.2–360 | 294–354 | CW | [376, 3829, 576, 4542] | probable |
| 2p | 2 even italic A | return sector to stop ∗ | 0–9 teeth (0–81°) | dashed ↑ | 41–50 | 295.2–360 | 294–354 | CW | [555, 3829, 766, 4542] | probable |
| 2q | 3 even Δ | return raised drive arm | 81° | solid ↓ | 41–50 | 295.2–360 | 294–354 | CCW | [745, 3829, 936, 4542] | probable |
| 2r | 4 even italic Δ | recover value from sector ∗ | 0–9 teeth (0–81°) | dashed ↓ | 41–50 | 295.2–360 | 294–354 | CCW | [915, 3829, 1114, 4542] | probable |
| 2s5 | 5 even W | sweep to reset stop | 17° | solid ↓ | 41–44.75 | 295.2–322.2 | 294–322 | CW | [1093, 3822, 1300, 4150] | probable |
| 2s6 | 6 even italic N | sweep to reset stop ∗ | stop limited, v3 via v2 to v1 over reset pair | solid ↓ | 41–44.75 | 295.2–322.2 | 294–322 | CW | [1279, 3822, 1480, 4150] | probable |
| 2t5 | 5 even W | return after reset | 17° | solid ↑ | 45.25–49.25 | 325.8–354.6 | 326–354 | CCW | [1093, 4141, 1300, 4496] | probable |
| 2t6 | 6 even italic N | return after reset ∗ | stop limited, v3 via v2 to v1 over reset pair | solid ↑ | 45.25–49.25 | 325.8–354.6 | 326–354 | CCW | [1279, 4141, 1480, 4496] | probable |


### Audit trail

The JSON separates full-cycle shaft and follower intervals, ordinary lock states and finite strokes, the seventh-column override, faint marks and output fragments. Every main motion has an ink box and a separate M box. A null means that a reading could not be established. No per-digit switching instant, cam acceleration, lock travel or crank-to-helix zero alignment was fitted.
