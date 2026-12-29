# SunsetCAD 1.00 fine test drawings

Made in Bruce Pearson's SunsetCAD 1.00 (1992) under Wine 11.0. Each SSD is the editor's own save, unmodified. Every one was opened again in a freshly started editor, with the file name checked in the title bar; the picture is in `reopened/`. SSD is the only drawing format this program writes (its other output is printing). All sheets: A (letter) landscape, inches, scale 1, origin (0, 0), border shown.

## Text

Unless the row says otherwise: one text object `AB`, inserted at (4, 4), Left, Liberation Sans, height 0.5, width 0.25, angle 0, no style, layer 0. Compare each with TBASE.

| File | Difference from TBASE |
|---|---|
| TBASE.SSD | (the base) |
| TWORD.SSD | String `CD` |
| TLONG.SSD | String `ABCDEFGH` |
| TCENTRE.SSD | Alignment Centre |
| TRIGHT.SSD | Alignment Right |
| TMIDDLE.SSD | Alignment Middle |
| TTALL.SSD | Height 1 |
| TWIDE.SSD | Width 0.5 |
| TANG90.SSD | Angle 90 degrees |
| TBOLD.SSD | Bold |
| TITALIC.SSD | Italic |
| TUNDER.SSD | Underline |
| TSTRIKE.SSD | Strike-Out |
| TMONO.SSD | Font Liberation Mono |
| TSERIF.SSD | Font Liberation Serif |
| TTWOL.SSD | Two lines, `AB` and `CD` (Ctrl+Enter) |
| TTWOOBJ.SSD | A second text object `CD` at (4, 3) |
| TTHREE.SSD | Three objects: `AB` at (4, 6) in Sans; `CD`/`EF` (two lines) at (4, 5) in Mono; `GH` at (4, 3), which was saved with font 3, Marlett (a symbol font, so it shows as a small box). Marlett was not chosen on purpose. |

## Arcs

All have centre (5, 4) and radius 1, drawn with the mouse with 0.25 snap. SunsetCAD shows each running counterclockwise from the stored start to the stored end.

| File | Clicks | Stored start, end | On screen |
|---|---|---|---|
| ARCCCW.SSD | Centre - Start - End: (6, 4), (5, 5) | (6, 4), (5, 5) | 90 degrees |
| ARCREV.SSD | Centre - Start - End: (5, 5), (6, 4) | (5, 5), (6, 4) | 270 degrees |
| ARC270.SSD | Centre - Start - End: (6, 4), (5, 3) | (6, 4), (5, 3) | 270 degrees |
| ARCSEM.SSD | Start - End - Midpoint: (6, 4), (4, 4), (5, 5) | (6, 4), (4, 4) | upper half |
| ARCSEM2.SSD | Start - End - Midpoint: (6, 4), (4, 4), (5, 3) | (6, 4), (4, 4) | upper half, although the third click was below. The file is identical to ARCSEM.SSD. Tried once. |

## Layer colours and line styles

| File | Contents |
|---|---|
| COLOURS.SSD | 16 lines from x = 3 to x = 8. Line *i* (0 to 15) is on layer *i*, at y = 5 - 0.25 *i*, and layer *i* has colour index *i*. Index 15 is white, so the lowest line cannot be seen. Active layer 15. |
| STYLES2.SSD | 5 lines from x = 3 to x = 8. Layers 0 to 4 have line styles 0 to 4: Solid (y = 6), Dash (5), Dot (4), Dash Dot (3), Dash Dot Dot (2). Active layer 4. |
