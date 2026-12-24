# Is the metal doing the sum? The sceptic's engine

`artifacts/de2-clean/web/blind.py` is a second program, written to know as little as possible. It shares no code with the page's engine and measures
overlaps with shapely, a public geometry library.

**It is given:** solids (outlines with heights), where each turns, how the crank moves the driven shafts, and the notch heights of the lever's spring latch.
Bodies are numbered in random order.
**It is not given:** digits, tens, carrying, or a list of which part pushes which.
**Its rule:** two solids may not share space. The one further from the crank gives way by the smallest turn that clears it. If it cannot, that is a jam.

| Run, 23 December 2026 | Result |
|---|---|
| Ordinary wheels: 199+1 (two random orders), 385+467, and six sums drawn by a random generator | 9 of 9 right |
| Five nibs in place of four: 177+1 and three random sums | 4 of 4 right **in eights** |
| Eight nibs: 144+1 | 200, right **in fives** |
| 199+1 without the carry arms | 190 |
| 199+1 without the upper carry lever | 100 |
| 199+1 without the drive arms | 199, nothing added |

The page's engine was tested the same way (`metal_test.mjs`): with five nibs 177+1 = 200 and 125+37 = 164, both right in eights.
Preparing that test found a shortcut in it: it took the nib pattern to repeat every ten teeth. Removed; 42 of 42 ordinary sums still right.

## Three columns
`python -X utf8 blind.py 1,1,2 [turns=2] [nibs=5] [plain=1]`. The third column's parts are the same solids, mirrored and placed where `stage.js` draws them; its shafts follow their own cams through their own links.

| Run, 23 December 2026 | Result |
|---|---|
| Squares, one turn from each of 1, 4, 9, 16, 25 | 4, 9, 16, 25, 36: 5 of 5 right |
| 98,1,1; 81,17,2; 507,295,777 | 3 of 3 right |
| 999,999,1 three turns; 985,98,3 two turns | 5 of 5 right, long carries included |
| Third sectors as a plain mirror image (`plain=1`) | nothing added: 001 000 002. This was our own mistake, and this program found it |
| 98,1,1 without the third column's carry arms / the middle drive arms | 090 / 098, for 100 |
| Five nibs, squares **in eights** | 004, 011 right; third turn jams at 210.25 |

The jam in eights: the middle wheel must give away a 7, and the drive arm pins a nib against the zero stop. With two columns only the receiving wheel had five nibs; here the middle one also gives.
Its drive arms and stops are made for four nibs, which is the likely cause (not tested). So the eights demonstration holds for two columns only.
A five-turn run in one go was not finished: it passed our ten-minute limit. The five lines above were run one by one.

Before the first step, loose parts that touch because a number was dropped in settle by the smallest turn that clears them (at most 0.9 degrees here).

## Four columns
`python -X utf8 blind.py 0,1,0,6 [seed=2]`. The fourth column is the sixth's solids once more, two columns to the left. Rerun after the sector shaft was moved (columns.md): 199+1, 98,1,1, 507,295,777 and 985,98,3 still right.

| Run | Result |
|---|---|
| 0,1,0,6 (cubes), two seeds | 001 007 006 006, right both times |
| 507,295,777,864 | 802 936 641 864, right (171 s) |
| 999,999,999,999 | 998 997 998 999, right (241 s) |
| The same with the odd columns' combs turned with the column (`0,90,0,0 comb=turned`) | jams at 26.50: the comb stands in the sectors' way. Our mistake, found here |

Five to eight columns have not been run in this program; they repeat the same two kinds of pair.

## What this shows, and what it does not
- It shows that the answer comes from the shapes and the cam timing. The number base is a count of nibs, not a line of code.
- Starting numbers are set and answers are read by code outside the machine, by turning a wheel nine degrees a figure and counting back.
- Shafts follow a timetable worked out from the cams beforehand. The latch is a notch curve, not a solid.
- Outlines may share up to 0.03 mm2 before anything moves (0.12 before it counts as a jam): that is the line width of the drawings.
- The shapes and the timetable are the same ones the page uses, so an error in our reading of the drawings would be in both.
- No friction, force, weight or wear. It does not show that a brass copy would run.

Run: `python -X utf8 blind.py 199+1 [nibs=5] [seed=1] [turns=1] [no=arm0,arm1]`. About 15 to 55 seconds a sum.

## After the locks were eased (t-140, 23 December 2026)
`blind_motion.mjs write` makes the program's file of shaft movements. Our first runs used the new start with the old arm setting, because that script left one number behind; the longest carry jammed at 177.75. Those runs don't count and were all repeated.

| Run | Result |
|---|---|
| 199+1; 98,1,1; 507,295,777 | right |
| 0,1,0,6 (two seeds); 507,295,777,864; 999 four times | right |
| 199+1 arm=28, the last two of thirty arms, two seeds | right |
| 199+1 locks=drawn (control) | jams at 77.00 |
| 0,90,0,0 comb=turned (control) | jams at 26.50 |

## Rerun after the columns took two degrees each (24 December 2026)
It caught a fault the page's engine cannot see: the locks, turned whole, grazed the sectors and jammed 199+1 at 176.25 (0.16 mm2). With only the wedge's point re-cut:

| Run | Result |
|---|---|
| 199+1, seeds 1 and 2; 507,295; 98,1,1, seeds 1 and 3; 0,1,0,6 | right |
| 77+1 in base 8 (five nibs) | right |
| 199+1 without the two carry arms | 190, wrong, as it must be |
