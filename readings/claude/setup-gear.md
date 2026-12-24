# Setting the starting numbers by hand (t-156)

`setup_gear.py` -> `web/setup.json`; contact in `web/setup.js`; drawn in `drive.js`; on `table.html` with eight columns of 31.

Babbage beside the lever on A/168: "Handle for shifting arms in order to set in the Differences at the commencement or reduce every figure to zero at the end."

| Checked | One sheet | Another |
|---|---|---|
| Lever's shaft, along the engine | x 328.1, A/168 | 329.6, A/159 |
| Lever's shaft, height | z -557.7, A/168 | -559.1, A/163 |
| Middle plate | -540.4, model from A/163 | -540.5, A/168 |

**The driving arm is a piece of its own.** A/168 and A/160 both draw arms 5J and 6K as sleeves that sit above the followers 5I and 6H. A peg (5e, 6e) screwed into the follower passes up through each arm and turns it. The lever lifts the arm up the peg; the follower stays between its cams. Swade p. 180 describes boss, follower and lever as one piece that slides. That may be how the museum built it; it isn't what these two sheets show.
**Bar 24E has two horns** (A/163), because arm 6K2 lies above 5J2. We had drawn a plain notch.

Lift: 13.3 mm for both arms. 5J2 needs 9.6, 6K2 10.5. The sleeves have 13.9 before they meet the plate.
In gear, the right handle moves 0.05 degrees and stops. Released, it raises the sectors 8.4 mm to their top. Let the lever back too early and the arm stands on its bar.

**His instructions of March 1848 (F/385/1)**: stop at the end of a turn, ungear, raise all sectors, one turn, and every figure wheel is at zero. `zero_test.mjs`: three sets of eight numbers, all eight columns to zero. With the sectors left in gear (`down`) it gives sums, as it must.
Swade p. 208: on the real engine friction dragged wheels off zero here, so the museum added hand locks. We have no friction, so our result doesn't contradict that.

Ours: the tip of 2D1 cut by about 1 mm to clear its sleeve, the arm of 5I3 (hidden under 5J1), clearances. The handle's shaft and the rocker's pin are drawn as two lengths that meet in the beam. He draws nothing to hold the handles up (the museum added plungers).
Found on the way: `engine.js` counted a "push" of 0.0000 degrees as a push against a lock. Rounding, now ignored below 0.0002, as the lock rule already did. All sums as before.
Tests: `setup_test.mjs [nopull|short|low]`, the three must fail; `zero_test.mjs [down]`; `clear_test.mjs i/n raised`: nothing new touches through a whole turn.
