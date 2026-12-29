# Professional Power CADD 6.5.0 test drawings

These drawings were made in the 19 October 1992 DOS build by Professional Power Cadd, Inc.

| File | Contents | CAD reopen or rendered plot |
| --- | --- | --- |
| START.DWG | One horizontal line and one axis-aligned rectangle, default US units and drawing attributes. Drawing number `1`, revision `A`, description `Line and rectangle`. 346 bytes. | Reopened after restarting DOSBox-X |
| GLINEA.DWG | One line from (−2, 0) to (2, 0) inches, entered from the keyboard. Drawing number `2`, revision `A`, description `Geometry`. 212 bytes. | Reopened |
| GLINEB.DWG | Same as GLINEA, changing only the second endpoint to (2, 1) inches. The two DWG byte streams differ only in two copies of that Y coordinate. 212 bytes. | Reopened |
| GCIRCLE.DWG | One circle, centre (0, 0) inches and radius 1 inch. Keyboard point entry with CIRCLE → CIRCLE → CENTER/POINT. ID `2/A`, description `Geometry`. 224 bytes. | Reopened |
| GBLANK.DWG | Empty drawing, ID `2/A`, description `Geometry`. Saved and reopened as GARC.DWG in DOS, then renamed for this collection. 162 bytes. | Reopened |
| GELL.DWG | One horizontal ellipse centred at (0,0), radii 2 and 1 inches, ratio 2:1. ELLIPSE → CTR/PT, with centre (0,0) and perimeter point (2,0). ID `2/A`, description `Geometry`. 236 bytes. | Reopened |
| GSPL.DWG | One spline through (−2,0), (−1,1), (1,−1), (2,0), entered in that order in inches with default endpoint slopes. ID `2/A`, description `Geometry`. 238 bytes. | Reopened |
| GARC90.DWG | One 90° circular arc of radius 1 inch, starting at (1,0) and ending at (0,1). Default colour 16, structure 1, width 1, layer 1. ID `2/A`, description `Geometry`. 224 bytes. | Reopened |
| GARCRAD.DWG | The same arc as GARC90 with colour 1, structure 2, width 2 and layer 2. Only the four attribute bytes change. Colour 1 is black against the default black canvas. ID `2/A`, description `Geometry`. 224 bytes. | Reopened with the black arc on the black canvas |
| GLAY2.DWG | Same horizontal line and metadata as GLINEA, on layer 2. Only one byte changes. 212 bytes. | Reopened |
| BPORT.DWG | GLINEA opened and saved again with one attached port near the midpoint (click at 262,236). The host line and drawing metadata are identical. The port is stored at approximately (−0.00539,0) inches. 232 bytes. | Reopened |
| BPON.DWG | BPORT plus a line drawn by clicking at (350,236) on the host line with `PORTS ON`, then entering `1x1y`. The new line starts at the stored port (−0.0053867,0) and ends at (1,1), in inches. 282 bytes. | Reopened |
| BPOFF.DWG | Same host, port, click and typed endpoint as BPON, with `PORTS OFF`. The new line starts at the snapped point under the cursor (0.8546667,0), away from the port, and ends at (1,1), in inches. 282 bytes. | Reopened |
| BFREE.DWG | BPORT plus a standalone port at (−0.4158667,−0.6387898) inches. The line with its first port and the separate port have two entity records. 274 bytes. | Reopened |
| BCOMB.DWG | Same geometry as BFREE after adding the line and separate port to one permanent entity with `COMBINE`. The line and both ports are now in one record. 252 bytes. | Reopened |
| BATTR.DWG | BFREE with only the on-stroke port's layer changed from 1 to 2. The line and the independent port keep layer 1. The entire file differs from BFREE at byte offset `0xd1`. 274 bytes. | Reopened |
| BLINEAT.DWG | BFREE with `PORTS OFF` for the edit, and the line changed to colour 15 (yellow), structure 2 (dotted), width 2 and layer 2. Both ports remain on layer 1. Four bytes differ from BFREE. 274 bytes. | Reopened |
| BSEP.DWG | BCOMB after `SEPARATE`. One line and two independent ports, at the same drawing coordinates as before. Three entity records. 296 bytes. | Reopened |
| CDIM.DWG | One horizontal dimension between entered points (−2,0) and (2,1) inches, with its dimension line and label moved separately, external arrows and inch-only label `4"`. No underlying line. Drawing ID `3/A`, description `Annotation`. 500 bytes. | Reopened |
| CTEXTA.DWG | One `MARK` text element, horizontal, left justified, normal font 0, 0.5 inches high, clicked insertion at drawing coordinates (−1.612257, 0.109367). Default white attributes, ID `3/A`, description `Annotation`. 222 bytes. | Reopened |
| CSEC0.DWG | One rectangle with opposite corners (−2,−1) and (2,1) inches. Clean boundary used for the two section tests. ID `3/A`, description `Annotation`. 296 bytes. | Reopened |
| CSEC1.DWG | Same rectangle plus the partial 45° hatch left when SECTION reported `INVALID BOUNDARY DESCRIPTION`. Requested spacing 0.250 inches. The saved hatch entity contains five distinct strokes, each written three times. 738 bytes. | Reopened |
| CSEC2.DWG | Same rectangle and spacing, filled successfully at 30°. The saved hatch entity contains 14 distinct strokes, each written three times. 1494 bytes. | Reopened |
| CTEXTE.DWG | CTEXTA edited in place to read `MARS`. Same insertion, type size, font and attributes. 222 bytes, with only the final letter byte changed. | Reopened |
| BAR.SYM | One library definition named `BAR`, with a visible thumbnail. The original is a white horizontal line from (−2,0) to (2,0) inches, with origin (0,0). Set ID `BAR/A`, description `Single bar`. 1724 bytes. | GET SET and placement into an empty drawing |
| BOX.PRT | Standard Part with one white rectangle, opposite corners (−2,−1) and (2,1) inches. Part ID `BOX/A`, description `Four by two`. The 296-byte file has the same geometry bytes as CSEC0.DWG. `.PRT` was entered explicitly. | Retrieved with GET PART |
| BOXHP.PLT | HP-GL plot of BOX.PRT at 1:1, written by device PR. Pen 1 traces the closed 4×2-inch rectangle. 1016 plot units per inch, 86 bytes. | Plot stream rendered as a picture |
| BOXDM.PLT | Houston Instrument DMPL plot of the same rectangle at 1:1. The stock HI driver sent the 83-byte stream to DOSBox-X's COM2 file capture. Pen 1 and 1000 units per inch. | Plot stream rendered as a picture |
| METBOX.DWG | Same rectangle, metadata and typed coordinates as CSEC0.DWG. Here **NEW DRAWING → METRIC UNITS** selected the saved file units while entry was still in inches. Stored coordinates are multiplied by 2.54 for centimetres. 296 bytes. | Reopened |
| LBASE.DWG | One horizontal line from (−2,0) to (2,0) inches. ID `1/A`, description `Line test`. 212 bytes. | Reopened |
| LBREAK.DWG | The LBASE line after LINE → BREAK LINE from (−1,0) to (1,0): one entity holding two line elements. The save dialog kept the earlier text and the new typing was added, so ID is `11/AA`, description `Line testLine test`. 240 bytes. | Reopened |
| ARC3.DWG | Quarter circle made with ARC → 3 POINTS: (1,0), (0,1), then (.7071,.7071) typed. Compare GARC90 (same arc by radius): here the centre is about −0.000023 and the radius 1.000023. ID `1/A`, `Arc test`. 224 bytes. | Reopened |
| DIMDEF.DWG | Horizontal dimension from (−2,0) to (2,0) inches, accepted unchanged: TEXT 0.100, ARROW 0.100, label `4"`. ID `1/A`, `Dim test`. 444 bytes. | Reopened |
| DIMBIG.DWG | As DIMDEF with TEXT 0.300 and ARROW 0.250. 444 bytes. | Reopened |
| TSTYLE.DWG | One text `ABC`, SIZE 0.3, ROTATION 30, right justified, underline, font 0. ID `1/A`, `Text test`. The picture shows Fast Text mode. 221 bytes. | Reopened |

## Headgate hand wheel (the film's drawing)

| File | Contents | CAD reopen or rendered plot |
| --- | --- | --- |
| HGWHEEL.DWG / HGWHEEL.PLT | A 12 inch hand wheel centred on (0,0): circle radius 6; six windows, each two lines and two arcs (radius 4.75 and 1.75) combined into one entity and copy-rotated by 60°, spokes 1.25 wide; 0.75 square; 0.5 hole at (0, 5.375), all colour 16 except the windows (12). 45° section hatch at 0.2 spacing (colour 10). Horizontal dimension `12"`, radial `4 3/4"`, labels `3/4 SQ.`, `1/2 HOLE`, `SPOKES 1 1/4`; title `HEADGATE WHEEL  1/2 IN. PLATE`, 0.5 high. Number `1`, revision `A`, description `Headgate wheel`. 16214 bytes. The PLT is HP-GL from PLOT/PRINT, device `PR`, scale 1=1; its figures are `LB` labels. | Reopened, plot rendered (labels in a stand-in font) |
