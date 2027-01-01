# LandScape 1.0 test drawings, one of each

**Program:** LandScape V1.0 by Steve Goddard (Amiga, 1991), on an emulated Amiga 1200 (FS-UAE 3.2.35, Kickstart 3.1, 8 MiB fast RAM, PAL). The plain first set in `..` is not repeated here.

**Formats:** the program writes two. **Data** (`.dat`, its own format, our choice of extension) and **IFF** ILBM screen pictures: `plan-*.iff` from the editor's Save → IFF, `view-*.iff` from the finished perspective's Save (IFF). There is no DXF, plot or text export.

**How they were made:** every shape was clicked with an absolute-position mouse on the 640 × 256 screen, so the coordinates below are exact. Data files: New, draw, Project → Save → Data. Pictures in `pictures/` (same name as the file, `.png`) show each `.dat` after an emulator restart, New and Open; the `.iff` pictures are the files decoded with FFmpeg. Each `.dat` was then saved again under another name: all 34 came out byte for byte the same. **The two empty files do not open:** the program exits with "Error while reading from file." (`pictures/empty-open-error.png`).

Some pictures are identical on purpose, because the difference is only in the file: `base` / `boundary-ccw` (point order); `lawn-two` / `lawn-two-swapped` (record order); `lawn-second-only` / `lawn-first-deleted` (no difference at all); `plant-tree` / `-after-blue` / `-no-fast-ram` / `plant-twice` (one field, or a second plant on the same spot).

**Coordinates** are as stored: drawing pixels relative to the origin, X right, Y down. Centimetres = pixels × scale. Unless a row says otherwise the scale is 1, the origin is (41, 20), and the **base** boundary is the 400 × 150 rectangle (0,0) (400,0) (400,150) (0,150), closed by a fifth point repeating the first. "R" is the rectangle (60,30) (220,30) (220,100) (60,100); "L2" is (260,50) (360,50) (360,130) (260,130).

