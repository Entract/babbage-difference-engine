# Joints and overlaps (t-144)

Started by the user, who saw rocker tubes running into each other. The clash test until then left out plain shafts and pins and passed over parts sharing a name.

## Faults found and mended

| Fault | Size | Mend | Whose |
|---|---|---|---|
| Rockers on one line had short pins that ran into each other | up to 11 mm along the axle | one fixed axle from beam to beam, A/177 | his |
| Rack links sat inside the ends of the follower arms | 5.7 mm | forked ends, Swade p. 161 and A/159 (`forks.py`) | his; the cheeks' 4.7 mm is ours |
| Links sat inside the ends of the racks | 4.6 mm | forked | ours |
| Cams 9A and 11A pressed into their followers | 3.2, 3.0 mm | cam cut back only where the follower passes (`relieve`); follower swings are identical | ours |
| Lifting forks bit into the collars as they tipped | 1.1 to 1.8 mm | faces eased off | ours |
| Bevel teeth of the odd columns | 1.4 mm | small wheel turned 3.8 degrees on its shaft (t-142 is behind it) | ours |
| Rack bar of the drive arms against the carry levers' shaft | 0.3 mm | bar 0.6 mm narrower | ours |
| Rollers had no pins | gap about 4 mm | pins added, 14 | thickness ours |
| Cam shaft stopped short of its bevel wheel | 1.5 mm | lengthened | ours |

## Checks

| Check | Result |
|---|---|
| `clear_test.mjs i/n strict` | only pins in their eyes, parts fixed to one shaft, and contacts of 0.7 mm or less (followers on cams, arms in the bars' notches) |
| `clear_test.mjs i/n frame` | only rockers on their own axles |
| `clear_test.mjs 0/1 held` | 806 solids, all joined in a chain to the frame |
| same, `held=nopins` | 14 loose rollers caught |
| `column_overlap.py`, four columns of three figures, 35 moments of one turn, every pair | at most 0.2 mm, contact |
| same, levers moved 1 mm | caught |
| `teeth_test.mjs`; `wrong` | 0 mm; 2.4 mm caught |
| `joints_test.mjs`; `break` | 73 joints, 0 wrong; caught |
| `columns_test` 44, `train_test` 23, `test cams links` 42, `metal_test`, `drive_test`, `turns_test`, `links_test` | as before |

The strict list was read by eye to say which overlaps are meant. `held` means touching, not carried: the racks touch their toothed segments but still have no guides. Pins and shafts are drawn without a hole round them, so they always appear in the strict list.
