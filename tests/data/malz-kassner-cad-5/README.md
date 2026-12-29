# CAD 5 Professional: what it reads and writes (demo, expired: it cannot save drawings)

No `.mkd` files of ours. Screenshots are cropped to the drawing area.

## Written by the program
- `out-grid.emf`: File > Export > Enhanced Metafile, from a new drawing into which `18-hatch-area.wmf` (Economy testdata), `points.txt` (an earlier version with points 1-7 mm) and `box.png` had been imported; area chosen with Shift + two corners. Has the demo's grid. `import-out-grid-emf.png`: imported again into an empty drawing: hatched rectangle with round hole, under red horizontal and blue vertical grid lines.
- `cad5-test.emf` (second pass): our drawing, mm, A4 page, exported with File > Export > EMF, all chosen by Shift + two corners (10,290)-(200,140). Contains: rectangle (20,220)-(80,260) with a round hole, circle centre (50,240) r10, both hatched (Hatching > Generated Surface, default type); a horizontal length dimension "60" under it (points (20,220),(80,220), line at y=200); line (20,180)-(100,180); quarter arc centre (140,180) r30 from 0 to 90 deg; text "CAD 5 test drawing" (Arial, height 5) at (20,150). Has the demo's grid (red and blue lines). `cad5-test-emf-reimported.png`: the file imported again after deleting everything (File > Import > 2), arrived complete and in place (not at its old coordinates: it was put centred on the page).
- WMF export: not tried. TXT coordinate export: refused ("Demo or Locked Version. Saving impossible.").

## Our import inputs
| File | Content | Result |
|---|---|---|
| points.txt | header `Malz++Kassner TXT 5.00;`, points (20,200), (60,280), (100,200), (140,280), `999;` | 4 markings, mm from the page centre (`import-points-txt.png`, zoomed to all; the hatched shape with grid below is the imported EMF) |
| box.png | 120x80 px, black rectangle and one diagonal | imported after the embed question and a position click (`import-box-png.png`, the small box under the hatched shape) |
| small.dxf | LINE, CIRCLE, ARC, TEXT (ENTITIES only, minimal) | refused: `import-dxf-refused.png`. No DXF filter is installed |
| (points without header) | `,10.0,20.0;` lines only | refused: `import-txt-no-header.png` |

`import-18-hatch-area-wmf.png`: Economy's `18-hatch-area.wmf` imported (the red marks in the hole are the first TXT points).

## Economy drawings opened here
`open-NN-name.png` is `../../../malz-kassner-cad-45/new/testdata/NN-name.t4g` opened with File > Open: 01, 02, 03, 04, 05, 07, 08, 09, 11, 15, 17, 18, 19, 20, 21. All showed what that folder's README describes (geometry, width 0.7, red screen colour only for 04, hatch with and without hole, cross-hatch, text, block placed twice). 15's "99,46" shows as "99.46". 06, 10, 12, 16 not opened. Exact coordinates were not measured, only seen.
- 29 Dec: parts list (Library > Generate Parts List) was tried and refused, so there is no parts-list file.

## The guide's first drawing
- `plate.emf`: File > Export > EMF. Millimetres, A4: rectangle (20,190)-(100,260), circle centre (60,230) r10, Hatching > Generated Surface (hole left open), length dimension "80" below (line at y=170), text "PLATE 80 x 70" (Arial, 5) at (20,150). Has the demo's grid. `plate-emf-reimported.png`: imported after a restart (File > Import > 2), complete, centred on the page, under the grid.
