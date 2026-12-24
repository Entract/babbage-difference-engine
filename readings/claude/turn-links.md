# What turns the shafts: links, racks, toothed segments, bevels and crank (t-131)

Scripts: `rack_teeth.py` (tooth shapes, A/171) → `racks.json`; `turn_links.py` (runs the lift and lock scripts first) → `web/links.json`. Maths `web/links.js` (`turner`, `keyed`, `turnTable`), drawing `web/turns.js`, check `web/turns_test.mjs`.

| Checked | One sheet | Another | Apart |
|---|---|---|---|
| Sector link pin, along the engine | 426 mm, A/161 | 424 mm, A/170 on the placed cam stack | 2 mm |
| Crank shaft's line, if pinion 2F sits under the carry shafts | y −36.3 mm, A/165 and A/161 | cam shaft y −35.8 mm, A/177 | 0.5 mm |
| Carry shaft 2B, height | −218 mm, A/163 | −217 mm from the wheel and pinion of A/165 | 1 mm |
| Bevels on the carry shafts | two to one, A/163 (508 and 254 px) | arms turn twice a pinion turn, Swade | same |
| Teeth of segment against rack, whole stroke | | | share 0.02 mm² at most, play 0.15–0.2° (warning pair 0.42 mm², no play) |
| Direction of the carry arms, followed gear by gear from the crank's arrow on A/163 | anticlockwise | anticlockwise, A/171 | same |

**Heights disagree.** A/160 draws all three rack groups about 17 mm lower against the lifting bars than A/163. The follower arms agree with A/163 to about 5 mm, so A/163 is used.

**The drive arm swings too far.** The arm drawn (8.97 inch) turns the shaft 83.2°. A wheel standing at 0 leaves only 81.9° between two lugs. Wherever the segment is keyed, the engine jams (tried −81 to −84.5). With the pin 2% (4.6 mm) nearer the follower's shaft it runs at every keying tried (−81, −81.5, −82). That is OURS. Swade gives 9.0 inch and does not mention it.

**The mirror.** Our right column is the seventh, an odd one. Mirrored, its shafts turn the other way, so cams 17A–20A are cut again for the opposite push (`recut` in `cam_stack.py`): his partner cams' follower and times, the swing turned over.

**The engine's rule for the reset arm** used to be "parked = exactly 0". Real metal parks with a gap; anything below 0 now touches nothing. Museum timing unaffected (42/42, 11/11).

Ours: tooth numbers of all bevel wheels (no teeth drawn), keying of the segments, the joint at each rack bar's end, hub lengths, thickness of links. The gap behind each rack is read as air: only the block's two ends meet the bar.
Results: 42/42 sums with every cam-driven movement through the metal. The carry shaft's start (crank 74) is still the museum's.

## Do the parts pass through each other? (`web/clear_test.mjs`, 24 crank angles, drawn solids)

Most of what it lists is a pin in its hole or an arm on its own shaft. Beyond those:
- **Fixed:** the right locks' arm 7K cut through the left locks' bar 12A. A/159 shows 7K solid across 12A, whose edges go dashed beneath. It now passes over, and only its tip goes down.
- **Fixed:** the right locks' bell crank entered the collar of the right wheels' shaft by 4.8 mm. We had drawn its long arm straight. A/177 and A/161 show it bent in plan round the collar, inner edge 23.7 mm from the shaft's middle; collar 20.4 mm. Traced from A/177, used for both locks. Its end is 8.0 mm wide there; it stands about 2 mm off the middle of our lock blade.
- **Fixed since:** the 9.8 mm clash with follower 11A/12A. His own follower 6H is in now (third-column.md).
- Plain shafts, pins and the adder's own parts are covered since by `clear_test.mjs strict` (joints.md). Angles between the 24 are not.

## Correction, 23 December 2026: the drawn joints
The segment's keying (`set`) moves the rack along its bar, but the picture left the joint pin where A/161 has it. So the pins stood 72 and 74 mm off on the two mirrored bars, and 15 mm on the third column's lever reset.
The pin now follows the keying. That makes one mirrored bar 72 mm longer and the other 74 mm shorter than Babbage's: ours. The sums never used the drawn pin.
The third column's lever reset had used the figure segment's radius (50.75 mm); it is now the warning segment's, 50.33. The lock links leaned about the wrong axis (up to 6.6 mm); fixed.
`joints_test.mjs` follows 75 joints and matches through a turn in the drawn scene; `joints_test.mjs break` moves one pin 5 mm and must fail.
