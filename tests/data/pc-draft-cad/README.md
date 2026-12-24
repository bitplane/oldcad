# PC-Draft-CAD test drawings

These were all drawn for these tests in PC-Draft-CAD 3.06g (DOS, shareware, 1993), in an emulator. The program saved every one of them. Only the file names were changed, from capitals to small letters. None of the program's own drawings, libraries or patterns are in them.

- `NAME.dwg`: the drawing. This isn't AutoCAD's format.
- `NAME.lib`: the objects of **one layer**, the current one, as a library. The program can't save them all in one.
- `NAME.cav`: CAVE, the program's own text form. It loses things, see below. The `.dwg` is the one to go by.
- `screen/NAME.png`: what the program shows after opening `NAME.dwg`, with the menu line and panel away: the whole 640x480 screen, in white on blue, with the font SIMPLEX and dimensions in feet and inches. Pixels are square. One screen pixel is 4 units, except in `layers.png`, where it's 2. The corner of an arrow at the bottom right is the cursor, and the small squares at the starts of smooth curves are only on the screen.
- `printed/NAME.plt`: HPGL from `HPGL-DRV.EXE` with the paper setting `HPSF-A.CFG`, and `smithy.wpg`: WordPerfect Graphics at scale 4. They're references for the exact shapes, not inputs. Letters are drawn as lines in them, in the program's font.

There is no `.lib` or picture for `empty`. The program has no DXF export in this version.

Positions are drawing units. X goes right and **Y goes down**. One unit is 1/16 inch, unless said otherwise. An object's points are kept relative to its origin, and "at" below is where the origin is put. Turns are in degrees, anticlockwise. In the files, an object that was started by name begins with a point at 0,0.

**What the files don't hold:** the font, the unit that dimensions are shown in, and the colours belong to the program's settings. `screen/smithy-film.png` is the workshop as it was when it was drawn, with the font SANS. Texts, joined lines and smooth curves also have a few bytes that are addresses in the program's memory. They can change each time that a file is saved, and mean nothing.

## The workshop

**`smithy.dwg`**: a floor plan of a blacksmith's workshop, drawn at hand speed with mouse and keys in one go. Named `smithy`, 1 unit is 1/8 inch, 3 layers, 12 objects.

Layer 1, no name: one object without a name at 14784,13488, line width 8. Double lines, 96 apart, with the numbers of their two ends:

- 0,0 to 1920,0 (1,1); 0,0 to 0,1056 (1,1); 0,1056 to 1008,1056 (2,0); 1488,1056 to 1920,1056 (0,2); 1920,0 to 1920,192 (2,0); 1920,576 to 1920,1056 (0,2)
- the window: box 1872,192 to 1968,576, line 1920,192 to 1920,576
- the door: lines 1008,1008 to 1008,1104; 1488,1008 to 1488,1104; 1008,1104 to 1008,1344; 1488,1104 to 1488,1344; quarter arcs round 1008,1104 and 1488,1104, radius 240

Layer 2, `fittings`, line width 4:

| Object | Placed at | What it's made of |
|---|---|---|
| `forge` | 14984,14120 turned 90 | boxes -192,-144 to 192,144 and -48,-128 to 48,-64; circles round 0,32 (radius 64), and -16,16, 16,48 and -16,64 (radius 16); a joined line in style 2: -48,-64; -160,112; 160,112; 48,-64 |
| `bellows` | 14984,13780 | bent curves 0,96 to 0,-144, pulled to -224,-112 and to 224,-112; box -16,96 to 16,144; lines 0,-144 to 0,-176 and 0,64 to 0,-112 |
| `anvil` | 15520,14012 | circle round 0,0, radius 96; boxes -64,-32 to 96,32 and 64,-16 to 80,0; bent curves -64,-32 to -160,0 pulled to -128,-32, and -64,32 to -160,0 pulled to -128,32 |
| `barrel` | 14920,14412; 15096,14412 turned 60 | circles round 0,0, radius 80 and 64; smooth curve -32,0; -16,-16; 16,16; 32,0 |
| `bench` | 16552,13872 turned -90 | boxes -240,-96 to 240,96 and 112,64 to 208,128; lines from -240 to 240 at y -32 and 32; 160,128 to 160,176; 128,176 to 192,176 |
| `bars` | 15440,13596 | five lines from -240 to 240 at y -32, -16, 0, 16, 32; boxes -176,-48 to -144,48 and 144,-48 to 176,48 |
| `hammer` | 16552,13744 turned 70, size 0.5; 15680,13880 turned -30, size 0.5 | boxes -32,-64 to 32,64 and 32,-16 to 224,16 |
| `shoe` | size 0.5: 15812, 15924, 16036 and 16148,13600; 15660,14340 turned 140. Size 1: 14920,13208 and 16564,13208 | smooth curves -64,112; -96,0; -64,-80; 0,-112; 64,-80; 96,0; 64,112 and -32,112; -48,0; -32,-48; 0,-64; 32,-48; 48,0; 32,112. Lines -64,112 to -32,112; 32,112 to 64,112; -64,-32 to -64,64; 64,-32 to 64,64 |
| `floor` | 15744,14112 | box 0,0 to 576,384, and the same area filled with object 10, `brick` |

