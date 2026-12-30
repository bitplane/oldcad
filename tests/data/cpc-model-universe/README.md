# Test drawings, made in Model Universe (Arnor, 1986)

The program's own model files as they are on the CPC disk (128-byte AMSDOS header, type &57, obfuscated; see
`../notes/format.md`). The program adds no extension. Each `.png` is the file opened again after a restart, in design
mode: a front view (x right, y up), so depth (z) doesn't show and LINEZ looks empty.

| File | Contents |
|---|---|
| LINEX | one line (0,0,0)-(40,0,0) |
| LINEY | one line (0,0,0)-(0,40,0) |
| LINEZ | one line (0,0,0)-(0,0,40) |
| LINEN | one line (0,0,0)-(-40,0,0) |
| SQUARE | 4 lines, corners (0,0,0) (40,0,0) (40,40,0) (0,40,0) |
| CUBE | SQUARE after EXTEND, distance 40, join y: 12 lines, 8 vertices, z 0 and 40 |
| CIRCLE8 | CIRCLE, plane xy, radius 40, 8 sections: 8 lines, centre (0,0,0) |
| SKEW | one line (0,0,0)-(40,19,10); the base of the four below |
| VIEW1 | SKEW after VIEWPOINT 1: (0,0,0)-(-10,19,40) |
| VIEW3 | SKEW after VIEWPOINT 3: (0,0,0)-(40,10,-19) |
| BIG20 | SKEW after ENLARGE 20: (0,0,0)-(80,38,20), stored factor 2 |
| POSX20 | SKEW after POSITION x20: (20,0,0)-(60,19,10), stored position x 20 |
| STAND | the film's bandstand: 75 lines, 55 vertices, stored position y -60, scale 1. Six-sided floor and two EXTEND copies (heights 0, 10, 50, 60 above the floor, floor radius 60), rail at 25, ramp 30 wide from z -52 to -82, six-sided eaves of radius 70 at height 60, six rafters to a peak at 90, flag, stick fiddler. 5 units are a foot |

STAND is not a copy off the disk image: the emulator used (MAME) keeps disk writes in memory only. The CPC was
restarted, the file read back through AMSDOS, and the 128-byte header (checksum recomputed) and obfuscation put back.
`STAND.png` is it loaded in the program after a restart.


`CUBE_PLOT.txt` is the plotter text (OUTPUT > BASIC, captured from the printer port) of a cube made like CUBE, in
the starting display view: setup commands, 12 `M`/`D` pairs, `H`, `A`, CR LF line ends. `CUBE_PLOT.png` is that view
on screen (not the file opened again: the program doesn't read plotter text).
No screen dump is here.
