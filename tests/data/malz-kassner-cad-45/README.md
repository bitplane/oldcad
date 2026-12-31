# Test drawings, Malz++Kassner CAD 4.5 Economy (4.52d), made 29 December 2026

Made by us in the program (Wine), A4 upright sheet, scale 1:1, mm, default settings. Format header `Malz++Kassner TVG 4.50;`. `shots/NAME.png` is each drawing opened again after a restart (screen colours; the pink dashed frame is the sheet). The files hold two dates, no author or path; Titel/Thema/Autor are empty. Exact coordinates: `python3 -I ../notes/tools/t4g.py *.t4g` (mm from the sheet's lower left).

A = (20.48, 99.24), B = (119.94, 158.54), C = (70.44, 129.12).

| File | Content |
|---|---|
| 01-line.t4g | one line A-B, width 0, both colours black |
| 02-line-width07.t4g | as 01, width 0.7 |
| 03-line-outputred.t4g | as 01, **fill** colour red (so the line stays black) and width 0.25 |
| 04-line-screenred.t4g | as 01, **line** colour red |
| 05-rect.t4g | rectangle, corners A and B (stored as a Surface with 4 points) |
| 05-rect.emf | 05 exported as Enhanced Metafile; not reopened |
| 06-circle.t4g | circle, centre C, through (119.94, 129.12) |
| 07-arc.t4g | quarter arc, centre C, same radius, from 90° to 180° |
| 08-ellipse.t4g | upright-axis ellipse ("Rechtwinklig"), centre C, half-axes to the right 49.50 and up 24.75 |
| 09-spline.t4g | spline through 4 points zigzagging between y = 99.24 and 158.54 |
| 10-hexagon.t4g | regular hexagon (Seitenanzahl 6), centre C, one corner at (119.94, 129.12) |
| 11-text.t4g | text "Test 123", Schrifthöhe 5 mm, at C |
| 12-text-height10.t4g | as 11, Schrifthöhe 10 mm |
| 15-dimension.t4g | horizontal dimension "99,46" between (20.48, 99.24) and (119.94, 99.24), line placed below |
| 16-hatch.t4g | rectangle (51.30, 59.08)-(144.69, 105.77) with a circle inside, centre (98.00, 82.42), radius 14; hatched with Schraffur>Objekte, *Standard hatch: lines over the whole rectangle, circle included |
| 17-hatch-cross.t4g | as 16, hatch "Vollinie 0,25 auf 5mm, 45°+135°" |
| 18-hatch-area.t4g | same shapes, Schraffur>Generierte Fläche, *Standard hatch, the circle left clear |
| 18-hatch-area.wmf | 18 exported as Windows Metafile with placeable header; not reopened |
| 18-hatch-area-noheader.wmf | the same without the placeable header; not reopened |
| 20-two-layers.t4g | four lines: three on layer 1 "Zeichnung": (20.42, 97.99)-(119.57, 157.19)-(159.03, 105.51) and (70.00, 127.59)-(70.23, 49.12), drawn with Shift snap (end point, then midpoint of the first line); one on layer 4 "Texte": (159.03, 58.52)-(20.42, 49.12) |
| 21-block.t4g | internal block "Zeiger" (a circle of radius 14.10 with a horizontal diameter, insertion point at the centre), inserted twice: unrotated at (41.57, 96.11) and rotated 90° at (135.54, 222.97), scale 1. The first instance replaced the original objects ("Objekte durch Instanzen ersetzen") |
| 19-area.t4g | one Fläche (Surface): from (41.96, 105.77) a line to (135.35, 105.77), a line to (135.35, 161.81), a circular arc (more than a half circle, going left and below) to (88.66, 189.83), closed by a straight line to the start |

The text dialog offered Arial; the files say "Tahoma" (Wine's substitute, probably).

**Missing:** T4G export, attributes, a block from a library file (.t4l), imported bitmaps. This Economy menu has no BMP or DXF export. Entries 05.emf and the two .wmf files are exports: the .emf was not reopened; 18-hatch-area.wmf imports back (Datei > Import) with rectangle, circle and hatch lines.

## rocking7 (made for the film, 30 December 2026)
`rocking7.t4g`, A4 landscape, mm, scale 1:1: a branding iron for apple crates. Left, the mark as it prints: a "7" (closed polygon, top bar 40 x 8, typed points (55,162) (95,162) (95,154) (77,120) (65,120) (81,152) (55,152)) over a rocker (Fläche of two 3-point arcs, radii 40 and 31 about (75,142), and two straight ends), both filled black. Middle, a dash-dot line x = 137.5. Right, their mirror images (the face of the iron). Texts "AS IT BURNS", "FACE OF THE IRON", title "ROCKING SEVEN - CRATE BRAND" (DejaVu Sans, 7 and 10 mm, centred). Two dimensions on the left 7 (40 across the top, 8 bar). Side view: face plate (40,20)-(48,80), two braces, shank (75,47)-(205,53), handle (205,38)-(275,62) with all corners rounded R8 and hatched (*Standard), dimensions 130 and 70. Coordinates are from the sheet's lower left (note: `../notes/tools/t4g.py` assumes A4 portrait, so on this landscape sheet add 43.5 to its x and take 43.5 off its y). `rocking7.emf`, `rocking7.wmf`: the same drawing exported from the program (all objects); not imported back. `shots/rocking7.png`: the .t4g opened again after a restart.
