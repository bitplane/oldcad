# Test drawings: Richpeace Garment CAD V8.0 Free Edition (Richpeace Group Co., Ltd.), build VID:20170704

Drawn by us in RP-DGS.exe (markers in rp-gms.exe). Units cm, seam in cm. Each .png is the file opened again after a restart
(crop of the canvas and toolbars). Pieces are pale blue there; the dotted outline is the seam (cutting) line.
The ASTM exports (.dxf + .rul, "Include rul file", all options on) exist for 02-07.

| file | contents | differs from |
|---|---|---|
| 01-rect.dgs | rectangle 20 wide x 30 high, lines only, no piece | |
| 02-piece.dgs | that rectangle cut into one piece "PANEL", default seam 1 cm, default horizontal grainline | 01: scissors |
| 03-seam.dgs | same piece, seam 2 cm all round | 02: seam width |
| 04-notch.dgs | 02 (seam 1 cm) plus one notch on the top edge, 10 cm from the previous point | 02: notch |
| 05-drill.dgs | 04 plus one drill hole (middle, 10 cm below the top edge) | 04 |
| 06-buttonhole.dgs | 05 plus one button hole (length 1.5, width 0.6, third value 0.5, angle 0), 23 cm below the top | 05 |
| 07-graded.dgs | 06 with sizes S, M (base), L; both right-hand corners dX -1 (S), +1 (L) | 06: grading |
| 08-line.dgs | one horizontal line, 20 cm, black, solid; size name M | |
| 09-curve.dgs | one curve through 3 points (ends 20 cm apart, middle point 7 cm above them) | |
| 10-line-red.dgs | the 20 cm line in red; size name is the default 基码 | 08: colour |
| 11-line-dashed.dgs | the 20 cm line, dashed line type | 08: line type |
| 12-line-blue.dgs | the 20 cm line in blue | 08: colour |
| 13-ellipse.dgs | ellipse 20 x 12 | |
| 14-circle.dgs | full circle, radius 10 (centre point shows) | |
| 15-text.dgs | text `SAMPLE TEXT 123`, angle 0; height field was 0.32 cm (a change to 1 was typed but the text looks small: check) | |
| 16-point.dgs | one point | |
| marker.mkr (marker.png) | marker 160 cm wide, 15 m, 1 ply, loaded from 07-graded.dgs: 3 pieces (S, M, L), none placed | |
| 17-line-20.dgs | 08-line.dgs opened and saved again: line from (16.6, 16.7) to (36.6, 16.7) cm, size M | pair with 18 |
| 18-line-21.dgs | right end moved +1 cm (Modify, Offset x=1): to (37.6, 16.7). Differs from 17 in one coordinate | 17: one x |
| 19-curve-moved.dgs | 09-curve with the middle point moved 3 cm up: (26.6, 19.7) -> (26.6, 16.7) | 09: one y |
| 20-curve-snipped.dgs | 09-curve cut in two with Snip curve near its left end; the program re-fits the longer part with more points | 09: snip |
| 21-rect-mirrored.dgs | 01-rect plus a mirrored copy (vertical axis x = 46.6 cm) | 01: mirror |
| 22-rect-copied.dgs | 01-rect plus a copy 30 cm to the right (Move tool) | 01: move/copy |
| 23-rect-rotated.dgs | 01-rect plus a copy rotated 45 degrees about its lower left corner | 01: rotate/copy |
| 24-dart.dgs | 01-rect with a dart: centre line 15 cm down from the middle of the top edge, width 3 cm (hill on the edge) | 01: dart |
| 25-dart-moved.dgs | 24 with the dart transferred to a horizontal line from the dart tip to the left edge | 24: transfer |
| 26-graded-copied.dgs | 07-graded with the right bottom point's grade (-1/+1 in x for S/L) copied to the left bottom point | 07: one point graded |
| 27-imported-astm.dgs | 07-graded.dxf + .rul imported back: piece "Piece1", S/M/L; the button hole arrives as a second drill | 07: round trip |
| 27-plot.plt | HP-GL written by Plot > Export to File from 27 (A0 roll, actual size, sizes separate) | |
| marker-nested.mkr | 07-graded.dgs on a marker 90 cm wide, 1 ply, auto-nested: 3 pieces placed, efficiency 54.57%, length 0.43 m | marker.mkr: width, placed |
| 28-pleat.dgs | 01-rect through the pleat tool: one box pleat, top value 3, bottom value 3, default 3 slant lines; the outline becomes wider | 01: pleat |
| 29-cut-apart.dgs | 01-rect cut apart: 6 lines, average expansion 2 at the bottom edge, mode Divide: a fan of slats | 01: cut apart |
| 30-flounce.dgs | Flouncing with the dialog's defaults (inner length 50, Helix1, diameter 5, no pattern made): a spiral strip | |
| 32-shrink.dgs | 02-piece with shrinkage weft 5 %, warp 10 %: 30 became 31.58 and 20 became 22.22 | 02: shrinkage |
| marker-one-placed.mkr | marker.mkr with size S dragged onto the marker by hand: 1 of 3 placed, efficiency 4.27 % | marker.mkr: one placed piece |

