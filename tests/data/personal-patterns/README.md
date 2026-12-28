# Personal Patterns test files

Made in **Personal Patterns 4 Deluxe** (demo, About box "Copyright 1999 Water Fountain
Software, Inc., R3 112599"), one file in the plain **Personal Patterns 4** demo, by Water
Fountain Software, Inc., New York. All numbers are made up for these files; none are copies
of a shipped standard size. No names or paths are stored in them.

Every `.mes` was copied to another folder, the program was restarted, the file was loaded,
and `screen/NAME.png` shows the main window and the four measurement boxes (front, back,
sleeve, skirt/pants). Every `.cfg` was put in the program folder as `pp4.cfg`, the program
restarted, and `screen/NAME.png` shows Preferences and the front bodice box.

Values in `.mes` files are **inches**, whatever unit the program shows.

## Measurements (`.mes`)

| File | What is in it |
|---|---|
| `new-blank.mes` | "Begin new measurements" saved at once: every value 0 except Shorts length 16. 33 values |
| `plain-a.mes` | the base set, typed in inches (table below). Armhole levels 0 |
| `plain-a-shoulder.mes` | `plain-a` with one change: Shoulder length 5.125 to 5.625 |
| `plain-a-armhole.mes` | `plain-a` with one change: Front Armhole Level 0 to 7.25. Loads with "Use your front armhole level measurement" ticked and "Using your front armhole level." on the main window |
| `plain-a-cm.mes` | `plain-a` loaded, switched to metric, Front Full Length typed as `46` (cm) in the front box, OK. Full length is 18.110201; the other ten front values also moved by up to 0.00025 in (the box rounds centimetres to 3 places and converts them back). Back, sleeve and skirt values are unchanged |
| `plain-a-plaindemo.mes` | `plain-a-armhole` loaded in the plain (not Deluxe) demo and saved there: the two armhole lines are gone (31 values), so the 7.25 is lost. The other values equal `plain-a` |

`plain-a` values (inches):

| Box | Values |
|---|---|
| Front | full length 18.125, width across shoulders 14.625, center front 15.375, shoulder slope 17.875, shoulder length 5.125, body width 20.875, full body width 22.125, width across chest 13.625, shoulder to apex 10.375, center to apex 3.875, waist 16.125 |
| Back | full length 17.875, width across shoulders 15.125, center back 16.375, neck 6.625, shoulder slope 17.125, full body width 20.375, across shoulder blades 14.125, waist 15.125 |
| Sleeve | overarm 23.125, underarm 17.625, biceps 13.875, elbow 11.875, wrist 7.375 |
| Skirt/pants | center front length 30.125, center back length 30.625, hip 41.375, bottom 45.875, crotch depth 11.625, outseam 39.875, shorts 17.375 (waists as above) |

## Settings (`pp4.cfg`), written by the Preferences box

| File | Lines | Meaning |
|---|---|---|
| `pp4-default.cfg` | 625, 1, 10 | OK with nothing changed and no `pp4.cfg` present: seam 0.625, inches, viewing scale 14 % |
| `pp4-metric.cfg` | 625, 2, 10 | then only "Use Metric" |
| `pp4-seam0500-scale20.cfg` | 500, 1, 16 | inches, seam 0.5, viewing scale 20 % |

## Drawings (`.ptn`), from the Deluxe demo's Drawing window

Format: `../notes/format.md`; reader `../notes/tools/ptnread.py`.

**The demo cannot open a `.ptn` again**, so none of these has been re-opened in the
program. Its File menu (in the Drawing window and for this purpose on the main window) is
greyed, a file name on the command line is ignored, the exe does not accept dropped files,
and no other window of this demo offers a pattern Load (the Jackets and Children demos'
resources do not mention `.ptn` either). Each file therefore has two
pictures in `screen/`:

- `ptn-NAME-screen.png`: **screenshot** of the Drawing window just before saving (not a
  re-opened file). At the default zoom the long pieces do not fit in the window.
- `ptn-NAME-render.png`: **render of the saved file by our reader** (not by the program).
  Small squares are nodes.

### Drawn by hand in an empty Design/Draw window (line 2 `Back`, y down)

Coordinates are inches as stored. Each differs from `line.ptn` in one thing.

| File | What is in it |
|---|---|
| `line.ptn` | one straight line (-10,0) to (0,0), Line tool |
| `two-lines.ptn` | that line and a second one (-10,5) to (0,5) |
| `added-node.ptn` | the line with a node added in the middle and dragged: (-10,0) (-5,-5) (0,0) |
| `separated.ptn` | the line cut in the middle with Separate: two polylines meeting at (-5,0) |
| `rotated.ptn` | the line turned 90 degrees about its left end: (-10,0) to (-10,-10) |
| `freehand.ptn` | one Draw-tool stroke: a zigzag of 19 nodes from x -10 to 0.4 (another shape than `line.ptn`) |
| `metric-line.ptn` | `line.ptn` drawn the same way in a metric session (Measure showed 25.40 cm). Byte-identical |
| `undone.ptn` | two lines drawn, the second undone: `line.ptn` plus two empty polylines |
| `box-deleted.ptn` | two lines, the first box-selected and removed with the Delete key: one empty polyline, then (-10,5) to (0,5) |
| `end-node-deleted.ptn` | two lines, the Delete tool on the left node of the first: a lone point (0,0), then (-10,5) to (0,5) |

### Pattern pieces drafted from `plain-a.mes`, saved from the Drawing window

Default style options, seam allowance 0.625. To make the program offer to save an
unchanged piece, a node was added and deleted again, except in `sloper-front-line.ptn`.

| File | What is in it | Line 2 |
|---|---|---|
| `sloper-front.ptn` | Slopers, front Basic Bodice: 5 polylines, no seam allowance | `Front` |
| `sloper-front-line.ptn` | the same plus one hand-drawn line (-19.3125,-20.75) to (-14.625,-20.75) below the piece | `Front` |
| `blouse-front.ptn` | Semi-fitted blouse front, jewel neckline, waist dart, long sleeve: with facing and seam allowance | `Front` |
| `blouse-back.ptn` | the back of the same blouse | `Back` |
| `blouse-sleeve.ptn` | its long sleeve with cuff | `Front` |
| `pants-front.ptn` | Basic pant front, basic waistband, side zipper, darts | `Front` |
| `pants-back.ptn` | the back of the same pant | `Front` |

## PostScript print-outs (`print/`)

Made through Wine's PostScript printer to a file, from `plain-a.mes` with the default
style options. Vector pages with the program's own page labels (measurement file name,
piece, scale, page number; date on page 1). `screen/print-NAME.png` shows all pages.
The headers carry only `Creator: Wine PostScript Driver` and `Title: Personal Patterns`;
no user names or paths were found in them.

