# 3D Mini-Painter test files
Made with 3D Mini-Painter (Volker Nordhoff, CPC Amstrad International) on a CPC 6128. All written by the program itself.
| File | Content (step; points x y) | Picture |
|---|---|---|
| CYL6.3D | 60; 75 3, 75 100 | cyl6.png (hexagonal prism) |
| CYL4.3D | 90; same points (only the step differs) | cyl4.png (square) |
| CYL7.3D | 51; same points (only the step differs) | cyl7.png (heptagon, rings not closed) |
| CONE6.3D | 60; 75 3, 50 100 (only one x differs from CYL6) | cone6.png (tip on the axis) |
| GLASS.3D | 60; 61 3, 61 26, 73 38, 68 42 (drawn in the program's editor) | glass.png |
| GLASS.PIC | menu 4: screen dump of GLASS in mode 2, AMSDOS header (load &C000, 16384 bytes) | glass.png (the .PIC loaded back) |
GLASS was drawn with the editor; the other four had their values set from BASIC and were then saved with menu 3.

## Sand glass (drawn for the film)
| File | Content | Picture |
|---|---|---|
| SANDGLAS.3D | angle step 45 (8 corners), 17 points, x y in drawing order: 138 4, 142 11, 106 11, 125 22, 130 34, 122 46, 96 56, 62 63, 58 66, 62 68, 96 75, 122 86, 130 98, 125 110, 106 120, 142 120, 138 127 | sandglas.png (loaded again after a restart) |
| SANDGLAS.PIC | menu 4: screen dump of the same in mode 2 (load &C000) | the same figure |
The film drew these points with the editor; this copy of the files was saved by the program in Caprice32 after the same points were set from BASIC.
