# VU-3D test files

Made in VU-3D (Psion Software Ltd, 1982), ZX Spectrum 48K, side A, in the Fuse emulator. Each `.tzx` holds one tape file as the program wrote it; the file has the same name as the tape header. Data files are `CODE 32812,12330`. `pictures/NAME.png` shows each file loaded again after a restart (Display, turned by hand so that the depth shows, except `viewed` and `shaded`, which show the view stored in the file).

Coordinates below are the cursor positions on the drawing board. Z is the plane number.

| File | What is in it | Vertices, faces |
|------|---------------|-----------------|
| `boxclosed.tzx` | Square, X 120-160, Y 72-112, planes 0 to 2, top closed | 8, 6 |
| `boxopen.tzx` | As `boxclosed`, top left open: the last face is missing | 8, 5 |
| `boxz4.tzx` | As `boxclosed`, planes 0 to 4 | 8, 6 |
| `triangle.tzx` | Triangle (120,72) (160,72) (160,112), planes 0 to 2, closed | 6, 5 |
| `frustum.tzx` | Square as `boxclosed`, reduced to half size on plane 1, closed on plane 2 | 12, 10 |
| `sheared.tzx` | Square, moved 34 to the right on plane 1, closed on plane 2 | 12, 10 |
| `hole.tzx` | Square 120-180 x 72-132 with a square 135-165 x 87-117 inside, planes 0 to 2 | 16, 12 |
| `two.tzx` | Two squares of side 30 side by side (X 120-150 and 170-200, Y 72-102), planes 0 to 2 | 16, 12 |
| `walk.tzx` | A four-sided figure about 42 square (X 40-84, Y 42-86) on planes 0 to 3, and a triangle (120,72) (162,72) (162,114) closed on plane 2 | 14, 11 |
| `modfirst2.tzx` | `boxclosed`, then Modify: Magnify once on plane 0, Next z to the end. Plane 0 is 48 square | 8, 6 |
| `modlast.tzx` | `boxclosed`, then Modify: Magnify once on plane 2, Next z. Plane 2 is 48 square | 8, 6 |
| `modfirst.tzx` | As `modfirst2` but left with Quit on the last plane: the first ring came out 44 square and at depth -1, not 0 | 8, 6 |
| `viewed.tzx` | `boxclosed`, saved after Display with ROT 021,021 | 8, 6 |
| `shaded.tzx` | `frustum`, saved after Display and Shade (light above right), ROT 042,035, MAG 2.25 | 12, 10 |
| `keep.tzx` | Picture > Keep: a `SCREEN$` of the frustum (MAG 1.62, ROT 014,014), title `frustum`. Not a model; load with `LOAD "" SCREEN$` | - |
| `print-frustum.png` | What Picture > Print sent to the emulated ZX Printer (the image file is the emulator's) | - |

## Bytes in these files that we did not draw

A data file is a fixed 12,330-byte stretch of memory, and the program as sold already has data there: Psion's example model (a goblet of 104 vertices and 91 faces, with a small cube, the same as side B's example). A save made straight after loading the program, with nothing drawn, is byte for byte the same as that part of the program's tape (checked on a file that is not included here, because it is Psion's sample and not our drawing). Side B's tape holds the same bytes.

Drawing a model overwrites only the start of each table. So in every data file here, whatever lies past the counts (vertices after the last one, faces after the last one), and the working tables until Display has run, are remains of Psion's model. A reader must go by the counts. See `../notes/format.md`.

## The film's drawing: a dinner bell

| File | What is in it | Vertices, faces |
|------|---------------|-----------------|
| `bell.tzx` | Data file `bell`, as saved in the film. Twelve-sided rings of radius 12, 13, 24, 27, 30, 32, 37, 44, 48 at planes 0, 8, 10, 14, 20, 50, 66, 76, 80, centre X=120 Y=072, top (the mouth) open. `pictures/bell.png`: loaded again after a restart | 108, 97 |
| `bellscr.tzx` | Picture > Keep: a `SCREEN$` titled `bell`, shaded (light above left), yellow on black. Not a model. `pictures/bellscr.png` is drawn from the file's bytes, not reloaded in the program | - |
