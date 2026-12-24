# The cam stack as metal (t-130)

Code: `cam_stack.py` (about 23 s) writes `artifacts/de2-clean/web/drive.json`; `web/drive.js` draws it; `web/drive_test.mjs` checks it.

## Where each cam comes from

| Cams | Source |
|---|---|
| 3, 4, 7, 8, 9, 10, 15, 16, 23 to 28 (14) | Claude's tracings of A/168, A/169, A/170 |
| 11 to 14, 17 to 22 (10) | The drawn partner, turned half a turn (and moved round to its own pivot, from A/159) |
| 1, 2, 5, 6 (4) | Cut by us: the A/159 arm moves with the partner's timing and removes what is in its way |

**Correction.** We had called all seven opposite pairs half-turn copies. For the times that holds. For the shapes of 1, 2, 5 and 6 it can't:
on A/159 their pivots lie on the other side of the bars they move, so their arms must swing the opposite way to do the same job.
Swade's list (p. 169) agrees: 1A lifts and 4A lifts, 5A unlocks and 8A unlocks. The adder's results don't change, because it used only the times.

## Tests

- **Cut cams against Babbage's own pieces on A/159** (each piece turned until it fits): 1A 0.51 mm, 2A 0.45, 5A 0.52, 6A 0.24 in the middle case;
  1.55 mm at worst for 95 percent of points. Climbs are 11 to 14 mm. Cams he drew twice differ by 0.04 to 0.75 mm between the two sheets.
  This tests the climb's shape. It does not test the start angle.
- **Overlap, every degree, in the browser's own code:** under 2 mm2 for 11 of the 14 pairs. 7/8 reach 5.3 mm2 at crank 69 (my cams with Codex's arms).
  9/10 and its copy 11/12 reach 138 mm2: the known clash, crank 357 to 6. 9A also shares 2 to 7 mm2 from 7 to 44, and 185 to 186.
- **One cam of a pair turned 6 degrees:** 76 mm2 or more, caught in 12 of 14 pairs. In 9/10 and 11/12 the clash hides it from this test.
- **Followers against the adder's tables:** the eight pairs our columns use follow the shafts, within 5 percent of the stroke; locks and levers 11 and 8 percent for a moment on a slope.
  Different follower outlines were used (Codex's whole arms, not my tips), so this is a partial cross-check.
- **Carry gears:** the wheel's and pinion's teeth share 2.2 mm2 at most through a run. Two degrees of crank out gives 64 or 74.

## Heights, A/163

Each cam's top and bottom line, sheet tilt removed. Mean thickness 12.2 mm for the top twelve and 9.1 for the lower sixteen (about 1/2 and 3/8 inch).
Gaps of the top cams match Swade p. 161 (0.75 and 1.25 inch). The wide gaps at 9/10 and 11/12 are where the roller arms go.

## Ours, or missing

- Where the stack stands: ours at first, now read from A/163 (see `lock-links.md`). Arm thickness on roller followers. Gear thickness. Pivot lengths. The carry wheel's place is read to about 4 mm.
- The locks and the three rising shafts are now joined to their cams (`lock-links.md`). What turns the shafts is not. No bevels, plates or pillars.
- Follower swings are worked out beforehand by contact, then played with the crank. The adder's own contacts are still worked out live.
- Our right column is mirrored, as in the museum's engine. Cams 17 to 22 are shown as Babbage's plan has them, not changed for mirroring.
