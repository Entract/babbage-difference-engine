# The engine at its real size in a workshop, with a small museum round it, for a screen or a headset

These programs make the data of `web/vr.html`. Nothing here decides how the engine works. They take the shapes, the movement and the numbers from the same code as the other pages, write them down in small form, and work out the light of a room that stands still.

Order, with `V` as a working folder outside git (about 90 MB) and `MESHOPT` pointing to `meshopt_simplifier.js` of the npm package meshoptimizer 1.3.0 (MIT licence):

| Step | What it does | Takes about |
|---|---|---|
| `node rows.mjs V 40` | runs the contact engine for forty turns, 8 columns of 31 wheels, and keeps its whole state for every degree | 14 minutes |
| `node shapes.mjs V V` | all 4,887 solids that the page draws: 8.2 million triangles brought down to 1.57, 1.17 and 0.61 million, off by no more than 0.3, 1 and 3 mm | 1 minute |
| `PIECE=two node shapes.mjs V/two V/two`, then `PIECE=two node moves.mjs V/two V/two` | the same for the small engine of the story page (199 + 1, two columns of three wheels, once with the nibs that call for a carry and once without) and for six single parts | 1 minute |
| `node bust.mjs BUST.glb V/two` | adds the plaster bust of `artifacts/babbage/bust` to the small solids. Again after every run of shapes.mjs with `PIECE=two` | 5 seconds |
| `node room.mjs V` | the room of the film: floor, walls, windows, sun, an easel with a blackboard, and two skylights and beams where the film has strips of glass; and the museum: a desk, a pedestal, a table, a plinth, frames, signs and lamps | 10 seconds |
| `dotnet light/out/light.dll V` | light on floor and walls, light at 205,200 points in and around the engine and on coarser grids elsewhere, what the metal mirrors, small shadows in corners. The cloth of the table is worked out twice, once without the parts, so that no shadow stays behind when one is picked up | see below |
| `node moves.mjs V V 40` | which solids move as one, about which axis, and how far at each degree | 2 minutes |
| `node pack.mjs V ../../../../site/vr` | everything in one file of 6.4 MB, and nine small pictures | 1 minute |
| `PIECE=two node pack-small.mjs V ../../../../site/vr` | the small engine, the single parts and the light where they stand: `show.pack`, 0.6 MB, fetched after the engine | 10 seconds |
| `blender --background --python gloves.py -- HAND.glb V/glove`, then `python gloves.py pack V/glove ../../../../site/vr` | the white gloves: `glove.pack` and `glove.webp`, 0.3 MB, fetched only where there is a headset | 6 minutes |
| `python hang.py V/room.json ../../../../site/vr` | the pictures with their captions, and the panel about Babbage’s life | 10 seconds |
| `node strikes.mjs ../../../../site/vr` | when, where and how hard something knocks during the forty turns, read from that file: `strikes.bin`, 46 kB. With `PIECE=two` the same for the small engine: `clicks.bin` | 5 seconds |

Build the light program with `dotnet build -c Release -o light/out` (.NET 9). `FINE=1` sets its quality, `THREADS=6` how many threads it uses.

`page.mjs` loads the code of the web page in Node, so that the parts stand where the page puts them.

**Sounds.** A part that starts from rest within one degree is struck; one that comes to rest within one degree meets a stop. Its size and its change of speed say how hard. `web/vr-sound.js` turns that into short knocks made in the page: lower for a large part, higher for a small one. How they sound is made up; no recording of an engine is in them. The music, `aria.mp4`, is the Aria of Bach’s Goldberg Variations played by Kimiko Ishizaka (Open Goldberg Variations, 2012, CC0), made smaller with ffmpeg. It starts with the first click, or when the headset is put on, and has its own switch.

**The museum.** `web/vr-show.js` holds the narrator, the signs that start him, the small engine and the parts that can be picked up. The recordings and their words are those of the story page. A few sentences there speak of what is seen on that page and not here; they are left out. The small engine follows the voice by the same list of seconds and angles as the story page. It was worked out by contact for one turn, in quarters of a degree, and is played back here.

**The gloves.** `gloves.py` cuts the right hand of the WebXR Input Profiles (generic-hand, © 2019 Amazon, MIT licence) at the wrist, makes it a little thicker and gives it a cuff, seams and folds. The recipe comes from an earlier project of the owner. The left glove is the mirror image. `web/vr-hands.js` bends the fingers: at rest, pointing, closed round the wooden handle, holding a part. The hold on the handle was found by measuring: every finger closes until the glove touches the wood. If the controllers are put down, the gloves follow the wearer’s own fingers, a closed hand takes the crank, and thumb and finger take a part.

Pictures: Babbage’s sheets A/163 and A/171 are © The Board of Trustees of the Science Museum, CC BY-NC-SA 4.0, cleaned and straightened. The museum’s engine was photographed by Marcin Wichary (2006, CC BY 2.0). The engraved portrait is by Roffe, 1833, after a family painting (Wellcome Collection, CC BY 4.0). The photograph of 1860, the woodcut and the page of the memoirs are out of copyright. The dates on the panel follow Doron Swade’s article on Babbage in the Oxford Dictionary of National Biography and the Science Museum.

The bust was modelled by Claude Opus 5.6 after the photograph of 1860. The profile, the back of the head and the shoulders are guessed. No such bust is known.

`boards.webp` and `plaster.webp` are made from surface photographs by Poly Haven (polyhaven.com, CC0). The rest is worked out here.

What was checked: 2.3 million points of moving parts were compared with where the web page puts them, over all forty turns. The worst was 0.99 mm off, on one rocker of the printer. The average was 0.006 mm. All forty numbers read from the wheels match ordinary arithmetic, in all eight columns.
