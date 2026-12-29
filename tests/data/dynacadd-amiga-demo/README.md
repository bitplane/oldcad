# Test files: DynaCADD 2.04 demo, Amiga (Ditek International)

The demo cannot save drawings or export. These are what we fed it and the one file it wrote.

| File | What |
|---|---|
| `basic.dxf` | ours, ENTITIES only, inches: LINE (1,1)-(9,1) colour 1, layer OUTLINE; CIRCLE centre (3,4) r 1.5 colour 3, layer ROUND; ARC centre (7,4) r 1.5, 0 to 90 degrees, colour 5, ROUND; TEXT `DXF IMPORT TEST` at (1,6.5) height 0.5 colour 7, NOTES. Imported with "DXF 2D", background `NONE` |
| `basic.def` | ours, DEF 3.0 after the disk's `DEF300` spec: line, circle, arc, text. Imported with "DEF" into an empty new drawing: all four came in (`pictures/basic-def-import.png`) |
| `basic-plot.PFL` | **written by the demo**: HP-GL, driver `HP-7580.PLT`, to disk, plot scale Drawing, paper D, 11 x 8.5 in drawing. Holds `basic.dxf` as imported (the text as strokes) plus one typed line (1,2)-(9,2) on pen 7. 1016 units per inch, origin not at the drawing's: x = 1 in is -14896, y = 1 in is -9449. Pens: DXF line 1, circle 3, arc 5, text 7 |

Pictures: `basic-dxf-import.png` (the DXF just imported, after `DZALL`), `basic-plotted-screen.png` (same session,
with the second line), `basic-plot-rendered.png` (the PFL drawn by `../notes/tools/hpgl2svg.py`, colours by pen
number, not the program's colours).
No drawing was saved, so nothing was reopened after a restart.

`basic.dxf` was also imported with "DXF 3D": it loads, the mode button reads `3D`, and the four objects show in a
slanted view (`pictures/basic-dxf3d-import.png`). `pictures/basic-def-import.png` is `basic.def` after `DZALL`.
The demo wrote no other file in the second session (no print, PostScript or point-file output was run).

## Output files of one sheet (round 3)
Drawn in the demo (inches, 11 x 8.5): box 1,2 - 7,5; three circles radius 0.3 at 2,6 / 3,6 / 4,6 (made with ARRAY);
text PLATE at 1,7 (default size); horizontal dimension 6.000 under the box, line at y 1.2. The point file is from two
points added afterwards at 8,2 and 9,3. Made by DynaCADD 2.04 (Ditek International). The pictures are renderings of
the files themselves (the demo cannot save, so nothing could be reopened in it).

| File | What | Picture |
| --- | --- | --- |
| sheet-plot.PFL | OUTPUT PLOTTER, HP-7580.PLT, to disk: HP-GL | pictures/sheet-plot.png (our hpgl2svg.py) |
| sheet.PS | OUTPUT POSTSCRPT to disk, PS, Best Fit; no %!PS line | pictures/sheet-ps.png (Ghostscript) |
| sheet-72dpi.IFF | OUTPUT PRINTER, ILBM072.PNT, to disk: IFF ILBM 560x724, 1 bit; drawing turned 90 degrees | pictures/sheet-72dpi.png |
| sheet-points.PTF | OUTPUT POINTFILE of the two points | (text: two "X, Y" lines) |
