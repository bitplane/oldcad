# DRAW 2000 V1.00 test drawings

All geometry was made from scratch in DRAW 2000 V1.00 and saved by the
program. Native drawings are extensionless. The host copy of the
standalone part has a .part suffix for clarity. The Amiga saved it
as CLIP. Coordinates below are drawing units.

| File | Content |
| --- | --- |
| EMPTY | Blank drawing with bounds (0, 0) to (168, 120) |
| LINE | Line from (20, 15) to (85, 45) |
| RADIUS | LINE plus a circle at (105, 25) with radius 15 |
| FORMS | RADIUS plus rectangle (125, 15) to (150, 35), triangle (30, 55), (45, 75), (55, 60), quarter arc at (80, 65) radius 15, ellipse centered at (122.5, 67.5) with radii 12.5 and 7.5, label at (20, 85), horizontal dimension from (20, 10) to (65, 10), and a four-point freehand stroke above the ellipse |
| STYLE | LINE plus a thick dashed line from (25, 60) to (75, 80) and a diagonal hatch rectangle from (110, 25) to (145, 50) |
| LAYERS | STYLE plus a cyan B0 circle at (110, 75) with radius 15 |
| GROUPED | The original diagonal and a thick dashed cyan rectangle from (40, 25) to (65, 40), grouped into a CLIP part and referenced at (90, 50) |
| CLIP.part | Standalone definition from GROUPED, with local bounds (-70, -35) to (-5, -5) |
| CLIP.LST | Part inventory emitted from GROUPED |

See the format notes for the actual bounds, attribute values and
point order in the saved records. The paths embedded in the native
headers are Amiga drawer names.

Each native drawing also has a matching .hpgl fit plot and .hpic
bitmap. The plots use the HP 7475A driver with the grid hidden.
The EMPTY bitmap shows the visible grid. The other bitmaps show
the drawing with its grid hidden.
LINE.epson is the same diagonal plotted with the Epson HI80 profile.

## Exact entry and editing drawings

Coordinates here are drawing units. Every file was saved in DRAW 2000 after
creating or editing the geometry there. The position of a closed path's
starting point and the order of serialized vertices may change after a
save and reopen.

| Drawing and reopen picture | Content |
| --- | --- |
| PRECISION | Line starting at (60,40), length 30, angle 30°. Circle at (30,30), radius 12. Rectangle from (100,25) to (135,45). Ellipse centered at (120,75), radii 14 and 8. Arc at (55,75), radius 18, from 20° to 115°. Horizontal 45-unit dimension from (105,15). Open path through (25,75), (35,75), (30,95). All made with Escape entry. |
| ARRAY | PRECISION plus two copies of its circle made with Edit > Array. The step is (35,-5), with zero angle, so the additional centers are (65,25) and (100,20). The radius remains 12. |
| MIRROR | PRECISION plus a right mirror of its open path across X=40. The added path goes through (55,75), (45,75), (50,95). |
| NUMERIC | PRECISION with its rectangle moved, narrowed and turned by Edit > Numeric. The original selection origin was (95,20), width 45, height 30. The requested result used origin (92,35), width 34, height 30 and angle 20°. The resulting path has bounds (86.9995,40.9905) to (118.690,68.8289). |
| COPY | PRECISION with a second radius-12 circle centered at (90,45), made by Edit > Copy and Paste. |
| ANGLES | One connected line through (20,40), (50,70), (80,45), (110,75). |
| SMOOTH | Same four vertices as ANGLES with Smoothing on. The only entity attribute that changes is flags, from 0 to 2. |
| PARTFORM | GROUPED's CLIP instance transformed with Edit > Numeric. The definition stays the same. Its reference has insertion (106.286,117.455), scales (0.826667,0.999995), and rotation 25°. |

Reopen views for the first set are EMPTY,
LINE, RADIUS,
FORMS, STYLE,
LAYERS, GROUPED and
CLIP placed after loading its standalone definition.

SHEET retains LINE's geometry with a sheet origin
of (-10,-5), width 120, height 85 and scale 10. The native header
records width and height separately from the origin. `SHEET.hpgl` is the
fit plot and `SHEET-scale.hpgl` is an HP 7475A plot to scale. The latter
draws from (3000,2000) to (9500,5000) in plotter units.

The new drawings have matching HP-GL fit plots and high-resolution ILBM exports.
The new files `LINE.apple`, `LINE.dmp`, `LINE.pixy` and `LINE.sp1200`
plot the original diagonal with the Apple size A, HI DMP 52 MP,
Mannesmann PIXY 3 and Enter Computer SP1200 profiles respectively.

`SETGRID.settings` is a Settings resource with
grid spacing X=4 and Y=7, a white background, a hidden grid and the
HP 7475A profile. Grid settings after an emulator restart.

`TINT.hcol` changes swatch 3, the pen used in SHEET,
from neutral gray to muted red. SHEET after loading the palette. This is an ILBM palette resource containing a color map.
Its header has the unusual size and depth bytes emitted by the program.
`SHEET-medium.hpic` is a complete 640 × 200 bitmap of SHEET with that
palette applied, from the Medium view.

MOTION starts from PRECISION and exercises
the single-object Drag it, Clone, Sizer and Color tools. The rectangle
moves to (115,45)–(150,65). The first circle becomes cyan and grows
to radius 16.759, centered at (34.759,34.759). Its independent clone
keeps radius 12 with center (72.0838,21.3207).

BREAKOUT is GROUPED after using Explode
on the B0 CLIP instance. The diagonal and cyan rectangle retain
their positions and are independent paths on B0. The file retains
the unused stock definition with part header value 65535.
