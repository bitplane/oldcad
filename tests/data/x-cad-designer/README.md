# X-CAD Designer 1.0 test drawings

Made in the program, 1 January 2027. The program is by Cadvision International (1989). `NAME.xdr` is the drawing,
`NAME.txt` the reader's listing of every object with its numbers, `screen/NAME.png` the drawing opened again
after the emulator was restarted. Millimetres, A4 landscape (297 x 210) unless said.

| File | Holds |
|---|---|
| `shapes` | line (20,20)-(120,20); rectangle 20,40 to 80,80 (four lines); circle r20 at (150,60); arc r20 0-90 deg at (200,40); ellipse 50 x 24 at (150,100); filled polygon (200,80) (230,80) (215,110); spline through (20,150) (40,170) (60,145) (80,170) (100,150); string (20,100) (40,130) (60,100) (80,130) |
| `construct` | parallel, angled (30 deg, 60 long) and perpendicular lines, tangent and concentric circles, fillet r10, two cpoints, hatched rectangle (5, 45 deg) with a round hole, texts "HELLO" and "Wide text" (angle 20, slant 15), label "Hole", an arrowhead, dimensions: horizontal, vertical, linear, angular, diametric, radial |
| `edited` | `construct`, then: line moved, copied, mirrored, rotate-copied 3 x 30 deg, scaled by 2, trimmed, stretched; two crossing pairs trimmed; text changed to "NEW HELLO", height 14; one line style 3 weight 3; hatch changed to 10, 135 deg |
| `layers` | three r30 circles: (60,150) layer 1 red, (100,150) layer 2 blue, (140,150) layer 0 black |
| `styles` | lines x 20 to 120, from y 180 down: font style 1, 2, 3, 4, 7 (y 180, 165, 150, 135, 120), weight 3 (105), weight 5 (90), width 4 (70), width 4 filled (55) |
| `symbols` | `styles`, plus a circle r10 in a square at (200,60) (what `peg.sym` was made from), `peg` placed at (60,30) scale 1 (a symbol object), and one placed at (150,60) mirrorx, scale 1.5, angle 30, then exploded |
| `viewports` | A3; view PLAN at (20,20), 1:50 in metres, holding a rectangle 1,1 to 8,6, a circle r1 at (4,3.5) and a horizontal dimension |
| `peg.sym` | symbol file: 5 entities (circle, four lines), handle (200,60) |

`edited` has no picture of its own beyond `screen/edited.png`, and differs from `construct` in many things, so it
is not a one-change pair.

`printed/` (from the save test, `../try.md`): `test1.xdr` + `test1.iff` (a 640 x 235 screen picture),
`test2.xdr` + `test2.epson` + `test2.hpgl` (A3: circle, arc, text "AB", ellipse, spline, hatch).
`test2.xdr` has not been opened again.

## Second round (pictures in `screen/` are the drawings reopened after a restart; a title bar may show the
## working name: words4 = points, plot = plotbase, dims2 = dims)

| File | Holds (A4) |
|---|---|
| `dim-base` | one horizontal dimension (20,100)-(70.5,100), figure at (45,108), default settings |
| `dim-changed` | the same after `change dimension text precision 1` (one-change pair) |
| `dim-exploded` | `dim-changed` after `explode dimension`: 3 lines, 2 strings, text "50.5" |
| `dims` | the same 50.5 dimension many times, one setting each (listing numbers): 1 default; 2 suppresslead first; 3 both; 4 leadgap 6; 5 leadext 10; 6 arrowhead filled; 7 open length 8 ratio 0.5; 8 dash; 9 none; 10 text position horizontal; 11-16 one drawn exploded (loose objects); 17 trailzero off; 18 format imperial; 19 vertical (150,40)-(150,90); 20 vertical, text horizontal; 21 trailzero on; 22 imperial fractions 16; 23 text height 8; 24 precision 1 |
| `points` | points placed by position words (`ylock xlock nolock lorg ref ia ix`), one line (160,60)-(240,60) with points at its ends twice (`generate`, `chainloc`) |
| `plotbase` | rectangle (10,10)-(110,60), circle r20 at (60,35): the drawing of `plots/` |

`plots/` from `plotbase` (options differ one at a time): `base.hpgl`, `scale2.hpgl`, `rotate-centre-speed5.hpgl`
(rotate, origin centre, penspeed 5), `base.epson`, `scale05.epson`, `scale05-high.epson` (24-pin), `base.iff`.

## Third round (guide proof)

| File | Holds (A4) |
|---|---|
| `first` | the guide's worked example: rectangle (40,40)-(200,140), circle r20 at (120,90), dash-dot line, text "PLATE" height 10, horizontal dimension; `plots/first.hpgl` is its plot |
| `options` | draw options: closed string and rectangle string; ellipse 60 x 30 0-180 deg and one turned 30 deg; closed spline; arc r15 0-180 and a concentric arc r20; open arrowhead (length 10, ratio 2) and a filled one with extension 20; line x = 240 with texts justified centre and right on it; text "BOXED" fitted to a rectangle (20,20)-(80,40); two lines with a fillet r10, not trimmed |

`fine/` (1 January 2027): 115 small drawings, one thing each, with pictures, HPGL plots and listings.

## The film's drawing

`bellows.xdr` (custom sheet 24 x 16 inches), made on camera and reopened after a restart (`screen/bellows.png`): the bottom
board of a kitchen bellows. Arcs r4.5 at (10,8) and r1 at (19,8), tangent lines, handle to x=1, spout string to x=22.5,
hole r1.5 at (11,8), leather flap (four lines, 8.5,6 to 13.5,10) hatched 0.3 in at 45 deg round the hole, ten `tack`
symbols on layer 1 (blue), the upper half mirrored to make the lower; dimensions 1'-7", 9" and diameter 3" (numbers set
level, no trailing zeros, filled arrows 0.4), title (height 0.8), label "LEATHER FLAP" (0.6), note "1/2 IN. POPLAR".
Layer 2 (pink) held two working circles, deleted. The same drawing plotted: `plots/bellows.hpgl` (24 x 16 in, full size),
`plots/bellows.epson` (high density, scale 0.5), `plots/bellows.iff` (a picture of the screen). `tack.sym` is the symbol
(circle r0.2 and a point). `bellows.txt` is the reader's listing. The hatching leaves a few zero-length strokes inside the
hole (in the HPGL too); they are the program's.