| File | Contents | Pair with, and what differs |
| --- | --- | --- |
| `base.dat` | The base boundary only. 74 bytes. | |
| `empty-fresh.dat` | Saved straight after starting, nothing drawn. 44 bytes: origin 0, scale word 0, and one **null record** (type 0, no points) in the lawn list. | |
| `empty-after-new.dat` | Saved after New. As above, but the origin (41, 20) of the garden before it is still there. | `empty-fresh`: origin only |
| `boundary-ccw.dat` | Base clicked anticlockwise: (0,0) (0,150) (400,150) (400,0). | `base`: point order |
| `boundary-from-bottom-right.dat` | Base clicked from its bottom-right corner: origin (441, 170), points (0,0) (-400,0) (-400,-150) (0,-150). | `base`: origin, negative coordinates |
| `boundary-close-off.dat` | Closing click 3 left and 2 up of the first corner: origin (38, 18), points (3,2) (403,2) (403,152) (3,152). | `base`: origin is the closing click, not the first point |
| `boundary-triangle.dat` | Origin (241, 20). (0,0) (200,150) (-200,150). | |
| `boundary-l-shape.dat` | (0,0) (200,0) (200,80) (400,80) (400,150) (0,150). | |
| `boundary-full-screen.dat` | The largest tried: origin (2, 2), (0,0) (637,0) (637,242) (0,242). | |
| `scale-1000.dat` | Base with 1000 typed as "cms across": 1.5625 cm per pixel, word `c8 00 00 41`. | `base`: scale word |
| `scale-5.dat` | 3200 across: 5 cm per pixel, `a0 00 00 43`. | `base`: scale word |
| `scale-y500.dat` | 500 typed as "cms down": 500/246 = 2.0325… cm per pixel, `82 14 d0 42`. | `base`: scale word |
| `scale-large.dat` | 64000 across: 100 cm per pixel, `c8 00 00 47`. | `base`: scale word |
| `lawn-rect.dat` | Base and a lawn R. | `path-rect`, `earth-rect`: type and list |
| `path-rect.dat` | Base and a footpath R. | |
| `earth-rect.dat` | Base and an earth patch R. | |
| `lawn-triangle.dat` | Lawn (140,30) (220,100) (60,100). | |
| `lawn-concave.dat` | Lawn (60,30) (220,30) (220,60) (140,60) (140,100) (100,70) (60,120). | |
| `lawn-bowtie.dat` | Self-crossing lawn (60,30) (220,100) (220,30) (60,100). | |
| `lawn-outside.dat` | Lawn partly outside the boundary: (-30,-14) (100,-14) (100,40) (-30,40). | |
| `lawn-two.dat` | Lawns R then L2. | |
| `lawn-two-swapped.dat` | Lawns L2 then R. | `lawn-two`: record order is drawing order |
| `lawn-second-only.dat` | Lawn L2 only. | |
| `lawn-first-deleted.dat` | R, L2, then R deleted. Byte for byte the same as `lawn-second-only.dat`: deletion leaves no trace. | `lawn-second-only`: nothing |
| `lawn-32-sides.dat` | 32 points on an ellipse, centre (200,75), radii 80 and 60: point i is (round(240 + 80 cos(2πi/32)) - 40, round(105 + 60 sin(2πi/32)) - 30). | |
| `lawn-260-clicks.dat` | 260 points were clicked in two zigzags. The program closed the area by itself after the **251st**; 252 points are stored with the closing one, count byte `fc`. In order: (10,75); then (22 + 2i, 20 + 10 (i mod 2)) for i = 0…129; then (22 + 2i, 120 + 10 (i mod 2)) for i = 128 down to 9. | |
| `plant-tree.dat` | Base and a Dwarf Deciduous (code 3) at (100,60). | |
| `plant-hedge.dat` | A Small Hedge (code 12) there instead. | `plant-tree`: type code |
| `plant-tree-after-blue.dat` | The same tree, placed after choosing a Blue flower (without planting it): colour field 3. | `plant-tree`: one byte. Trees carry the chooser's colour. |
| `plant-tree-no-fast-ram.dat` | The same tree, made on an Amiga with no fast RAM. The last word of the record is `00 00 18 7c`, not `00 20 23 94`. It reopens and resaves unchanged on the 8 MiB machine. | `plant-tree`: the unidentified word is a memory address |
| `plant-outside.dat` | A Dwarf Deciduous outside the boundary at (-25,-14). | |
| `plant-twice.dat` | Two identical Dwarf Deciduous at (100,60). | `plant-tree`: count and one more record |
| `plants-three.dat` | Trees at (100,60), (200,60), (300,60). | |
| `plants-middle-deleted.dat` | The same with the middle one deleted: two records. | `plants-three`: record gone |
| `plants-300.dat` | 300 plants, 15 rows of 20, placed row by row, left to right, X = 10, 30 … 390. Rows at Y = 10, 19 … 136: codes 3 to 14 in order (colour 0), then Medium Flower orange (15, colour 1), Rose yellow (16, 2), Rose multi (16, 4). 5474 bytes. | |
| `everything.dat` | Base; earth (10,10) (390,10) (390,140) (10,140); lawns (30,30) (160,30) (160,120) (30,120) and (240,30) (370,30) (370,120) (305,75) (240,120); footpath (175,-14) (225,-14) (200,75) (225,165) (175,165) (150,75). Then one plant of each code 3 to 16: codes 3–9 at Y = 45 and 10–16 at Y = 105, both rows at X = 30, 80, 130, 180, 250, 300, 350. Small Flower blue, Medium Flower yellow, Rose red; the others have colour field 3 (left over). | |
| `plan-everything.iff` | Editor picture of `everything.dat` (640 × 256, 16 colours, ByteRun1). | `everything.dat` |
| `view-everything-top.iff` | Its perspective from overhead (t1 = 0, t2 = 90, looking at the middle). The 5 m trees hide much of a 4 m garden. | |
| `view-everything-40.iff` | t1 = 0, t2 = 40. | `view-everything-top`: viewpoint |
| `view-everything-side.iff` | t2 = 40 and nine → steps (t1 = 90). | `view-everything-40`: azimuth |
| `plan-lawn-bowtie.iff` | Editor picture of `lawn-bowtie.dat`. | `lawn-bowtie.dat` |
| `view-lawn-bowtie-top.iff` | Overhead: both triangles of the crossed outline are filled. | |
| `view-lawn-concave-top.iff` | Overhead: the notches are left empty. | |
| `view-lawn-outside-top.iff` | Overhead: the lawn is drawn whole, not clipped at the boundary (which is never drawn). | |

## Not here

- The fifth list (between earth and plants) is zero in every file: the released program has no tool that fills it.
- Colours, line styles, layers, text, dimensions, curves, groups, symbol libraries, moving and turning: LandScape has none of these.
- A boundary or area with more than 251 clicked points cannot be made. Scales below 1 cm per pixel cannot be typed (a value under 640 across goes back to 640).

## Reader

`../../notes/tools/read_landscape.py` reads all the `.dat` files (the two empty ones as one null record) with no warnings, and every coordinate, type, colour and scale above was compared with it by script.
