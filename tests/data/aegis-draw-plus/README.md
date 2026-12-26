# Aegis DRAW Plus 2.01 fixtures

Extensionless files are native drawings. All points below are in
drawing units. X runs right and Y runs up. The drawer field was cleared
when saving these files, so the drawing header holds a bare name.
Workbench icon files and host-side filesystem metadata are omitted.

| Native file | Contents |
| --- | --- |
| EMPTY | Blank drawing with bounds 0, 0, 168, 120 |
| LINE | Magenta segment from (15,15) to (50,45) |
| BOX | LINE plus a black rectangle from (60,10) to (90,25), layer A0 |
| FORMS | BOX plus a black circle centered at (120,20) with radius 21.2132, a black ellipse centered at (87.5,52.5) with radii 7.5 and 2.5, text TAB at (105,60), a closed triangle at (120,20), (135,35), (150,15), and a quarter arc centered at (30,65) with radius 15 |
| MARKS | FORMS plus a dimension from (60,10) to (90,10) and an open five-point freehand stroke above the line |
| LAYER | MARKS plus a black rectangle from (125,70) to (150,80) on B0 |
| STYLE | LAYER plus a crosshatched rectangle from (5,55) to (20,70) and a thin blue dashed segment from (65,35) to (90,40), both on B0 |
| GROUPED | STYLE with its upper-right B0 rectangle grouped into CLIP at (155,65) |
| PLACED | GROUPED with a second CLIP insertion at (60,45) |
| BRACKET | Standalone stepped outline with vertices (15,15), (15,70), (65,70), (65,45), (95,45), (95,15), holes centered at (30,30) and (50,55) with radii 5 and 10, and an 80-unit dimension from (15,5) to (95,5) |
| EDITBASE | Black rectangle from (20,15) to (40,25), and black circle at (70,25), radius 10. Both are on A0. |
| ARRAYED | EDITBASE plus two copies of the rectangle made with Edit > Array, at (50,30)–(70,40) and (80,45)–(100,55). Width step 30, height step 15, angle 0, two copies. |
| NUMEDIT | ARRAYED after Rotator turned the original rectangle a quarter-turn to approximately (20,35)–(30,55), and Drag it moved the last copy to (100,55)–(120,65). Adds a line made with Tab numeric entry at (110,25), length 22.5, angle 30°. Its far endpoint is stored as (129.486,36.25). |
| SHEET | Same entities as NUMEDIT. Format X = −10, Y = −5, Width = 180, Height = 105, Scale = 2. |
| ROWONE | EDITBASE plus a black line from (100,42) to (120,49) on B1. Enable B1 under Display > Layers Shown to see the line when reopening with startup settings. |
| COPYBOX | EDITBASE plus a pasted copy of the rectangle from (100,60) to (120,70). The circle was cut and restored with Undo. |
| REFLECT | NUMEDIT plus a reflection of its sloped line, mirrored to the right. The new endpoints are (140.514,36.25) and (160,25). |
| PARTFORM | GROUPED after a Numeric area edit selected only the CLIP instance. The selection width was halved and its angle set to 30°. The stock rectangle is unchanged. The saved insertion is near (132.655,73.0801), with scales near (0.5,1). |
| CURVES | Two black four-point Line paths on A0. The left uses (10,30), (25,50), (40,35), (50,50) with Smoothing off. The right repeats those vertices 80 units to the right with Smoothing on. |

CLIP.part contains the same reusable rectangle definition as GROUPED.
CLIP.LST is the application's text inventory of GROUPED with one CLIP.
Files ending in .hpic are application-generated IFF ILBM images.
Plot files ending in .hpgl are application-generated fit exports for
the HP 7475A.

The `pictures` directory has a native reopen view for every drawing by
stem. `CLIP.png` shows the standalone part loaded into stock and placed.

The geometry fixtures are accompanied by their 640 × 200 IFF bitmap
and HP 7475A fit plot unless noted otherwise. These are output files,
so their corresponding native reopen view is the one to use in DRAW Plus.
EDITBASE also has a 640 × 400 IFF export, EDITBASE-hires.hpic, and
fit plots for the Epson HI80 (.epson), Mannesmann PIXY 3 (.pixy), and
Houston Instruments DMP 52 MP (.dmp).

| Resource | Contents |
| --- | --- |
| TINT.hcol | 96-byte palette export for the medium-resolution display, with 16 RGB entries. It contains a color map and no image data. Open with Project > Open > Colors. |
| SETBASE | Settings export with 5 × 5 numeric grid spacing. |
| SETGRID | Same settings as SETBASE except for 10 × 7 grid spacing. Use Project > Open > Settings. The view can recalculate the visible grid at a different zoom. |

TINT.png shows the color requester after loading TINT.hcol. SETBASE.png
and SETGRID.png show Grid Size after loading the respective settings.

Garden tool rack from the film