Object 10, `brick`, is only a pattern and isn't placed: lines 0,0 to 128,0; 0,64 to 128,64; 0,0 to 0,128; 64,0 to 64,128; 0,32 to 64,32; 96,0 to 96,64; 32,64 to 32,128; 64,96 to 128,96.

Layer 3, `figures`: object `words` at 14784,13488. Dimensions of size 0.7: level, 0,0 to 1920,0, with its line at y -92; upright, 1920,0 to 1920,1056, at x 2044; level, 1008,1104 to 1488,1104, at y 1440. Texts of size 0.6: FORGE 388,800; BELLOWS 336,312; ANVIL 644,684; WATER 432,952; BARS 604,240; BENCH 1316,412. THE SMITHY, size 1.4, at 464,-276.

- `smithy.lib`: the nine placed objects of `fittings`. The fill in `floor` still asks for object 10, which isn't in the library.
- `smithy.cav`: **the program can't read this one back.** It stops at the barrel, whose smooth curve has lost its points, and hangs. It did so both times.
- `smithy-prices.dat`: `OBJCOST.DAT`, the price list for the program's cost report: a name on one line and its price on the next. **The prices are invented.**
- `smithy-cost.txt`: the report, from `OBJCOST DWG\SMITHY.DWG`. It counts how often each object is placed: 60.45 in all.

## One thing at a time

The first object has no name, unless said otherwise.

**`empty`**: a new drawing, saved at once. No layers and no objects.

**`shapes`**: one of each kind, first object at 14800,13100:

| Kind | Points |
|---|---|
| line | 14800,13100 to 15000,13200 |
| box | 15100,13100 to 15300,13200 |
| circle | centre 15500,13160, radius 80 |
| circle through 3 points | 15700,13200; 15780,13120; 15860,13200 (kept as centre 15780,13200, radius 80) |
| arc, a quarter | centre 16000,13200, from 16100,13200 to 16000,13100 |
| arc, three quarters | centre 16300,13200, from 16380,13200 to 16300,13100 |
| ellipse | in the box 16500,13100 to 16800,13200 |
| bent curve | 14800,13500 to 15100,13500, pulled to 14900,13400 |
| joined line | 15200,13400; 15300,13500; 15400,13400; 15500,13500 |
| smooth curve | 15600,13400; 15700,13500; 15800,13400; 15900,13500 |
| line and a parallel one | 16000,13400 to 16200,13500, and the copy through 16100,13400 |

**`curves`**: bent curves 14800,14400 to 16600,14400 pulled to 15400,13200, and 14800,14600 to 15600,14600 pulled to 16400,14500. Smooth curves through 7 points (14800,13200; 15000,13600; 15300,13300; 15360,13900; 15900,13700; 16200,13100; 16500,13400), 3 points (14900,13900; 15100,14200; 15200,13900; the program itself shows nothing for it) and 2 points (16500,13700; 16800,13900).

**`dblends`**: double lines, 64 apart. 16 level ones, 300 long, in 4 rows from 14800,13160, 500 apart across and 200 down: the row is the first end's number (0 to 3), the column the second's. Below, 4 upright ones, 14800,14000 to 14800,14300 and on every 300, with 0,0 1,1 2,2 3,3. One slanting, 16100,14000 to 16400,14300, ends 1,2.

**`slants`**: slanting double lines, starting at 15000,13500 and every 300, going by (400,100), (300,300), (100,400), (-100,400), (-400,100), (300,-200), with ends 0,1 1,2 2,3 3,0 0,1 1,2.

