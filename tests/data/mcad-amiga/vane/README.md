# Windmill tail vane

This flat pattern was drawn and saved during the filmed mCAD 1.2.5 take.
It replaces a bent sheet-metal vane and reuses the two mounting straps.

| File | Contents | Picture |
| --- | --- | --- |
| VANE.cad | One closed seven-vertex outline and four closed 37-vertex hole strokes in two groups, all in pen 4. Pen 5 carries one dashed centerline and 92 solid lettering strokes. | Reopened in mCAD |
| strap-holes | Native part containing both circles from the first strap. They remain one selectable group. | Placed with Part Open |
| VANE.plt | Whole-drawing HP-GL from Project → Plot. Pen 4 draws the outline and the holes. Pen 5 draws the centerline and lettering. | Decoded plot |
| VANE.plt0 through VANE.pltF | Sixteen streams from Project → ..1 Pen. File 0 contains initialization. Files 4 and 5 hold the paths for the corresponding pens. The other files carry pen controls with no drawing paths. | Decoded pen files |
| VANE.prn | Rotated Epson output from Project → PrtScrn, captured after reopening and zooming out one step to leave clear margins. There are 960 dot columns and 98 eight-dot bands. | Decoded raster in printer orientation |

The outline spans X 140 to 740 and Y 220 to 540 in drawing units. At 40
units per inch, that is 15 in long by 8 in across the broad end. The
straight neck is 7 in long and 3 in wide. The centerline runs from
X 140 to 740 at Y 380.

The shop notes give a nominal ½ in drill diameter. They place the first
pair of hole centers 1½ in from the left edge, with 2 in across centers
and 3 in along the neck between pairs. The circle was set by eye and the
copies were placed with the pen. The stored strokes span about 0.473 in.
The first column is 1.517 in from the left edge. The vertical center
pitch is 1.986 in and the horizontal column pitch is 3.013 in, with
the right column about 0.014 in lower. The written dimensions give the
intended layout.

The plot previews use the device coordinates. The blue dashed line
represents the HP-GL line-type command in the preview. The print preview
shows the dot bands as written to the file. The printer renders the centerline as a solid stroke. The file layouts are in
mCAD format notes.
