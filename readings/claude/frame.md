# The frame (t-143)

`frame.py` reads nothing but numbers taken by eye from gridded enlargements of the ink, and writes `web/frame.json`. `web/frame.js` draws it. It appears only with eight columns of 31 figures. It stands still and drives nothing.

## Where each piece comes from

| Piece | Sheet |
|---|---|
| Uprights, lower tray in plan, bearing plates | A/176 |
| Heights of trays and uprights | A/163 |
| Upper tray in plan | A/164 |
| Rails, pillars, end arch, bar bracket | A/167 |
| Cam stack plates (1, 1/2 and 3/4 inch, written on the sheet) | A/159, A/164 |
| Notch in the right front upright | A/177 |

## Agreement between sheets

| What | Result |
|---|---|
| Depth of the frame, A/176 and A/167 | 18.0 in on both |
| Length, columns evenly spaced | 62.1 in. Written on A/161: 62 1/4. Museum: 62 |
| Five notches on A/167 against bars placed from other sheets | 1.0, 0.4, 0.6, 0.8, 0.0 mm apart |
| Height of the bars' top edges, same sheet | his 16.7, ours 18.4 mm below the plate |
| Rail top below the cam plate, A/167 and A/163 | 279.8 and 274 mm. A/167 used: it is drawn larger |

## Checks

| Check | Result |
|---|---|
| `clear_test.mjs i/n frame`: every cam, link, bar, rack and shaft against every frame piece, 24 crank angles, 0.5 mm | no clash |
| same, `frame=filled` (no notch) | caught: bar 24E, 6.3 mm deep |
| `frame_check.py`: column shafts and locks through the plates | 106 passages, no clash, least gap 0.35 mm |
| same, `small` (holes 1 mm too small) | caught: 67 |
| Table page, one turn of the sine table | right to 30 decimals, 60 fps |

The gap round each shaft is one we set, so the second check proves the holes are in the right places, not that the fit is his. Followers and the spindles they turn on are passed over in the clash test. The wheels themselves were checked only by height and distance from the tray's opening.

## Ours, not his

- Plates 1/2 inch thick, and their height in the trays (on a 1/8 inch lip, as the museum did it).
- The back half of every second plate is mirrored, to follow the mirrored shafts. The museum also changed these plates.
- The crank bearing seen from the end; the lugs' exact outlines on the cam plates; pillar mouldings.
- Shafts, stops and locks were lengthened to reach the plates. Six bars were lengthened to the left-hand support.
- The rails end just past the left uprights. His run on under the printer.

## Under the shafts (t-144)

Two long beams, the rockers' fixed axles between them and a strip under the foot of every shaft: A/177 in plan, A/163 for height. The beams' brackets to the uprights are simplified.

## Guides of the racks, screws, oil bath

See `last-parts.md`.

## Not there

See `plan/docs/de2-whats-left.md`.
