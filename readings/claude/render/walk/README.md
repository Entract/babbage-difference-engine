# The engine at its real size in a workshop, with a small museum round it, for a screen or a headset

These programs make the data of `web/vr.html`. Nothing here decides how the engine works. They take the shapes, the movement and the numbers from the same code as the other pages, write them down in small form, and work out the light of a room that stands still.

Order, with `V` as a working folder outside git (about 90 MB) and `MESHOPT` pointing to `meshopt_simplifier.js` of the npm package meshoptimizer 1.3.0 (MIT licence):

| Step | What it does | Takes about |
|---|---|---|
| `node rows.mjs V 40` | runs the contact engine for forty turns, 8 columns of 31 wheels, and keeps its whole state for every degree | 14 minutes |
| `node shapes.mjs V V` | all 4,887 solids that the page draws: 8.2 million triangles brought down to 1.57, 1.17 and 0.61 million, off by no more than 0.3, 1 and 3 mm | 1 minute |
| `PIECE=two node shapes.mjs V/two V/two`, then `PIECE=two node moves.mjs V/two V/two` | the same for the small engine of the story page (199 + 1, two columns of three wheels, once with the nibs that call for a carry and once without) and for six single parts | 1 minute |
| `node bust.mjs BUST.glb V/two` | adds the plaster bust of `artifacts/babbage/bust` to the small solids. Again after every run of shapes.mjs with `PIECE=two` | 5 seconds |
| `node room.mjs V` | the room of the film: floor, walls, sash windows, sun, an easel with a blackboard, and two skylights and beams where the film has strips of glass; and the museum: a desk, a pedestal, a table, a plinth, frames, signs, lamps and a door | 10 seconds |
| `python flicker.py V/room.json` | finds surfaces that lie in one plane and cover each other. In a headset they flicker, as the label under the bust once did | 5 seconds |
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

The narrator’s voice does not go through the browser’s model of a head. At first it did, and was turned up on top: one metre from a sign its peaks came out up to 6 dB over what a headset can play. They were cut off, about 50 times a second, and the voice sounded fuzzy. Now it only moves a little to the left or right, and everything that sounds passes one last step (`ears` in `vr-sound.js`) that holds peaks back softly. In all thirteen recordings, from in front and from the side, no sample goes over the limit any more. When the crank is turned very fast, the weakest knocks are left out, because a headset has little time for them.

**How sharp it is.** A headset wants a new picture 72 times a second. The browser does not say how much time is left over, so `web/vr-pace.js` tries it out. After some seconds in which every picture came in time it goes one step sharper: a larger picture, less blur toward the edges, finer shapes from further away. When pictures come late it steps back at once. A switch on the small board, or a press on a thumbstick, shows the milliseconds. It was tried in an emulated headset with pictures that were made slow on purpose. A Meta Quest 3 showed 14.1 milliseconds a picture on 25 December 2026; at 72 pictures a second, 13.9 is the least that can stand there.

**Getting about.** Whoever points at the floor, with a controller or a bare hand, sees a ring there and can go to it with the trigger or a pinch (`web/vr-go.js`). Near an exhibit the ring goes to a good place to stand, and the visitor arrives facing it. There are fourteen such places. The picture gets dark for a tenth of a second, so that nobody sees the room fly past. A small board says what hands and buttons do. It comes up straight ahead when hands or controllers are taken up, and at the left hand whenever somebody looks at the back of it, as at a wristwatch.

**The windows** are sash windows as London houses had them in his time: two sashes with six panes each, thin moulded bars, a reeded surround, a rounded sill. They are drawn from general knowledge of such windows and not from a particular house. Each pane shows the sky from a little beside its neighbour’s, as old glass does. `light.cs` lets daylight in at the inner face of the wall; for places deeper in the opening it follows rays through the panes.

**The museum.** The right wall is about the man, the corner behind the engine about the engines that were built, and the long front wall about his sheets and how they were read. His lines are thin and pale; on the front wall they are made darker and a little thicker, so that they can be read from the middle of the room, and the paper stays as it was. `web/vr-show.js` holds the narrator, the signs that start him, the small engine and the parts that can be picked up. The recordings and their words are those of the story page. A few sentences there speak of what is seen on that page and not here; they are left out. The small engine follows the voice by the same list of seconds and angles as the story page. It was worked out by contact for one turn, in quarters of a degree, and is played back here.

**The gloves.** `gloves.py` cuts the right hand of the WebXR Input Profiles (generic-hand, © 2019 Amazon, MIT licence) at the wrist, makes it a little thicker and gives it a cuff, seams and folds. The recipe comes from an earlier project of the owner. The left glove is the mirror image. `web/vr-hands.js` bends the fingers: round a controller, pointing, closed round the wooden handle, holding a part. WebXR says how a rod lies in a closed fist, but a hand on a Quest 3 controller leans 45 degrees further forward. So the glove was fitted to the maker’s own model of that controller, with the thumb on the stick, the index finger at the trigger and the others round the handle. The pads end up less than 5 millimetres from their places. The hold on the handle was found by measuring: every finger closes until the glove touches the wood. If the controllers are put down, the gloves follow the wearer’s own fingers, a closed hand takes the crank, and thumb and finger take a part.

Pictures: Babbage’s sheets A/159, A/163, A/171, A/172, A/176 and A/178 are © The Board of Trustees of the Science Museum, CC BY-NC-SA 4.0, cleaned and straightened. The museum’s engine was photographed by Marcin Wichary (2006, CC BY 2.0). The engraved portrait is by Roffe, 1833, after a family painting (Wellcome Collection, CC BY 4.0). The photograph of 1860, the woodcut and the page of the memoirs are out of copyright. The dates on the panel follow Doron Swade’s article on Babbage in the Oxford Dictionary of National Biography and the Science Museum.

The bust was modelled by Claude Opus 5.6 after the photograph of 1860. The profile, the back of the head and the shoulders are guessed. No such bust is known.

`boards.webp` and `plaster.webp` are made from surface photographs by Poly Haven (polyhaven.com, CC0). The rest is worked out here.

What was checked: 2.3 million points of moving parts were compared with where the web page puts them, over all forty turns. The worst was 0.99 mm off, on one rocker of the printer. The average was 0.006 mm. All forty numbers read from the wheels match ordinary arithmetic, in all eight columns.
