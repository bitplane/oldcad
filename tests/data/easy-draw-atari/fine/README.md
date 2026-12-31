# Easy-Draw 2.26: finer test drawings

Supercharged Easy-Draw 2.26 (Migraph, 1987-88; the About box names Paul Mazurek and Kevin Mitchell). Drawn in the program on an emulated Atari ST (Hatari, ST High). Letter portrait unless said, inch units, grid snap ON at 1/4 inch (228 units), so these differ from the snap-off files one folder up. Coordinates are the metafile's own words, x to the right and y down. Every file was opened again in the program after a restart (the title bar showed its name) and has a picture in `pictures/`: the 640 x 400 screen. Polyline, sector and position numbers in the table were compared with read_easy_draw.py. Settings carry on from one drawing to the next (font size, snap spacing, line width and ends), and are saved in the file. GEM is the only format the editor saves; there are no older versions or exports.

| File | Contents | Picture |
|---|---|---|
| `ARC.GEM` | Circular arc, centre (-910,-2730), radius 455, 270 to 0 degrees. | png |
| `CIRCLE.GEM` | Circle, centre (-910,-2730), radius 455. | png |
| `EARC.GEM` | Elliptical arc, radii 910 and 455, 270 to 0 degrees. | png |
| `ELLIPSE.GEM` | Ellipse, centre (-910,-2730), radii 910 and 455. | png |
| `EPIE.GEM` | Elliptical sector, radii 910 and 455, 270 to 0 degrees. | png |
| `GROUP2.GEM` | TWORECT after Select All, Arrange > Create. | png |
| `LINE1.GEM` | One straight line (-2730,-3640) to (-1820,-3185). Saved with F1. | png |
| `NEST.GEM` | GROUP2 plus a third rectangle below, then Select All and Create again: a group inside a group. | png |
| `NESTEXPL.GEM` | NEST after one Explode. | png |
| `PIE.GEM` | Circular sector, centre (-910,-2730), radius 455, 270 to 0 degrees. | png |
| `RBASE.GEM` | Base rectangle (-2730,-3640) to (-1820,-3185): solid line, default width, white fill, colour 1. | png |
| `RCOLLN.GEM` | RBASE with line colour 2. | png |
| `RFBRICK.GEM` | RBASE with swatch column 2 row 2 (interior 2, style 9). | png |
| `RFCOL2.GEM` | RFSOLID with fill colour 2. | png |
| `RFGREY.GEM` | RBASE with swatch column 1 row 3 (interior 2, style 2). | png |
| `RFHATCH.GEM` | RBASE with swatch column 4 row 2 (interior 3, style 1). | png |
| `RFSOLID.GEM` | RBASE with the solid black swatch (interior 2, style 7), fill colour 1. | png |
| `RFWEAVE.GEM` | RBASE with swatch column 3 row 1 (interior 2, style 16). | png |
| `RLINE2.GEM` | RBASE with Line menu style 2 (first broken one). VDI line type 2. | png |
| `RLINE3.GEM` | RBASE, menu style 3. Type 3. | png |
| `RLINE4.GEM` | RBASE, menu style 4. Type 5. | png |
| `RLINE5.GEM` | RBASE, menu style 5. Type 4. | png |
| `RLINE6.GEM` | RBASE, menu style 6. Type 6. | png |
| `RNOLINE.GEM` | RBASE with Line > None (white rectangle without outline, so the picture looks empty). | png |
| `RRECT.GEM` | Rounded rectangle, same corners as RBASE. | png |
| `RSHADOW.GEM` | RBASE with Pattern > Shadow. | png |
| `RTRANSP.GEM` | RBASE with Pattern > Transparent. | png |
| `RWIDTH1.GEM` | RBASE with the 1st width bar. Width 23 (the untouched default is 1). | png |
| `RWIDTH2.GEM` | 2nd width bar, 43. | png |
| `RWIDTH3.GEM` | 3rd width bar, 63. | png |
| `RWIDTH4.GEM` | 4th width bar, 83. | png |
| `TBOLD.GEM` | TEXT1 in Bold. | png |
| `TCOL2.GEM` | TSIZE10 with text colour 2. | png |
| `TDUTCH.GEM` | TSIZE10 in the Dutch face. | png |
| `TEXT1.GEM` | Text block "ABC 123", Swiss 7 pt, one line. | png |
| `TEXT2.GEM` | Text block with two lines, "ABC" and "DEF" (10 pt: size carried over from earlier changes). | png |
| `TITALIC.GEM` | TEXT1 in Italic. | png |
| `TJUST.GEM` | TSIZE10 with Text > Justify turned OFF (it is on by default). | png |
| `TOUTL.GEM` | TEXT1 Outlined. | png |
| `TSIZE10.GEM` | TEXT1 at 10 pt. The base for the next three. | png |
| `TSIZE24.GEM` | TEXT1 at 24 pt. | png |
| `TUNDER.GEM` | TEXT1 Underlined. | png |
| `TWORECT.GEM` | Two rectangles, not grouped. | png |

## Added 31 December

Coordinates are the file's own words; 910 units are one inch on Letter paper, x right, y down, page centre at 0,0. All opened again.

