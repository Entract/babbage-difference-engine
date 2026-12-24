# Claude's heights from the opened-out elevation (t-124)

Written before Codex's heights. Scripts: `heights.py`, `heights_check.py`, `heights_figure.py`. Data: `heights.json`.
Edge centres repeat to about 1-2 px (0.1-0.2 mm). Parts drawn in different columns can be offset by up to
about 8 px (0.7 mm) from page tilt, which is not corrected.

- Digit pitch: 294.16 px = 25.38 mm (0.999 in), from ten features at four levels, sd 0.72 px.
- All axes are drawn raised. Lowering each by Babbage's written travel gives the working positions.

| Part | Thickness, mm |
|---|---|
| Carry lever limb; hanging pad; horn; claw | 3.25; 6.58; 4.69; 3.69 |
| Carry arm shank; raised pad | 3.05; 6.54 |
| Detent support arm | 3.39 |
| Figure wheel tooth ring; barrel above the ring | 5.0-5.1; 15.4 |
| Inner nib; drive arm; zero stop finger | 8.19; 4.71; 2.97 |
| Sector shallow teeth; deep teeth | 5.27; 13.84 |

18 of 18 meet-or-clear checks pass. Smallest results:

| Check | Clearance or overlap, mm |
|---|---|
| Zero stop raised, above the outer nib | 0.92 clear |
| Horn above the upper wheel, warning axis raised | 2.13 clear |
| Carry pads against the opposite limb, lowered | 2.2 clear |
| Pad against pad, lowered | 4.29 overlap |

These are heights only. Plan position and timing are not tested here. The zero stop clearance is close to the
tilt error and needs Codex's figure. The outer nibs are taken as full barrel height, as they appear drawn.