| File | What | Pages |
|---|---|---|
| `pant-front.ps` | Basic pant front, Letter portrait, scale 100 %, seam 0.625 | 8 |
| `pant-front-scale50.ps` | the same at scale 50 % | 2 |
| `pant-front-scale50-seam1500.ps` | scale 50 %, seam allowance 1.500 | 2 |
| `pant-front-pages1-3.ps` | scale 100 %, "Print selected pages only", pages 1 and 3 | 2 |
| `pant-front-a4-landscape.ps` | scale 100 %, A4 landscape | 10 |
| `sloper-front.ps` | front Basic Bodice, scale 100 % (no seam allowance on slopers) | 4 |
| `sloper-front-scale50.ps` | the same at 50 % | 1 |
| `blouse-front.ps` | semi-fitted blouse front, waist dart, jewel neckline, 100 % | 6 |

## Jackets (`jkt-*`), from the Personal Patterns Jackets demo (16-bit, Windows 3.1)

By Water Fountain Software, Inc. Format of `.wfs` and `.txt`: `../notes/format.md`; reader
`../notes/tools/wfsread.py`. All values made up. Each `.wfs` was loaded again after a
restart and `screen/NAME.png` shows the four measurement boxes (same values as saved; for
`jkt-two`, both records).

| File | What is in it |
|---|---|
| `jkt-a.wfs` | one record, `PLAIN A`, typed in inches into a freshly started program (155 bytes). Front, back, sleeve, skirt/pants values are those of the `plain-a` table above (no shorts box). Sex byte 0, the three hidden values 0 |
| `jkt-asho.wfs` | `jkt-a` with one change: shoulder length 5.625 |
| `jkt-cm46.wfs` | `jkt-a` with front full length typed as `46` cm in a metric session: 18.110201; other front values differ by about 0.00025 |
| `jkt-two.wfs` | two records (310 bytes): `PLAIN A` as `jkt-a`, `PLAIN B` the same with front full length 18.625 |
| `jkt-a.txt` | File > Save as Text file of `PLAIN A`, inches |
| `jkt-acm.txt` | the same record saved as text in a metric session (cm, unit not marked). The `.wfs` saved then was byte-identical to `jkt-a.wfs`, so it is not here |

