# XTrkCad 1.1.2 fixtures

The 22 layouts were drawn and saved in XTrkCad 1.1.2. The room is 96 × 48 inches with blank titles. Layout scale is N except in HO. Coordinates are model inches measured right and up from the lower-left room corner. The header dates come from a test clock set to 1 February 1997. Files are unchanged program output.

Each .xtc has its native printed .bmp and a screenshot after reopening in a fresh Wine prefix. The bitmaps are 480 × 240 at 5 dpi except EASED, which is 960 × 480 at 10 dpi. The .xti versions contain the visible selection at its new origin. All 20 were imported into an empty layout and re-saved for comparison. EMPTY and HIDDEN had no visible selection to export. The imported objects took the receiving current layer. Geometry, object data and connections still compared equal after accounting for the layer and possible object IDs.

| Base name | Exact contents | Reopened picture |
| --- | --- | --- |
| BLUE | Same as INK with Dark Blue, colour 128 instead of 0. | BLUE |
| CORNER | Two free straights. (10,8) to (25,8), and (50,33) to (50,43.833333). | CORNER |
| CURVE | Circular track with centre (-10.292263,52.584661), radius 45.375, and open endpoints (22.923379,21.671690) and (10.000108,12.000054). | CURVE |
| EASED | The two straights from CORNER joined with the Normal easement setting. Five objects. First straight starts at (10,8), the far straight ends at (50,43.833333). The new curve has centre (23.750062,34.250035) and radius 26.211722. Both transitions have l0=0, l1=4.917886, R=13.75 and L=9.375. | EASED |
| EMPTY | Blank room, titles and no objects. | EMPTY |
| HIDDEN | Same as SHOWN with only layer 2 switched off. The one track is still stored. | HIDDEN |
| HO | Same as STRAIGHT with the layout scale changed to HO. The straight itself stays N. | HO |
| INK | Black graphical line from (6,19) to (26,27), width value 0. | INK |
| LABEL | SHAPES plus Small label “Stop” at (11.416667,32.833333), stored size 9. | LABEL |
| LAYER | One straight from (5,6) to (25,12) on layer 2, with layer 2 current. | LAYER |
| MERGED | Join applied to TOUCH. One straight from (5,6) to (35,15). | MERGED |
| METRIC | Same stored room, layer, scale and geometry as STRAIGHT. It was saved with Metric display selected. | METRIC |
| POINTS | One original N-scale left turnout placed at (20,20) with angle zero. Through endpoint (28.5,20), diverging endpoint (28,21.25). Two paths share the initial straight segment. All three ends are open. | POINTS |
| SHAPES | BLUE plus a rectangular outline from (32,10) to (45.666667,15.833333), a circle with centre (56,13), radius 5, and an arc of radius 16.342960 around (56.039875,20.550733) with start bearing 120.186059° and sweep 38.425376°. Seven blue graphics objects, including four for the box. | SHAPES |
| SHOWN | Same object as LAYER. Layer 1 is current and layer 2 remains shown. | SHOWN |
| SIDING | POINTS with two straights joined to the through route, extending to (6,20) and (47,20). The diverging endpoint is open. | SIDING |
| SPLIT | MERGED split at (20,10.5) into track IDs 1 and 3. The two middle endpoints hold reciprocal links. | SPLIT |
| STRAIGHT | Single free straight from (5,6) to (25,12), layer 1. | STRAIGHT |
| STRUCT | One original shed structure, placed at (20,29.666667) with angle zero. Local corners (0.5,0.395833) and (2.5,1.395833). A sloping line extends from the lower-left corner to (0.218750,0.687500). | STRUCT |
| TABLE | N-scale turntable at (44,23), radius 4, with no track exits. | TABLE |
| TOUCH | STRAIGHT plus the collinear extension (25,12) to (35,15). The coincident ends are free. | TOUCH |
| WIDE | INK with Draw palette width 3 at 8:1, stored as 24. | WIDE |

CUSTOM.xtp is the original custom designer output, copied from its .cus file and renamed for the Parameter Files dialog. It holds “Short left”, “Short right” and “Low shed”. The paired turnouts use 8-in branch length, 8.5-in straight length, 1.25-in offset and 12° branch angle. The shed is the five-line outline in STRUCT. The library was loaded in the fresh prefix and the shed appeared in the picker. Custom library picture.

The program notes give the field layout and a reader.

## Guide check fixtures

These were drawn in XTrkCad 1.1.2 for the expanded guide. Each row has an unchanged native layout and selection, a 480 × 240 bitmap printed by XTrkCad at 5 dpi with Titles and Borders off, and pictures of the layout reopened and the selection imported into an empty N layout. The first six layouts have a 1 February 1997 test clock in their headers. The section, structure, library-piece and extension layouts use the machine clock of 26 December 2026. All rooms are 96 × 48 in, with empty titles, N scale and visible layer 1 current. Coordinates are stored model inches, and angles below are stored degrees. All unspecified track ends are free.