| File | Contents | Pair, and what differs | Picture |
|---|---|---|---|
| `PBASE.GEM` | Polyline tool, open, 2 points (-2730,-3640) (-1820,-3640). |  | png |
| `POLY.GEM` | Open polyline, 4 points (-2730,-3640) (-1820,-3640) (-1820,-2730) (-910,-2730). | PBASE: two points added in Edit > Polyline | png |
| `POLYCLOS.GEM` | POLY after Edit > Open/Close: closed (first point repeated). | POLY: open/closed | png |
| `POLYFILL.GEM` | POLYCLOS with fill swatch column 1 row 3. | POLYCLOS: fill | png |
| `POLYFLIP.GEM` | POLY after Edit > Flip > Left/Right. | POLY | png |
| `POLYFLPV.GEM` | POLY after Edit > Flip > Up/Down. | POLY | png |
| `POLYMIRR.GEM` | POLY after Edit > Mirror > Right: the original and a mirrored copy. | POLY | png |
| `POLYROT.GEM` | POLY after Edit > Rotate (90 degrees about its box centre). | POLY | png |
| `LARRST.GEM` | LINE1 with an arrowhead at the start. | LINE1: start end style | png |
| `LARREND.GEM` | LINE1 with an arrowhead at the end. | LINE1: end style | png |
| `LRNDST.GEM` | LINE1 with a round start. | LINE1: start end style | png |
| `LROUND.GEM` | LINE1 with both ends round. | LINE1, LRNDST | png |
| `ARRWIDE.GEM` | LINE1 with the 4th width bar (83) and an arrow at the end. | LARREND: width | png |
| `COPY.GEM` | LINE1 after Edit > Copy: the copy is offset (+450,+450). | LINE1 | png |
| `DELETED.GEM` | TWORECT with the left rectangle deleted: its records are gone. | TWORECT | png |
| `OVERLAP.GEM` | Two rectangles, (-2730,-3640)-(-1820,-3185) then (-2275,-3412)-(-1365,-2957), drawn in that order. |  | png |
| `FRONT.GEM` | OVERLAP after Arrange > Put in Front on the first rectangle: it now comes last in the file. | OVERLAP: order | png |
| `MOVED.GEM` | RBASE dragged to (-1820,-2730)-(-910,-2275). | RBASE: position | png |
| `STRETCH.GEM` | RBASE stretched by a corner handle to (-2730,-3640)-(-910,-2730). | RBASE: size | png |
| `EMPTY.GEM` | Page > Erase All, then saved. No figures and no settings record. |  | png |
| `PSNAP8.GEM` | RBASE with grid spacing set to 1/8 inch. | RBASE: spacing | png |
| `PSNAP2.GEM` | RBASE with grid spacing 1/2 inch. | RBASE: spacing | png |
| `PLAND.GEM` | RBASE after Page > Size > Landscape (Letter). | RBASE: orientation | png |
| `PA4.GEM` | RBASE after Page > Size > DIN A4. | RBASE: paper | png |
| `PLEGAL.GEM` | RBASE after Page > Size > Legal. | RBASE: paper | png |
| `PIEROT.GEM` | PIE after Edit > Rotate: centre (-910,-2275), 0 to 90 degrees. | PIE | png |
| `PIEFLIP.GEM` | PIE after Flip > Left/Right: centre (-455,-2730), 180 to 270 degrees. | PIE | png |
| `ARCFLPV.GEM` | ARC after Flip > Up/Down: centre (-910,-2275), 0 to 90 degrees. | ARC | png |
| `FREEHAND.GEM` | Freehand stroke through (-2730,-3640) (-2275,-3185) (-1820,-3640) (-1365,-3185) (-910,-3640), stored as a 33-point open polyline. |  | png |
| `FREEWIDE.GEM` | The same stroke drawn with width 83 and an arrow at the end still current. | FREEHAND: width, end | png |
| `MIX.GEM` | Rectangle, straight line, ellipse, circular sector and the text "MIXED 42" on one page. |  | png |
| `MANY.GEM` | RBASE copied with Select All + Edit > Copy 7 times: 128 rectangles, many on top of one another. | RBASE | png |

## Patterns, pages and what oldcad wrote

All opened again.

| File | Contents | Picture |
|---|---|---|
| `TBRICK.GEM` | RFBRICK with Pattern > Transparent. | png |
| `UPAT.GEM` | RBASE, transparent, with a User Pattern: one dot in each of the first eight rows, from the top left and one further right each time. | png |
| `UPAT2.GEM` | RBASE, transparent, with the last swatch but one, whose diagonal lines are also saved as a user pattern. | png |
| `PLEGL.GEM` | RBASE on Legal, landscape. | png |
| `PDBLP.GEM`, `PDBLL.GEM` | RBASE on Double, portrait and landscape. The program says that the landscape page is 4297 by 2780 tenths of a millimetre, but its units make it 4318 by 2794. | png |
| `PB5P.GEM`, `PB5L.GEM` | RBASE on B5, portrait and landscape. | png |
| `PA4L.GEM` | RBASE on A4, landscape. | png |
| `PA3P.GEM`, `PA3L.GEM` | RBASE on A3, portrait and landscape. | png |
| `SHAPES.GEM` | Made by oldcad, then opened in Easy-Draw and saved again there. Fills, a shadow, round shapes, line ends and widths, groups and four texts. | png |
| `LETTERS.GEM` | The same way: polylines of 60 to 128 points, one of 300 in pieces, and texts in all three faces. | png |

## Not here

Elliptical variants of flip and rotate, Arc/Pie angle editing, Break Poly, image placement (there is a placed image one folder up), align and even spacing, rulers, metric grid spacing other than what A4 set, Dutch in further sizes, accented and very long text. The program has no layers, dimensions, symbols or 3D.