The `.txt` files are reports; the program cannot read them back.

## Children (`chl-*`), from the Personal Patterns Children 2.0 demo (16-bit, Windows 3.1)

Each `.chl` was loaded again after a restart; `screen/NAME.png` shows the top, skirt/pants
and sleeve boxes (same values as saved).

| File | What is in it |
|---|---|
| `chl-a.chl` | girl, typed in inches: height 47.5, chest 24.625, waist 22.375, across back 10.125, neck 11.375, shoulder 3.625, scye depth 6.125, neck to waist 11.125, hip 26.625, waist to hip 5.625, body rise 8.125, trouser bottom 6.875, skirt length 16.625, inside leg 21.375, waist to knee 16.875, sleeve 17.625, wrist 5.375 |
| `chl-asho.chl` | `chl-a` with one change: shoulder 4.125 |
| `chl-boy.chl` | boy (line 2 `B`): 52.5, 26.375, 23.625, 11.125, 12.125, 3.875, 6.625, 12.375, 27.875, 5.875, 8.625, 7.125, skirt length 0, inside leg 23.625, waist to knee 0, sleeve 19.625, wrist 5.625 |
| `chl-cm.chl` | `chl-a` with height typed as `120` cm in a metric session: 47.243999; the other top values differ by up to 0.0002 |
| `chl-seam0500-metric-scale20.cfg` | `CHILDREN.CFG` after Preferences: seam 0.5, Use Metric, viewing scale 20 %. Picture: Preferences and the top box after a restart |

## Jackets and Children print-outs (`print/`)

Printed in Windows 3.1 to a file through its `Apple LaserWriter II NT` PostScript driver,
Letter portrait. `screen/print-NAME.png` shows the pages (renders, not the program's screen).

| File | What |
|---|---|
| `jkt-measurements.ps` | Jackets, Print Measurements of `PLAIN A` |
| `jkt-measurement-form.ps` | Jackets, blank measurement form |
| `chl-measurements.ps` | Children, Print Measurements of `chl-a` |
| `chl-measurement-form.ps` | Children, blank measurement form |
| `chl-front-bodice.ps` | Children, front bodice sloper of `chl-a`, 100 %, 2 pages (the only pattern the demo prints) |
| `chl-front-bodice-scale50.ps` | the same at 50 %, 1 page |

## Not here

- `.std` (standard sizes): the program only reads them. Saving under a `.std` name writes `.mes`.
- DXF: the Deluxe can only make it with a helper program the demo does not ship (`PP3DXF.exe`).
- Jackets and Children demos: no DXF control, and no pattern printing except the Children's front bodice.
