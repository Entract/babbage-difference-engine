# The engine at its real size in a workshop, for a screen or a headset

These programs make the data of `web/vr.html`. Nothing here decides how the engine works. They take the shapes, the movement and the numbers from the same code as the other pages, write them down in small form, and work out the light of a room that stands still.

Order, with `V` as a working folder outside git (about 90 MB) and `MESHOPT` pointing to `meshopt_simplifier.js` of the npm package meshoptimizer 1.3.0 (MIT licence):

| Step | What it does | Takes about |
|---|---|---|
| `node rows.mjs V 40` | runs the contact engine for forty turns, 8 columns of 31 wheels, and keeps its whole state for every degree | 14 minutes |
| `node shapes.mjs V V` | all 4,887 solids that the page draws: 8.2 million triangles brought down to 1.57, 1.17 and 0.61 million, off by no more than 0.3, 1 and 3 mm | 1 minute |
| `node room.mjs V` | the room of the film: floor, walls, windows, roof glass, sun, and an easel with a blackboard | 10 seconds |
| `dotnet light/out/light.dll V` | light on floor and walls, light at 205,200 points in and around the engine, what the metal mirrors, small shadows in corners | 4 minutes |
| `node moves.mjs V V 40` | which solids move as one, about which axis, and how far at each degree | 2 minutes |
| `node pack.mjs V ../../../../site/vr` | everything in one file of 6.4 MB, and nine small pictures | 1 minute |
| `node strikes.mjs ../../../../site/vr` | when, where and how hard something knocks during the forty turns, read from that file: `strikes.bin`, 46 kB | 5 seconds |

Build the light program with `dotnet build -c Release -o light/out` (.NET 9). `FINE=1` sets its quality, `THREADS=6` how many threads it uses.

`page.mjs` loads the code of the web page in Node, so that the parts stand where the page puts them.

**Sounds.** A part that starts from rest within one degree is struck; one that comes to rest within one degree meets a stop. Its size and its change of speed say how hard. `web/vr-sound.js` turns that into short knocks made in the page: lower for a large part, higher for a small one. How they sound is made up; no recording of an engine is in them. The music, `aria.m4a`, is the Aria of Bach’s Goldberg Variations played by Kimiko Ishizaka (Open Goldberg Variations, 2012, CC0), made smaller with ffmpeg.

`boards.webp` and `plaster.webp` are made from surface photographs by Poly Haven (polyhaven.com, CC0). Everything else is worked out here.

What was checked: 2.3 million points of moving parts were compared with where the web page puts them, over all forty turns. The worst was 0.99 mm off, on one rocker of the printer. The average was 0.006 mm. All forty numbers read from the wheels match ordinary arithmetic, in all eight columns.
