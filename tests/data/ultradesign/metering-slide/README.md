# UltraDesign seed metering slide

`metering-slide.uvw` is the drawing made and saved in the film. It was
also opened in a new UltraDesign V1.0(44)-F session. All dimensions are
in millimetres. The figures are examples for the tutorial.

The ten connected outline segments run through (20,43), (176,43),
(176,50), (198,50), (206,58), (206,70), (198,78), (176,78), (176,85),
and (20,85), then close at (20,43). The body is 156 by 42. The pull tab
projects 30, has 8 by 8 clipped corners, and gives an overall length
of 186. The three full circles have centres (48,64), (88,64) and
(128,64), with diameters 6, 12 and 18. Two rendered 40.0 dimensions
are set at Y=101. They account for eight stored strokes and two
labels. The dimensions share a coincident witness line at X=88.
The other labels are `SEED METERING SLIDE`, `DIA 6`, `DIA 12`,
`DIA 18` and `ALL IN MM`.

| File | Contents and check |
| --- | --- |
| UVW | The original save. Reopened in UltraDesign. |
| ULB | The same 28 objects grouped as the `Metering_Slide` assembly. Reopened with Library Maintenance. |
| DXF | CADVerter V1.0(44) export. Contains 18 LINE and seven TEXT records. The three holes use equal-scale INSERTs of unit ARC blocks with near-zero end angles. CADVerter's reload shows the holes but renders the labels as compressed strokes. Other DXF readers may interpret the arc angles differently. |
| PIC | CADVerter's 640 × 512 ILBM raster, including all lettering. Decoded image. |
| UPU | A 1:1 PasteUp composition with one view on a US Letter portrait sheet. Keep the UVW beside the composition and start PasteUp from that drawer. Reopened preview. |
| EPS and PS | Encapsulated and printer PostScript, with the outline, holes and lettering as strokes. EPS strokes and PS strokes rendered from the files. |
| HPGL | Plotter stream with lettering as strokes. Independent render and CADVerter reload. |
| DMPL and DXY | Houston Instruments and Roland pen plot streams. DMPL strokes and DXY strokes rendered from the files. |

UHAT is reserved for repeating hatch patterns. UPD stores device setup.
The Amiga Preferences driver sends output to `printer.device`.
