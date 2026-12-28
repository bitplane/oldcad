# Harness shop sign in AutoSketch 5.01

This drawing was made during the film in Autodesk AutoSketch 5.01 for Windows 95 (1998). The board is 36 by 12 inches. Its straight top and bottom edges meet two semicircles with 6-inch radii. A dark red border sits half an inch inside the cut edge. Two half-inch holes, 18 inches apart, sit two inches below the upper straight edge. The lettering is Georgia in dark red. The lower line has a short rule on either side. The paper scale is 1:5, and the drawing uses inches.

The SKF and template contain six lines, four arcs, two circles, two text entities, three linear dimensions and one diameter dimension. The exact model coordinates are in the drawing specifications. The two holes are at (10, 12) and (28, 12), both with radius 0.25 inches. The text insertion points are centered at x = 19. The four annotated measurements are 18.00, 36.00, 12.00 and ⌀0.50 inches.

| Drawing | Verification |
| --- | --- |
| AutoSketch SKF | The master saved in the film, reopened in AutoSketch after restarting. |
| AutoSketch SKT | Template made with the entities retained. Opening a new drawing from the template gave the same sign and dimensions. |
| AutoCAD R12 DXF | Read and rendered with ezdxf. Dimension graphics use lines, text and arrow blocks. Lettering uses a substitute sans-serif font. |
| AutoCAD R14 DXF | Read and rendered with ezdxf. Both exact hole centers and radii, the lettering and all four displayed measurements are present. |
| AutoCAD R14 DWG | Reopened through LibreDWG and rendered via DXF. Includes the border, lettering, hole geometry and visible dimension graphics. |
| Drafix CAD | Reopened in AutoSketch. Retains the Georgia lettering and the heavy paint-border pen in the reopen view. |
| Drafix CAD PORt | Reopened in AutoSketch after shortening the filename header to its basename. The border becomes thin, the serif face becomes sans-serif and the circle records become full-turn arcs. |
| Drawing Web Format | WHIP V00.30 from the unnamed drawing opened from the template. The source filename is empty. The render from the actual file records shows the flattened sign and dimension graphics. |
| Windows Metafile | Rendered with ImageMagick. The paint border is thin, and the geometry and measurements are flattened to display graphics. |

Both DXF variants were checked with an independent reader after AutoSketch's Drawing Interchange import reported `XMFLIB : 7 Invalid message number 305:22` on the film exports. The DWG and DWF checks also use independent readers. These files cover all the drawing types listed by Save As in this copy of AutoSketch, plus its template command. The Print dialog offered only the Laser device. HP-GL plot output requires a Windows plotter driver.