Coordinates are those stored in the file (cm, y downward). Both .mkr files contain the test machine's neutral folder path `C:\t\`
(the path the pattern was loaded from, `C:\t\07-graded.dgs`) and load/modify times; they hold nothing else of ours.

Pictures 17-32.png are the files reopened in a fresh start of RP-DGS (the whole program window). marker-nested.png and marker-one-placed.png are
the markers reopened after a restart. There is no number 31. The .mkr files also store the path they were loaded from. The dimensions of 17-25 were checked against the stored points with notes/tools/dgsread.py.

## 33-40: pattern tools on the one-piece drawing
Each was reopened after a restart of RP-DGS; the .png is that view.

| file | contents | differs from |
|---|---|---|
| 33-notch-5cm.dgs | 02 plus a notch on the top edge, typed as 5 cm from the previous point | 02: notch (04 has it at 10 cm) |
| 34-seam-bottom3.dgs | 33 with the bottom edge's seam 3 cm (others 1 cm), set by typing 3, Enter, click | 33: one seam width |
| 35-v-dart.dgs | 02 plus a V dart at the middle of the top edge, width 3, depth 10, drill and notches | 02: dart |
| 36-buttonholes-on-line.dgs | 02 plus a vertical inner line 20 cm long and 4 button holes spaced along it | 02: line, button holes |
| 37-grainline-45.dgs | 33 with the grainline at 45 degrees | 33: grain |
| 38-divided.dgs | 02 cut into two 20 x 15 pieces (Divide pattern along a line across the middle) | 02: divided |
| 39-joined.dgs | 38's two pieces joined again (Pattern join); the middle line remains as an inner line | 38: joined |
| 40-graded-point.dgs | 07 with the top right point also graded in y (S -1, L +1) | 07: one point, dY |

## 41-49: more pattern tools and shoulder-line grading
Each was reopened after a restart of RP-DGS; the .png is that view.

| file | contents | differs from |
|---|---|---|
| 41-inner-hole.dgs | 02 plus a rectangle about 9 x 8 cm drawn inside the piece and cut out with Pick inner contour | 02: hole |
| 42-corner-type3.dgs | 02 with seam corner type 3 (of the 13 in "Seam type of corner") set on the top right corner; on this square corner it looks no different | 02: corner type |
| 43-sew-line.dgs | 02 plus a sew line along the top edge, the box's defaults | 02: sew line |
| 44-quilt.dgs | 02 quilted: type Single, A = 5, B = C = 0 (zigzag rows) | 02: quilting |
| 45-interlining.dgs | 02 plus an interlining piece made from the left edge, distance 3: two pieces | 02: second piece |
| 46-unfolded.dgs | 02 unfolded about its right edge with Pattern symmetry (one half filled, the other outline) | 02: symmetry |
| 47-sleeve-notches.dgs | 02 with the sleeve/armhole notch tool, the left, top, right and bottom edges as its four groups, default values | 02: notches |
| 48-notch-divide.dgs | 02 plus a notch from the Notch tool's drag between two points (bottom left to bottom right, defaults): it lands mid top edge, halfway round the run between them | 02: notch |
| 49-shoulder.dgs | 07 after "Grading by parallel line and distance" on the top right point: size S's distance typed as 17 (was 19), so S's right edge slopes | 07: one S point |

## Tool roll from the film

`tool-roll.dgs` is the ungraded pattern shown in the film. The horizontal arrows mark the grain direction. Each piece has one copy.

| Piece | Sewing line | Cutting outline | Detail |
|---|---|---|---|
| Back | 48 × 32 cm | 50 × 34 cm | 1 cm allowance all round |
| Pocket | 48 × 18 cm | 50 × 22 cm | 3 cm at the mouth for a double turn, 1 cm elsewhere. Three notches are centered on the bottom edge, 12 cm apart |
| Flap | 48 × 17 cm | 50 × 19 cm | 1 cm allowance all round. It overlaps the pocket mouth by 3 cm when folded down from the top of the back |

`tool-roll.png` shows the design reopened in DGS after a restart. `tool-roll.dxf` and `tool-roll.rul` are its ASTM exchange files with Include rul file and the notch export enabled. The rule file holds the single base size. `tool-roll-astm.png` shows the exchange reimported into DGS, which labels the three panels Piece1 through Piece3. `tool-roll.plt` is the DGS plot in HP-GL at actual size.

`tool-roll.mkr` is the filmed GMS marker. AutoNesting placed all three pieces on one ply of 80 cm cloth. It used 75 cm of the width and 0.50 m of length, with 93.75% efficiency. `tool-roll-marker.png` shows the marker reopened in GMS after a restart. The marker records `C:\tool-roll.dgs` as its source filename.

| Export | Verification |
|---|---|
| `tool-roll.plt` and `tool-roll-marker.plt` | Actual-size HP-GL plots from DGS and GMS. Opened in GMS with File > OPen HP-GL File. See `tool-roll-hpgl.png` and `tool-roll-marker-hpgl.png`. |
| `tool-roll-marker.dxf` | The placed marker as an AutoCAD DXF. DGS imported the layout as one piece with internal lines. See `tool-roll-marker-dxf.png`. |
