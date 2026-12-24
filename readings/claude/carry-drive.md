# The carry shaft drive, A/165 fig. 5 (t-127)

**Later (23 December 2026):** the start is now 75.25 and the arms stand as drawn, no longer 74 and 36. See `digits.md`.

Counted from the unrolled sheet (`carry_drive_look.py`) before Codex's file was opened. Codex: `../codex/outlines-carry-drive.md`.

| | Claude | Codex | Museum (Swade p. 165) |
|---|---|---|---|
| Big wheel 7N | two runs of 20 teeth, 76-tooth pitch | same | first run of 20 |
| Pinion 2F | 22-tooth pitch, 20 cut | same | "full circle" for each run |
| Crank for one pinion turn | 104.2 | 104.2; free to seat from 103.4 | 104 |
| Pose on the sheet | starter teeth touching | first push within 0.3 degrees | "start of a carry" |

The arms turn twice for each pinion turn: bevels of about 2:1 (Codex, from A/163) and Swade p. 42. The bevel teeth cannot be counted.

## When does it start?

A/165 has no crank mark. The chart starts it at 74. If this view shares the 72-degree pose of the cam plans, it starts at 72.
Tested in the browser engine with Babbage's other cams, locks as read (`carry_window.mjs`):

- 72 jams: the first carry pushes a wheel the lock still holds. 73 works. With locks 1 degree late, every start tried from 73.5 to 88 worked.
  Three digits set no late limit. The full 31 digits will.
- With the locks 1 degree late, 72 works if the arms are set 46 degrees or more behind their drawn position. 36, set from the museum's chart, is what we use.
- 72 with the arms as drawn also gives right sums, but only because the second turn repairs a missed first one (carries at 130.75,
  not 85.75). We count that as not working.

So the drawing gives the length of the movement, and the start stays the museum's. With start 74, number tables are 42 of 42 right on both readings
(`crank-test-sums-on-all-drives.json` and the Codex twin). The speed is taken as steady; Codex's tooth contacts fit a straight line.
The new drive is 0.2 degrees longer than the chart, so the solid collision runs were not repeated.