| Base name | Exact contents | Layout and selection pictures |
| --- | --- | --- |
| MARKER | One empty positioned Note at (30.416667, 20.5). The on-screen page icon survives reopening. | Layout, import |
| UNSNAP | Single straight from (11, 12.166667) to (26.833333, 16.5), made with snapping off. | Layout, import |
| SNAPPED | Same pointer gesture as UNSNAP, with major spacing 12 and 6 divisions on both axes. Endpoints snap to (12, 12) and (26, 16). The grid is a view preference. | Layout, import |
| UNLINK | SPLIT after clicking its middle joint again with SplitTrack. Both endpoints at (20, 10.5) are now free. The app also numbered the second straight 2 when saving after reopening SPLIT. | Layout, import |
| STALL1 | Turntable at (37, 24.916667), radius 5, with one attached east radial straight from (42, 24.916673) to (56, 24.916692). | Layout, import |
| STALL2 | STALL1 plus an attached north radial straight from (37, 29.916667) to (37, 40.833333). | Layout, import |
| SHEDBASE | One custom “Low shed” from CUSTOM, at (20, 25.416667) and angle 0°. Same five local outline segments as STRUCT. | Layout, import |
| SHEDTURN | SHEDBASE with the structure's placement angle set to 270° by a right-drag during placement. The placement origin and all local segments are identical. | Layout, import |
| PECO | Six isolated N Peco-55 library pieces placed in two columns in a new drawing. From bottom to top, the left column is Wye SL-1797 at (16, 17), Crossing SL-xxxF at (16.416667, 25.833333), and Single Slip SL-xxxF at (16.416667, 34.166667). The right column is Curved Right SL-E386F at (73.916667, 17.083333), Scissors Crossover SL-E383F at (73.916667, 25.833333), and Double Slip SL-390F at (73.916667, 34.166667). All placement angles are zero. | Layout, import |
| KATO | Two isolated N Kato Unitrack library pieces. Crossing 15° X15R #20-301 at (47.833333, 22.916667), and Double Crossover #20-210 at (47.833333, 32.916667), both at angle zero. The first description includes byte B0 for the degree sign. | Layout, import |
| SECTIONS | The three original DESIGNS parts placed at zero angle. “Three-way test” at (20, 15.416667) connects its middle branch to “Straight test section” at (28.5, 15.416667). That straight connects to “Curve test section” at (34.5, 15.416667). Its free end is (41.571063, 18.345594). | Layout, import |
| EXTEND | One straight from (7, 12.916667) to (25.25, 12.916691), drawn and lengthened with Modify. | Layout, import |
| EXTARC | EXTEND with an added curve made by Modify right-drag. The curve has centre (25.25, 34.166691), radius 21.25, free end (36.405082, 16.080048), and a reciprocal joint at the previous free end within 0.000056 in of rounding. | Layout, import |

DESIGNS.xtp is the native custom library copied from `xtrkcad.cus`. It contains only the three original designs placed in SECTIONS. “Three-way test” has 8-inch left/right lengths measured parallel to the centre leg, 1.25/1.5-inch offsets, 12°/15° end angles and an 8.5-inch centre leg. “Straight test section” is 6 inches long, and “Curve test section” is a 45° arc of 10-inch radius. Turnout picker after loading the library.

EXTEND.xtr records drawing the first straight and using Modify in an initially empty N layout. The action log includes coordinates rounded to thousandths and pauses in milliseconds. Playback. The companion layout above is the save from the drawing session.

## Creamery runaround film fixtures

Dave Bullis's XTrkCAD 1.1.2 was used to draw and save this N-scale creamery plan for the film. The 96 × 48 in room contains a 72 × 14 in bench with corners at (8, 16) and (80, 30). The two 14 in approaches and the main track lie at y = 22 in, with free ends at (9, 22) and (79, 22). The Peco Code 55 medium left SL-E396F and medium right SL-E395F face inward from (23, 22) and (65, 22). Two short straight extensions and two 51.929 in radius curves join their branches to an 11 in straight at y = 23.5 in. All ten track objects on layer 1 form one connected runaround.

Layer 2 contains eleven Steel Blue strokes and six labels. The creamery occupies (36, 17) to (52, 20). Three lines form the dock from x = 39 to 49 and from y = 20 to 21.5, with the creamery edge closing the fourth side. The 80-point labels name the creamery, bypass and approaches and give the bench dimensions. The heading is 160 points.

| File | Contents and reopen check |
| --- | --- |
| CREAMERY.XTC | Original VERSION 4 save. The room, both layers and all 27 drawing objects were checked after opening the save in the editor. Reopened plan |
| CREAMERY.XTI | Selection export of all 27 visible objects and their track connections. The origin shifts by −7.6469 in horizontally and −15.6469 in vertically. All objects import on the receiving current layer. Imported into an empty N layout |
| CREAMERY.BMP | Original 1920 × 960 indexed bitmap, printed at 20 dpi with titles and borders off. The original contains 211 extra CR bytes in the pixel payload from CRLF expansion. The PNG was decoded after reversing that expansion in the pixel payload. Opened viewing copy |
| CREAMERY.XTR | Native macro starting with the complete reopened plan. It records the connected-track selection check and a click on the left arc. Play Back from an empty layout. Opened in the macro player |
