# Fine pairs, Malz++Kassner CAD 4.5 Economy (4.52d, Malz++Kassner, Braunschweig, 1997)

Drawn by us in the program under Wine, 29 December 2026. A4 upright, 1:1, mm. Format `Malz++Kassner TVG 4.50;`.
Points were typed into the x/y fields of the status line, so they are exact. Coordinates below are sheet mm from the lower left (file value = x-105, y-148.5).
Every .t4g was opened again after a restart: `shots/NAME.png` is that picture (screen colours; the pink frame is the sheet). No names or paths of ours in the files (grep checked).
Unless said otherwise: layer "Zeichnung" (1), width 0, line style "*Standard", both colours black.

## One line, one setting changed (all (50,100)-(150,100))
| File | Difference from line.t4g |
|---|---|
| line | none (base) |
| lstyle5 | line style menu entry 5 "Strichlinie schmal" |
| lstyle7 | line style menu entry 7 "Strichpunktlinie schmal" |
| scrgreen | screen colour green |
| outgreen | output colour green (black on screen) |
| width05 | width 0.5 |
| layer7 | layer "Texte" (7th entry of the layer menu, number 4 in the file) |
| layer1 | layer "Bemaßungen" (1st entry, number 3 in the file) |
| title | drawing details: Titel "TITEL", Thema "THEMAAUTOR" (both typed into Thema; Autor stayed empty), Kommentar "KOMMENTAR" |

## Objects
| File | Content |
|---|---|
| arcccw | arc, centre (100,150), radius 50, from 0° to 90° anticlockwise (start (150,150), end (100,200)) |
| arccw | the same three points with F2 (direction reversed): the 270° arc, clockwise |
| sector, segment | as arcccw with Bogenmodus Sektor / Segment |
| circ30, circ40 | circle, centre (100,150), through (130,150) / (140,150) |
| ellipse | Ellipse > Rechtwinklig, centre (100,150), corner point (140,170): half-axes 40 and 20 |
| ellrot | Ellipse > Gedreht, entered (100,150), (140,180), (88,166); stored axis ends (76,182) and (76,132) |
| ellarc | Ellipsenbogen > Rechtwinklig, centre (100,150), (140,170), start (140,150), end (100,170) |
| triangle | Polygon > Dreieck (50,100) (150,100) (100,180) |
| polygon | Polygon > Beliebig (50,100) (150,100) (150,160) (100,130) (50,160) |
| polyline | Linie > Linienzug (50,100) (100,150) (150,100) (200,150) |
| curve | Kurve, two straight pieces (50,100) (100,150) (150,100) |
| surfsemi | Fläche: line (50,100)-(150,100), 3-point arc back to (50,100) through (100,150) (a half circle) |
| surfflat | the same, arc through (100,130) |
| marker | Geometrie > Markierung at (100,150) |
| blkrot30 | internal block "ECK": lines (0,0)-(20,0)-(20,10). Instance at (50,100) unturned (it replaced the originals) and one at (100,150) turned 30° anticlockwise |

## Text ("TEXT1", DejaVu Sans, 5 mm, at (100,150)); each adds one thing to the one before
| File | Change |
|---|---|
| text1 | plain |
| textrot | Drehwinkel 90 |
| textul | 90° and Unterstreichen |
| textrght | 90°, underlined, right aligned |
| text2ln | the same with a second line "ZEILE2" |

## Dimensions (default Maßparameter, layer Bemaßungen)
| File | Content and clicks |
|---|---|
| dim120, dim130 | Strecke, Punkte: (50,100), (150,100), line at (100,120) / (100,130) |
| dimvert | (50,100), (50,200), line at (30,150) |
| radius | Radius, Punkte: centre (130,150), circle point (100,180), then (70,150), (150,180), (140,170) for line and number: "R 42,43" |
| diameter | Durchmesser, Punkte: centre (130,150), circle point (100,180), then (70,150), (150,180): "Ø84,85" |
| angle | Winkel, Punkte: side 1 (100,100)-(160,100), side 2 (100,100)-(100,160), arc through (130,130): "90°" |

No circle is drawn under the radius and diameter dimensions.

## export/ (other formats, made from the files of the same name after the restart)
`line, surfsemi, text1, blkrot30, diameter` as .emf; `line, surfsemi, text1` as .wmf (with placeable header); `surfexp.t4g` = surfsemi exported as TVG 4.5 (reopened, `shots/surfexp.png`). The .emf and .wmf files were not imported again.