**`styles`**: left: line styles 1 to 7 as level lines, 14800 to 15600, y 13100 to 13700. Below, a box and a circle in style 2 and an arc in style 3. Right: widths 1, 2, 4, 8, 16, 32 as level lines, 15800 to 16600, y 13100 to 13600, and a box and a circle in width 32.

**`text`**: every letter and sign from the keyboard in four lines at size 0.8, x 14800, y 13200 to 13500 (the accent grave and the tilde were asked for but didn't arrive). "Half" 0.5, "One" 1, "Three" 3 at y 13700. "Turn" at 0, 45, 90, 180, 270 and -30 degrees at y 14200.

**`dims`**: level dimensions of size 1 and 0.6, an upright one of 0.5, between chosen places. Two slanting lines, 320 by 160, with a level and an upright dimension taken from the line.

**`fills`**: two small objects of ours, `tile` (a cross, 40 x 40) and `ring` (a circle in a box, 40 x 40), and an object `areas` with two areas filled with them: 14800,13400 to 15200,13700, and 15400,13400 to 15810,13690, which isn't a whole number of rings. A box round the first.

**`layers`**: named `layertst`, scale 0.125. Three layers: `first` with a nameless object (a box), `hidden`, **off**, with `disc` (a circle), and `third` with `slope` (a line and the text "Layer 3"). Saved from view 3, zoomed in. `screen/layers.png` shows that view, and `screen/layers-view1.png` the whole drawing. `layers.lib`, `layers2.lib` and `layers3.lib` are the libraries of the three layers, in that order.

**`objects`**: `arrow` (3 lines, an arc, the text "Go") placed 6 times: as it is, turned 30, turned 90, size 2, size 0.5 turned -45, size 1.25 turned 180. `mirrored`, a copy of it, mirrored left to right, once.

## Two small whole drawings

Drawn at hand speed with the mouse.

**`shed`**: plan of a small shed, 1 unit is 1/8 inch, 4 objects, line width 1. The nameless one at 15024,13440: double lines, 48 apart, 0,0 to 960,0 (ends 1,1); 0,0 to 0,672 (1,1); 960,0 to 960,672 (2,2); 0,672 to 384,672 (2,0); 624,672 to 960,672 (0,2); a door leaf, 384,672 to 384,432, with a quarter arc round 384,672; a bench, box 96,48 to 864,192. `pot`, a circle round -16,20 with radius 48, at 15232, 15376, 15520 and 15664,13564. `slab`, box -16,-4 to 32,44, at 15232,14260. `path` at 15424,14164: an area -16,-4 to 224,284 filled with `slab`, dimensions of 120 inches and 84 inches (10 and 7 feet), texts SHED at 336,-288, size 0.8, and BENCH at -288,-432, size 0.6.

**`rose`**: a rosette round 15840,13984, 3 objects. `petal`, 8 times, every 45 degrees: two bent curves from 0,0 to 0,-560, pulled to -280,-320 and to 280,-320, and a line 0,-160 to 0,-400. `leaf`, 8 times, turned 22 and then every 45: a line 0,-480 to 0,-680 and a circle round 0,-720, radius 40. `ring`: circles of radius 120 and 836, line width 8.

## Reading them back

Every `.dwg` was opened in the program and saved again. All came out the same, apart from the memory addresses, except `empty`. It opens, and can be drawn on and saved. Saved again with nothing drawn, it hangs the program, which writes a file that doesn't stop growing. It did so both times.

Every `.lib` was loaded into the program, and its first object placed in an empty drawing. It was the same each time.

Every `.cav` was read into an empty drawing, and all but `smithy` could be saved as `.dwg` and compared:

- `empty`, `dblends`, `slants`, `dims`, `styles`, `fills`, `shed`, `rose`: every shape is there. The points at the origins are left out, arcs have only four decimals, and the nameless object of `shed` and `layers` is called `1`.
- `layers`: the hidden layer comes back shown.
- `objects`: two lines of `mirrored` come back wrong. The file leaves out a number that is the same as before, and the program fills in 100 where 0 was meant.
- `text`: only the first four texts come back, and the fourth is cut short. It holds a semicolon, which is what separates things in the file.
- `shapes`, `curves`, `smithy`: **joined lines and smooth curves have only their first point**, then two numbers, the second of them a memory address. The other points are lost.
