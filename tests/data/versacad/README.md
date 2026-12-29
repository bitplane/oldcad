# VersaCAD Design 5.3 test drawings

Our own drawings, made in VersaCAD Design 5.3 (Versacad Corporation, 1988) and saved with Filer > Save > All.
Coordinates were typed in Absolute input mode; they are in inches, Y up. Properties are the defaults unless said.
Each `.png` is the drawing opened again with Filer > Get after restarting the program (800x600 screen; the lower
left of the drawing area is (0,0), 24 dots an inch).

| file | what is in it |
|---|---|
| `LINE1.2D` | one line (1,1)-(5,3), all properties default: level 1, colour 1, pen 1, density 1, width 1, style 1, group "new", Z 0/0. The base of the pairs below |
| `LSTYLE3.2D` | one line (1,1)-(5,3), line style 3 |
| `LDENS5.2D` | one line (1,1)-(5,3), density 5 |
| `LWIDTH5.2D` | one line (1,1)-(5,3), line width 5 |
| `LLEVEL7.2D` | one line (1,1)-(5,3), level 7 |
| `LPEN3.2D` | one line (1,1)-(5,3), pen 3 |
| `LCOLOR4.2D` | one line (1,1)-(5,3), colour 4 |
| `LCOLR200.2D` | one line (1,1)-(5,3), colour 200 |
| `LNAME.2D` | one line (1,1)-(5,3), group name "abcdefg" |
| `LZCOORD.2D` | one line (1,1)-(5,3), Z top 2, bottom 0.5 |
| `LARROW.2D` | one line (1,1)-(5,3), Arrow on (head at (5,3)) |
| `LMARKER.2D` | one line (1,1)-(5,3), Marker on |
| `LTEMPL.2D` | one line (1,1)-(5,3), Template on |
| `CHAIN.2D` | three lines drawn as one chain: (1,1)-(3,1)-(3,3)-(5,3) |
| `RECT.2D` | rectangle by corners (1,1) and (5,3) |
| `RECTMARK.2D` | the same with Marker on |
| `RECT3PT.2D` | rectangle by three points (1,1), (5,3), (4,5) |
| `POLY6.2D` | 6-sided polygon, centre (8,8), radius point (10,8) |
| `POLYROT.2D` | the same with radius point (8,10), so turned 90 degrees |
| `POLY12.2D` | 12-sided polygon ("Other"), centre (8,8), radius point (10,8) |
| `CIRCLE.2D` | circle by centre (8,8) and radius point (10,8) |
| `CIRCDIA.2D` | the same circle by diameter (6,8)-(10,8) |
| `CIRC3PT.2D` | the same circle by three points (6,8), (8,10), (10,8) |
| `CIRCTMPL.2D` | the same circle (centre/radius) as a template |
| `ELLIPSE.2D` | ellipse by centre (8,8), minor axis end (8,9), major axis end (12,8) |
| `ELLIPROT.2D` | ellipse by centre (8,8), minor axis end (9,7), major axis end (11,11): turned 45 degrees |
| `ARC3PT.2D` | arc from (6,8) to (10,8) through (8,10) |
| `ARCCCW.2D` | arc by centre (8,8), from (10,8) to (8,10): 90 degrees counterclockwise |
| `ARCCW.2D` | the same three points with Direction on: 270 degrees the other way |
| `BEZIER.2D` | Bezier from (1,1) to (9,1), both control points set with the cursor at (5,5) |
| `SPLINE.2D` | spline through (1,1), (3,4), (6,2), (9,5), ends "In" |
| `POINTS.2D` | three points: plain (2,2), Marker (4,2), Arrow (6,2; Marker pressed again with Arrow to switch it off) |
| `TEXT.2D` | text "HELLO 123" at (2,2), width and height 0.25, font 1 |
| `TEXTROT.2D` | the same turned 90 degrees |
| `TEXTSIZE.2D` | the same with width 0.5, height 1 |
| `TEXTFNT2.2D` | the same in font 2 (block) |
| `TEXTFNT3.2D` | the same in font 3 |
| `TEXTBLK.2D` | block mode: "LINE ONE" at (2,4), "LINE TWO" placed below it by the program |
| `MLINE.2D` | multiline, 2 lines, width 0.25, (1,2)-(9,2) |
| `MLINE3.2D` | multiline, 3 lines, overall width 0.5, (1,2)-(9,2)-(9,8) |
| `MLINECAP.2D` | MLINE with caps at both ends |
| `GUIDE.2D` | the line (1,1)-(5,3), drawn after a horizontal guide line at y=5 (the guide is not in the saved drawing) |
| `SYMBOL.2D` | symbol 3 of DEMOLIB (the program's own library), factors 0.05, 0.05, placed at (8,8) |
| `SYMBOLR.2D` | the same, Rotate pressed once (90 degrees) |
| `SYMBOLI.2D` | the same, Image (mirrored) |
| `SYMBOL2.2D` | three symbols: DEMOLIB 3 at (8,8) factor 0.05, DEMOLIB 4 at (16,8) factor 0.1, DEMOLIB 3 at (8,14) factor 0.05 |
| `FILLET.2D` | lines (4,4)-(14,4) and (14,4)-(14,12), then Construct > Fillet radius 2: two shortened lines and an arc, centre (12,6), 270 to 360 degrees |
| `CHAMFER.2D` | the same corner, Construct > Chamfer length 2 along the first line, angle 30: a third line (12,4)-(14,5.155) |
| `PARCIRC.2D` | circle centre (10,8) radius 3, and Construct > Parallel (Automatic, Distance 1) of it: radius 4 |
| `PARLINE.2D` | line (4,4)-(16,10) and its parallel at distance 2 (Automatic) |
| `EXTEND.2D` | lines (4,6)-(10,6) and (14,4)-(14,12) after Construct > Extend (Manual): they meet at (14,6), the part below is gone; the second line is stored from (14,12) |
| `BRKARC.2D` | circle centre (10,8) radius 3 after Construct > Break between (13,8) and (10,11): the arc from 0 to 90 degrees is left (stored as clockwise from about 90 to 1) |
| `TANGENT.2D` | circles (8,8) radius 3 and (18,8) radius 2, and Construct > Tangent > Tangent between them (upper outer solution) |
| `HANDLE.2D` | line (10,8)-(14,8) with an extra handle at (12,12) (Modify > Handle): stored as offset (2,4) |
| `HANDLER.2D` | rectangle (10,8)-(14,10), handle set at (12,12), then turned 90 degrees (Modify > Rotate): offset stays (2,4) |
| `TEXTMOD.2D` | text "PROPS" at (10,10) changed with Modify > Properties: width 0.5, height 1, font 2, rotation 30 |

### Hatching and groups

The hatch drawings all have a rectangle (2,2)-(12,10) with a circle, centre (7,6) radius 2, inside it, both picked
with All as the hatch boundary. Differences are from `HATCH45`.

| file | what is in it |
|---|---|
| `HATCH45.2D` | hatch set 1: spacing 0.5, shift 0, angle 45 (34 lines) |
| `HATCH30.2D` | angle 30 (32 lines) |
| `HATCHSP1.2D` | spacing 1 (17 lines) |
| `HATCHSHF.2D` | shift 0.125 (33 lines) |
| `HATCH2.2D` | two sets: set 1 spacing 1, angle 45; set 2 spacing 1, angle 135 (17 lines each) |
| `HATCHDSH.2D` | set 1: spacing 0.5, shift 0.25, angle 45 in line style 2 (dashed, 33 lines); set 2: spacing 0.5, shift 0, angle 45 in style 1 (34 lines) |
| `GRPNAME.2D` | rectangle (2,2)-(12,10) and circle (7,6) r 2 in group "plate", line (15,2)-(22,9) in group "edge" (names typed in capitals with Group > Properties) |
| `GRPCOPY.2D` | rectangle (17,9)-(21,11) with a diagonal line (group "new") and Group > Copy > Two dir 2 x 2 of them (the three copies in group "grid") |
| `GRPOPS.2D` | GRPCOPY plus Copy > Circular (4 in total, 90 degrees, group rotation 90, centre about (13,10); group "circ"), then the original rotated 30 degrees about (17,9) and scaled by 0.5, then Image > Copy about a vertical line near x = 15.7 (group "mirr") |
| `ISOVIEW.2D` | square (2,2)-(8,8) with circle (5,5) r 2, and isometric copies of them made with Group > View > Copy: Right, Left and Top at 30 degrees (lines and ellipses) |


### Dimensions

Made with Dimension. Unless said: Setup > Defaults (decimal, 4 places, arrows without extensions, lock and centre on,
break off), text 0.25 x 0.25, font 1. Points typed in Absolute mode. `DIMBASE` is linear, Single, Two pts, true angle:
points (2,4) and (12,4), depth and text at (7,2), so the number is `10.0000`. The program saves no unit sign in decimal.

| file | what is different |
|---|---|
| `DIMBASE` | the base of the pairs |
| `DIMMRK1` ... `DIMMRK6` | Setup > Markers, linear: forward slashes; back slashes; forward slashes with extension; back slashes with extension; arrows with extensions; none |
| `DIMNOEXT`, `DIMEXT2`, `DIMEXT1` | Extensions pressed once (none), twice (second point only), three times (first only) |
| `DIMBREAK` | Break on: the line is cut around the text |
| `DIMOUT` | Outside on |
| `DIMPREC2` | precision 2: `10.00` |
| `DIMINCH` | Units inch: `10"` |
| `DIMFRAC`, `DIMFRACI`, `DIMFRACF` | second point (20.3125,4): `18.3125` decimal, `18.5/16"` inch, `1'-6.5/16"` feet |
| `DIMROT` | text turned 90 degrees (Rotate), placed at (7,2) |
| `DIMNOLCK` | Lock off, text placed at (7,3) |
| `DIMNOCEN` | Center off, text placed at (4,2) |
| `DIMBIGT` | current text size 0.5 x 0.5 |
| `DIMTRUE`, `DIMXAXIS`, `DIMYAXIS` | points (2,4) and (14,9): true angle (`13.0000`), X axis (`12.0000`), both with depth and text at (7,11); Y axis (`5.0000`) with depth and text at (17,6) |
| `DIMCHAIN` | Chain, X axis, Height on: (2,4) to (8,4), height (5,6), then (13,4) and (17,4): 6, 5, 4 |
| `DIMCHHGT` | the same with Height off for the last link, new depth (15,8) |
| `DIMCHSK` | Chain of two on skew points (2,4), (8,7), (14,10), X axis: 6 and 6 |
| `DIMBASEL` | Baseline, X axis: from (2,4) to (8,4), (13,4), (17,4) at heights 6, 8, 10: 6, 11, 15 |

The number's text lies along the dimension line (turned in `DIMTRUE` and `DIMYAXIS`).

Angular (Three pts). `DIMANG`: vertex (4,4), first point (12,4), second (4,12), depth (10,4), text at (9,9): `90.0000`.
The arc cannot be nearer the vertex than the first point, so its radius is 8 although the depth point is at 6.

| file | what is in it |
|---|---|
| `DIMANG` | base |
| `DIMANG45` | second point (10,10), text (11,7): `45.0000` |
| `DIMANGR` | depth (14,4) (radius 10), text (13,13) |
| `DIMANGV` | first point (10,10), second (4,12), depth (16,4) (radius 12), text (9,15): `45.0000` with the first side at 45 degrees |
| `DIMANGS` | first point (7,4), second (4,7), depth (12,4) (radius 8 on a first side of 3), text (11,11) |
| `DIMANGDR` | Direction pressed: `270.0000`; text clicked at (1,1), which the program puts on the arc at about (-3.1,-1.8), so the text and part of the arc are outside the view in the picture |
| `DIMANGNX` | `DIMANGR` with Extensions pressed once (no extension lines) |
| `DIMANGM0` | no markers |
| `DIMANGNB` | Break off |
| `DIMANGDG`, `DIMANGDM`, `DIMANGP1` | second point (10,11), text (11,7): `49.3987` decimal, `49.23'55.20"` degrees/minutes/seconds, `49.4` precision 1 |
| `DIMACHN` | angular Chain: vertex (4,4), first (14,4), (12,10), then (9,13): `36.8699`, `24.0755` |
| `DIMABASE` | angular Baseline on the same points, second arc wider: `36.8699`, `60.9454` |
| `DIMAOBJ` | lines (4,4)-(14,4) and (4,4)-(10,12), circle, and an Object-mode angle `53.1301` |

### Units, scale, settings and switches

| file | what is in it |
|---|---|
| `UNINFT`, `UNINDEC`, `UNFEET`, `UNFTIN`, `UNFDEC`, `UNMILE`, `UNMM`, `UNM`, `UNKM` | `DIMBASE` with drawing units: inches as feet, inches decimal, feet, feet as inches, feet decimal, miles, millimetres, metres, kilometres (dimension units decimal: `10.0000` in all; `DIMBASE` is in inches) |
| `UNYD` | the same with user units `yd` = 3 feet |
| `UNFTF`, `UNFTI` | feet drawing, dimension text in Feet (`10'-0"`) and in Inches (`120"`) |
| `BASE60` | the line (1,1)-(5,3) with the base window widened to 0-60 (new: 0-30): the pair of `LINE1`, drawn half as big |
| `UNSET` | that line with symbol scale 2, rotation 45, increment 0.5, angle display Bearing, coordinate display Polar |
| `SWSCENE` | lines with width 8, marker, template and level 2; a rectangle hatched; text, one string upside down |
| `SWOFF` | `SWSCENE` saved with fat lines, marker, template, hatch and words off and text upright on |

### One drawing in every 2D output format (`REF1*`)

`REF1` (inches): rectangle (1,1)-(29,21), line (3,14)-(9,19) and rectangle (22,3)-(27,8), colour 1; the small
rectangle hatched (set 2, spacing 1/4, 45 degrees, 28 lines); circle centre (15,16) radius 4 and hexagon centre (24,16)
radius 3, colour 2; arc through (3,8), (7,12), (11,8) and ellipse centre (16,9) 8 x 4, colour 4; text `REFERENCE 1`
at (12,3); a linear dimension of (3,4)-(9,4) reading `6.0000`. Lettering is the program's own font.

| file | what is in it | picture |
|---|---|---|
| `REF1.2D` | Filer > Save > All | `REF1.png`, opened again |
| `REF1G.2D` | Save > Group, after Group > Build > Fence round the circle, hexagon and ellipse: only those three | `REF1G.png` |
| `REF1.LST` | Save > dispList (the display list, binary) | none: the Filer has no command that reads it back, so it cannot be shown in the program |
| `REF1.DXF` | `dlink /d ref1.2d ref1.dxf` (utility, at the DOS prompt) | as `REF1D.png` |
| `REF1D.2D` | that DXF read back (`dlink /v`). Not the same drawing: decimal inches, base window 1-29 x 1-21; rectangles and ellipse come back as symbols (scaled unit square and unit circle) and show yellow; dimension and hatch are plain lines; text narrower | `REF1D.png` |
| `REF1.IGS` | `ilink /i ref1.2d ref1.igs` (IGES 3.0; names the source file and the DOS date) | as `REF1I.png` |
| `REF1I.2D` | the IGES read back (`ilink /d`, after `loadfix -64`): rectangles are lines, hatch lines lose their set number, dimension kept; decimal inches, base window 30.4 x 22 | `REF1I.png` |
| `REF1.TWG` | `vlink ref1.2d ref1.twg /t` (TWGES) | as `REF1T.png` |
| `REF1T.2D` | the TWGES read back (`vlink ... /d`): same object types, hatch set and units as `REF1.2D` | `REF1T.png` |
| `REF1.SPL` | Output > Create spl, default specs, plotter Hewlett Packard 7475 (HPGL with device escape codes) | `REF1SPL.png` |
| `REF1Q.SPL` | the same with plot specs `QUARTER` (factor .25 / 1) | `REF1Q.png` |
| `REF1PS.SPL` | Create spl with the output device set to Apple LaserWriter in `ENVIRO` (PostScript; paper size A, Landscape) | `REF1PS.png` |

The drafting program does not open spool files. `REF1SPL.png` and `REF1Q.png` are drawn from the file's HPGL pen moves by a
small script, `REF1PS.png` by Ghostscript: they are not the program's screen.

### Symbols, colours, macro

| file | what is in it | picture |
|---|---|---|
| `SYM1` | a door: line (5,5)-(5,8) and a quarter arc to (8,5) | `SYM1.png` |
| `SYM2` | circle centre (5,5) radius 1 with a cross | `SYM2.png` |
| `MYLIB.2DL` | library of 10 boxes: 1 `sym1` (the door, handle at the bottom of the line), 2 `sym2` (`SYM2`, handle at the centre) | `MYLIB.png`, Library > Overlay |
| `SYMREF.2D` | symbol 1 at (5,5) plain, (12,5) rotated 90, (18,5) rotated 90 and Image, (24,12) and (8,16) the same at factor 2; symbol 2 at (24,16) | `SYMREF.png` |
| `OWNCOL.LUT` | colour table (text), our own values: 0 black, 1 (235,235,235), 2 (255,200,40), 3 (60,220,120), 4 (90,140,255), ... 15 (180,210,150). Loaded with Output > Display > Get and saved again by the program | `OWNCOL.png`: `REF1` with the table loaded |
| `MAC1.MAC` | a recorded macro (CPL as plain text) that adds a circle | `MAC1.png`: after running it on an empty drawing |

## 3D scenes and what was written from them

Saved with MODELING > Filer > Save. Inches, Z up, points typed in Absolute mode. Object name, group "new",
colour 1 unless said. Each `.png` is the file opened again after restarting the program (3D: Filer > Get, the
starting view).

| file | what is in it |
|---|---|
| `BOX3D.3D` | one box, corners (0,0,0) and (4,3,2). The base of the pairs below |
| `BOXMOVE.3D` | the same box after Modify > Move to (0,0,3) |
| `BOXROT.3D` | the same box after Modify > Rotate about the Z axis, pivot (0,0,0), handle (4,0,0) to (0,4,0): 90 degrees |
| `BOXSCALE.3D` | the same box after Modify > Scale, stationary (0,0,0), handle (4,0,0) to (8,0,0): X doubled, Y and Z unchanged |
| `BOXRED.3D` | the same box with colour 2 (Modify > Properties) |
| `CYL40.3D`, `CYL8.3D` | a pair: Add > Cylinder > Whole, length 3 radius 1, typed point (0,0,0) with Baseline off (centre of the base), Sides 40 (the default) and Sides 8 |
| `SOLIDS.3D` | box (0,0,0)-(4,3,2); cylinder length 3 radii 1, typed point (6,1.5,0), its "Baseline" option on so that point is on the rim; cone length 3 radius 1, "X rotation" once, typed point (-3,1.5,0); sphere radius 1.5 at (2,-4,0) |

From `SOLIDS.3D`:

| file | made by | picture |
|---|---|---|
| `SOLSHD.SHD` | Display > Shade; ambient 30, light at (50,-50,50) intensity 80 | `SOLSHD.png`: Display > Display > Shade |
| `SOLHID.SHD` | Display > Hidden; ambient 100, intensity 0 (the defaults) | `SOLHID.png`: Display > Display > Hidden |
| `SOLW.2D`, `SOLB.2D`, `SOLH.2D` | Export > Wireframe / Backface / Hidden: the current view (from (50,-50,50)) as 2D lines, in screen units | opened in the 2D module |
| `SOLX.2D`, `SOLZ.2D` | Export > Orthograph > X / Z: end view and plan at true size, with Z top/bottom kept on the lines | opened in 2D, Window > Full |

## Objects made in the object editor (MODELING > Create)

`.3DO` is the editor's object file (Create > Filer > Save); `.3D` is the scene after MODELING > Transfer > Merge,
placed at (0,0,0), and Filer > Save. Inches, Z up, object name "default", group "new", colour 1 unless said. Both
were opened again after restarting the program: `NAME.png` is the scene, `NAME_3DO.png` the object in the editor
(surfaces are drawn shrunk towards their middles).

| name | files | what is in it |
|---|---|---|
| `WEDGE` | .3DO .3D | 6 typed points (0,0,0), (4,0,0), (4,3,0), (0,3,0), (0,0,2), (0,3,2) and 5 surfaces: a ramp. Base of the pair below |
| `WEDGEC` | .3DO .3D | the same with surface 1 (the bottom) in colour 4 (Modify > Properties) |
| `RING` | .3DO .3D | rectangle x 2..3, z 0..1 in the XZ plane swept 360 degrees about Z in 12 wedges: 48 points, 60 surfaces (12 of them the profile copies inside) |
| `HALFRING` | .3DO .3D | the same swept 180 degrees in 6 wedges: 28 points, 31 surfaces |
| `LSHAPE` | .2D (`LSHAPE.png`) | 2D drawing: six lines, an L through (2,2), (6,2), (6,3), (3,3), (3,5), (2,5), each with Z top 1, bottom 0 |
| `LWALL` | .3DO .3D | `LSHAPE.2D` imported with its Z values: six walls 1 high, no floor or roof |
| `FLAT` | .3DO (`FLAT_3DO.png`) | `LSHAPE.2D` imported without them, at Z 0: six two-point surfaces |
| `LPRISM` | .3DO .3D | `FLAT` copied 1.5 up with Extrude, then a six-cornered top and bottom added: 12 points, 20 surfaces (12 are two-point lines; the `.3D` has only the 8 faces) |


## Bill of Materials (main menu > B)

Input: `SYMREF.2D` with the library `MYLIB.2DL` (above): symbol 1 placed five times (plain, rotated, rotated and
mirrored, twice at factor 2) and symbol 2 once. All values are invented.

| file | what is in it | picture, taken after a restart |
|---|---|---|
| `MYMATCH.BMT` | match table made by Load from MYLIB, then edited: `DOOR`, size 900, cost 120.50, weight 40, labour 1.5, grade A, mylib symbol 1; `MARK`, size 500, cost 8.25, weight 2, labour 0.5, grade B, mylib symbol 2. Sorted by Size (MARK first) | `MYMATCH.png`: Editor > Match tble > List |
| `MYDESC.BDF` | description table (20 records, two used): DOOR "Hinged door leaf", MARK "Round centre mark" | `MYDESC.png`: Editor > Desc tble > List |
| `MYLABOR.BLA` | labour table (20 records, two used): A 30.000 Joiner, B 22.500 Painter | `MYLABOR.png`: Editor > Labor tble > List |
| `MYCOUNT.BCT` | count table made from `SYMREF.2D`: DOOR 5 units, MARK 1 | `MYCOUNT.png`: Editor > Count tble > List |
| `MYSPEC.BSP` | report spec naming the three tables, headings "Door schedule" / "Test plan", all columns shown, width 80 | `MYSPEC.png`: Report > Specs > Get |
| `MYREP.BRP` | the generated report, plain text (dated by the emulator's clock): totals 6 units, cost 610.750, weight 202, labour 8, wages 236.250 | `MYREP.png`: the text drawn by a small script (the program only prints reports; form feeds shown as "page break") |

## Translator output from 3D files (command line)

| file | made by | picture |
|---|---|---|
| `BOX3D.IGS` | `ilink box3d.3d box3d.igs /3 /i /eyy` from `BOX3D.3D` | `BOX3D_IGS.png`: imported back (`ilink /d /3`) as a `.3DO`, then merged into an empty scene at (0,0,0) |
| `BOX3D.TWG` | `vlink box3d.3d box3d.twg /3 /t` from `BOX3D.3D` | `BOX3D_TWG.png`: imported back (`vlink /3 /d`) as a scene |
| `SOLSHD.TWG` | `vlink solshd.shd ... /s /t` from `SOLSHD.SHD` | `SOLSHD_TWG.png`: imported back (`vlink /s /d`) and shown with Display > Shade |
| `SHD2D.2D` | `vlink solshd.shd shd2d.2d /x`: the shade file's polygons as 2D lines, screen units | `SHD2D.png`: opened in 2D |
