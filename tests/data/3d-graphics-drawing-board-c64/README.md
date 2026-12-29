# Test drawings: 3D Graphics Drawing Board (C64; Novotrade 1985, by Hires Soft: Hegedus, Jaszay, Klement, Sumegi)

Made in the program. `drawings.d64` holds the files as the program wrote them; `*.seq` are the same files copied off
(`cube`, `cubeline` come from the save test). `*.svg` is the front view **decoded outside the program** by
`../notes/tools/readobj.py`, not a screen picture. Coordinates below are as on the status line (y upwards).

| File | Contents |
| --- | --- |
| xline | one line (0,0,0)-(8,0,0) |
| liney | one line (0,0,0)-(0,8,0): differs from xline in direction only |
| linez | one line (0,0,0)-(0,0,8) |
| box | one box, corners (0,0,0) and (8,6,4) |
| cube | one **flat** box (both corners at z=0), corners (3,-1) and (24,-22) |
| cubeline | cube plus one line: two subparts |
| cube3d | a real cube, corners (-20,-20,-20) and (20,20,20) |
| pyramid | 4 sides, base centre (0,-20,0), radius 25, apex (0,30,0) |
| prism | 6 sides, base centre (0,-20,0), radius 25, other end (0,30,0) |
| body | two subparts: box (-60,-20,0)-(-20,20,30), and 4-sided pyramid, centre (30,-20,15), radius 25, apex (30,30,15) |
| onepart | "save data, subpart" of the box of body (8 points, 12 lines): name starts $D7, no subpart table |
| plot-body-1520.bin, .png | the plotter commands the program sent to device 6 for body, and those lines drawn outside the program |
| picture-body.bin | "save picture" (icon 4.4) of body seen at perspective 10; not decoded |
| print-body-mps801.bin, .png | what the program sent to an MPS-801 printer for body, and its dots drawn outside the program |

Each `NAME.png` is the file loaded back into the program in a new VICE session (from a snapshot taken just after a cold start,
nothing drawn): left as loaded, seen from the front; right turned on screen with beta/gamma (not saved). The point, line and
subpart counts read from memory after loading matched the file. The points and lines of cube3d, pyramid, prism and body are
as decoded by `../notes/tools/readobj.py`. A missing PNG means that file was not reloaded this way.
