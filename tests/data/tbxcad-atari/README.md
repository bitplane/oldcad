# tbxCAD 2.23 demo (Atari ST): test files

tbxCAD: programming by Tony Biasutti, (c) tbxEngineering 1992, 1993; the DXF converter also names Peter Zalesak and ABC Solutions, 1993.

**The demo cannot save drawings.** Every `.TBX` here was written by the supplied converter `TBX_DXF.PRG` from our own `.DXF` of the same name (made by `../notes/tools/mkdxf.py`; `LINEBOX` comes from the first save test). Each was converted in its own converter run. Each `.png` is that `.TBX` loaded into the demo (`Files > Load`, then `Extras > Zoom All`), 640x400 mono. The small `+` marks the origin; Y points up. `TBXCAD.DEF` was written by the demo itself (`Files > Save Settings`), with settings as shipped.

Coordinates below are DXF units, which are also tbxCAD units. All entities are on layer 0 unless said.

| name | in the DXF | in the TBX (what differs from the DXF) |
|---|---|---|
| LINE | line (0,0)-(100,50) | 1 line |
| LINEEND | line (0,0)-(100,80): pair with LINE, end point | 1 line |
| LINELAY3 | LINE on layer 3: pair with LINE | identical to LINE.TBX: layer lost |
| LINEDASH | LINE with linetype DASHED, colour 1: pair with LINE | identical to LINE.TBX: both lost |
| CIRCLE | circle centre (50,50) radius 40 | 1 circle |
| CIRCRAD | radius 60: pair with CIRCLE | 1 circle |
| ARC | arc centre (50,50) r 40, 0 to 90 degrees | angles 0, 900 (tenths) |
| ARCREV | same, 90 to 0 degrees: pair with ARC | angles 900, 3600 |
| TEXT | `DUMMY`, then `Sample 123` at (0,0) height 10 | 1 label; `DUMMY` lost (the converter drops the first TEXT) |
| TEXTHIGH | height 20: pair with TEXT | 1 label, height 20 |
| TEXTROT | rotated 30 degrees: pair with TEXT | identical to TEXT.TBX: rotation lost |
| TEXT2 | `DUMMY`, `FIRST` at (0,0), `SECOND` at (0,30), height 10 | 2 labels |
| TEXTONE | line (0,0)-(100,0) and one TEXT `ONLY ONE` | the line only: a single TEXT is lost |
| PLINE | open polyline (0,0) (100,0) (100,60) (40,90) | 3 lines |
| PLINECLS | same with the closed flag: pair with PLINE | identical to PLINE.TBX: closing segment missing |
| MIXED | lines (0,0)-(200,0)-(200,120); circle (60,60) r 30; arc (140,60) r 30, 30 to 210; `DUMMY`; `MIXED TEST` at (20,100) height 12 | 2 lines, 1 circle, 1 arc, 1 label |
| OTHERS | line (0,0)-(100,0); POINT, SOLID, ELLIPSE; 3DFACE (0,70) (40,70) (40,90) (0,90); 3D line (0,100,25)-(100,100,50) | 5 lines: first line, three sides of the 3DFACE (left side missing), the 3D line without Z. POINT, SOLID, ELLIPSE lost |
| LINEBOX | 5 lines: a slanted line and a box | 5 lines |

Pictures: `TEXTROT.png` was taken without the zoom having worked, so its text is small. `TEXT2.png` shows both labels. The pictures show the whole drawing fitted to the screen, so scales differ between them.

Not in these files (the converter cannot make them): ellipses, Bezier curves, dimensions, hatching, line styles, thicknesses, layers, rotated text.

## Hand-edited drawings and a second settings file

The demo cannot save, so there are **no drawings that it rotated, mirrored, scaled, re-layered or dimensioned**. `THICK`, `DASHED` and `LAYER3` are `MIXED.TBX` (from the converter) with one number changed by us in a text editor, to find out what the number means; each `.png` is the file loaded into the demo after a restart, at the start view. They are not program output. `TBXSNAP.DEF` **was** written by the demo (`Save Settings`).

| name | what differs | what the demo shows |
|---|---|---|
| THICK.TBX | first line's attribute 17 to 81 | that line 5 pixels thick |
| DASHED.TBX | circle's attribute 17 to 18 | the circle dashed |
| LAYER3.TBX | second line's layer 0 to 3 | that line (the right-hand side) not drawn: layer 3 is not visible |
| TBXSNAP.DEF | pair with TBXCAD.DEF: line thickness 5, grid spacing 25, Snap ON, Show Grid | `TBXSNAP.png`: the demo restarted with it shows the grid and a thick line sample (the drawing in that picture is another hand-edited copy of MIXED, not kept) |

## film-blanket-chest-key.png (the drawing of the film)

A key for a blanket chest, a screen picture only: the demo can't save, so there is no `.TBX` or `.DXF` of it, and nothing was reopened.
Units are screen units, read in the film as hundredths of an inch; grid 10, snap on. Bow: circles of radius 72.8 and 40 at (-160,0).
Stem and bit: one polyline, thickness 3, from (-90,20) over a collar at x -70..-50 (y +-40) to a rounded tip at x 220, a bit 70 wide
(x 130..200) reaching y -90 with a ward notch 20 wide (x 160..180, up to y -60), and back to (-90,20). Fillets: tip 12, bit 10,
collar 8. Hatching spacing 8 at 45 degrees; dimensions 270.00, 70.00, diameter 145.60; label `BLANKET CHEST KEY`, height 20.
