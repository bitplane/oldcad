# DR Draw 1.0.1 (Amstrad CPC 6128, CP/M Plus): finer test drawings

Our own drawings, made in the program (Digital Research, 1984; this version dated 11 Nov 85): 40-column screen (DDMODE1), Full layout and 0.25 grid with snap unless said. Coordinates are page units (x right, y up) as typed with the cursor keys on the grid; `../../notes/tools/readpix.py` gives the same numbers for every file.

Made in MAME (`cpc6128`, no window) with scripts in `../../notes/tools/mame/` (`manifest.txt` says which batch script made each file). **Opened again:** all of them, each in a freshly started machine on a disk holding only that drawing, with `Rec`. `pictures/NAME.png` is that screen: the dashed box and stars mark the selected (first) element, the cross is the pointer. For the one-element marker files the mark hides the marker, so `pictures/NAME-output.png` is the same file drawn by `Outp Scr1`.

DR Draw writes only `.PIX` (and keeps `.BAK`); its other output is a printer. `NAME.prn` is what `Outp Pntr` (driver DDFXLR7, Epson) sent to the emulated printer for five of them; `pictures/NAME-print.png` is our rendering of those bytes.


## Lines

| File | Contents | Pair: what differs | Picture | Opened |
|---|---|---|---|---|
| `line-base.pix` | one line (1,7)-(4,9), solid, colour 1 | base | `line-base.png`, `line-base.prn`, `line-base-print.png` | yes |
| `line-dots.pix` | the same, line type 3 (dots) | line-base: type | `line-dots.png` | yes |
| `line-dashdot.pix` | line type 4 (dash-dot) | line-base: type | `line-dashdot.png` | yes |
| `line-dash2.pix` | line type 5 (second dashes; type 2, long dash, is `../line-longdash.pix`) | line-base: type | `line-dash2.png` | yes |
| `line-colour0.pix` | colour 0, black: invisible on screen | line-base: colour | `line-colour0.png` | yes |
| `line-colour3.pix` | colour 3, green | line-base: colour | `line-colour3.png` | yes |
| `line-colour7.pix` | colour 7, also green on this screen: same picture as colour 3 | line-base: colour | `line-colour7.png` | yes |
| `line-moved.pix` | moved with `Move` to (3,6)-(6,8) | line-base: moved | `line-moved.png` | yes |
| `line-copied.pix` | (1,7)-(4,9) and a `Copy` of it at (3,6)-(6,8) | line-base: copied | `line-copied.png` | yes |
| `line-offgrid.pix` | snap off, one line (0.3632,8.9359)-(3.5771,6.7134) |  | `line-offgrid.png` | yes |
| `line-3points.pix` | one line (1,7) (3,9) (5,7) | base of line-closed | `line-3points.png` | yes |
| `line-closed.pix` | (1,7) (3,9) (5,7) (1,7): closed by picking the start again; still a line | line-3points: a fourth point | `line-closed.png` | yes |
| `line-25points.pix` | 25 points picked, x 0.75 to 6.75 in steps of 0.25, y 8 and 9 in turn; **the file holds 24**: the 21st, (5.75,8), is lost |  | `line-25points.png` | yes |
| `line-45points.pix` | 45 points picked (two rows of 23 and 22, y 8/9 then 6.5/7.5); **43 in the file**: the 21st (5.5,8) and 42nd (5,7.5) are lost |  | `line-45points.png` | yes |
| `lines-two.pix` | two lines, (1,9)-(4,9) then (1,7)-(4,7) | base | `lines-two.png` | yes |
| `lines-two-deleted.pix` | the first (selected) line deleted: one line, (1,7)-(4,7) | lines-two: Del | `lines-two-deleted.png` | yes |
| `lines-two-undeleted.pix` | Del then Undl before saving: both, but now (1,7) first and (1,9) second | lines-two: order | `lines-two-undeleted.png` | yes |
| `lines-two-one-red.pix` | `Sel` rectangle around both, then colour 2: only the first line became red | lines-two: colour of one | `lines-two-one-red.png` | yes |
| `line-beyond-page.pix` | after Zoom Out: (1,7)-(4,9) and a line (-2,11.5)-(10.75,4.5) | view-zoom-out: a second line | `line-beyond-page.png` | yes |

## Bars and fills (a bar is (2,7)-(5,9), colour 1)

| File | Contents | Pair: what differs | Picture | Opened |
|---|---|---|---|---|
| `bar-base.pix` | solid fill (interior 1, index 1) | base | `bar-base.png` | yes |
| `bar-fill-hollow.pix` | interior 0 | bar-base: fill | `bar-fill-hollow.png` | yes |
| `bar-fill-vertical.pix` | hatch: interior 3, index 1 | bar-base: fill | `bar-fill-vertical.png` | yes |
| `bar-fill-horizontal.pix` | hatch: interior 3, index 2 | bar-base: fill | `bar-fill-horizontal.png` | yes |
| `bar-fill-diagonal-up.pix` | hatch: interior 3, index 3 | bar-base: fill | `bar-fill-diagonal-up.png` | yes |
| `bar-fill-diagonal-down.pix` | hatch: interior 3, index 4 | bar-base: fill | `bar-fill-diagonal-down.png` | yes |
| `bar-fill-grid.pix` | hatch: interior 3, index 5 | bar-base: fill | `bar-fill-grid.png` | yes |
| `bar-fill-diagonal-grid.pix` | hatch: interior 3, index 6 | bar-base: fill | `bar-fill-diagonal-grid.png`, `bar-fill-diagonal-grid.prn`, `bar-fill-diagonal-grid-print.png` | yes |
| `bar-fill-dots1.pix` | dot pattern: interior 2, index 1 | bar-base: fill | `bar-fill-dots1.png` | yes |
| `bar-fill-dots2.pix` | dot pattern: interior 2, index 2 | bar-base: fill | `bar-fill-dots2.png` | yes |
| `bar-fill-dots3.pix` | dot pattern: interior 2, index 3 | bar-base: fill | `bar-fill-dots3.png` | yes |
| `bar-fill-dots4.pix` | dot pattern: interior 2, index 4 | bar-base: fill | `bar-fill-dots4.png` | yes |
| `bar-fill-dots5.pix` | dot pattern: interior 2, index 5 | bar-base: fill | `bar-fill-dots5.png` | yes |
| `bar-fill-dots6.pix` | dot pattern: interior 2, index 6 | bar-base: fill | `bar-fill-dots6.png` | yes |
| `bar-scaled-uniform.pix` | `Scal`, `Uni`, into the corners (1,6) (7,10): box x 1 to 7, y 6 to 10 | bar-base: scaled 2x | `bar-scaled-uniform.png` | yes |
| `bar-scaled-nonuniform.pix` | `Scal`, `Non`, into (1,7.5) (7,8.5): box x 1 to 7, y 7.5 to 8.5 | bar-base: scaled unevenly | `bar-scaled-nonuniform.png` | yes |
| `bars-two.pix` | white bar (1,7)-(4,9), then red bar (3,8)-(6,10) on top | base | `bars-two.png` | yes |
| `bars-two-put-to-back.pix` | the red one `Back` (Put to Back): it is now first in the file and drawn under | bars-two: order | `bars-two-put-to-back.png` | yes |

## Polygons, circles, arcs

| File | Contents | Pair: what differs | Picture | Opened |
|---|---|---|---|---|
| `poly-l-shape.pix` | polygon (2,7) (5,7) (5,8) (3,8) (3,10) (2,10), solid |  | `poly-l-shape.png` | yes |
| `poly-bowtie.pix` | self-crossing polygon (2,7) (5,9) (5,7) (2,9) |  | `poly-bowtie.png` | yes |
| `poly-26corners.pix` | 26 corners picked: x 0.75 to 6.5 zigzag y 8/9, then (6.5,6.5) (0.75,6.5); **25 in the file**, (5.75,8) lost |  | `poly-26corners.png` | yes |
| `circle-open.pix` | centre (4,8), radius point (5,8), `Open` | base | `circle-open.png` | yes |
| `circle-fill.pix` | the same, `Fill` | circle-open: fill | `circle-fill.png` | yes |
| `circle-r2-open.pix` | centre (4,8), radius 2 | circle-open: radius | `circle-r2-open.png` | yes |
| `circle-scaled-ellipse.pix` | circle-fill after `Scal Non` into (1,7.25) (7,8.75): an ellipse, box x 1 to 7, y 7.25 to 8.75 | circle-fill: scaled | `circle-scaled-ellipse.png` | yes |
| `arc-across-0.pix` | centre (4,8), radius 1.5, 270 to 90 degrees anticlockwise, `Open` |  | `arc-across-0.png` | yes |
| `arc-270.pix` | 90 to 0 degrees (270 degrees of arc), `Open` | base | `arc-270.png` | yes |
| `arc-270-fill.pix` | the same, `Fill` | arc-270: fill | `arc-270-fill.png` | yes |
| `arc-45.pix` | 0 to 45 degrees, `Open` |  | `arc-45.png` | yes |

## Markers

| File | Contents | Pair: what differs | Picture | Opened |
|---|---|---|---|---|
| `marker-base.pix` | one marker at (3,8), type 3 `*` (the default) | base | `marker-base.png`, `marker-base-output.png` | yes |
| `marker-dot.pix` | type 1 `.` | marker-base: type | `marker-dot.png`, `marker-dot-output.png` | yes |
| `marker-plus.pix` | type 2 `+` | marker-base: type | `marker-plus.png`, `marker-plus-output.png` | yes |
| `marker-o.pix` | type 4 `o` | marker-base: type | `marker-o.png`, `marker-o-output.png` | yes |
| `marker-x.pix` | type 5 `x` | marker-base: type | `marker-x.png`, `marker-x-output.png` | yes |
| `markers-3.pix` | three in one element: (2,8) (4,9) (6,8) |  | `markers-3.png`, `markers-3-output.png` | yes |
| `markers-25.pix` | 25 picked, x 0.5 to 6.5, y 9 and 8 in turn; **24 in the file**, (5.5,9) lost |  | `markers-25.png` | yes |

## Text (`Abc 123` from (2,8) unless said)

| File | Contents | Pair: what differs | Picture | Opened |
|---|---|---|---|---|
| `text-base.pix` | Machine lettering, height 0.2339 | base | `text-base.png` | yes |
| `text-simplex.pix` | Simplex, height 0.2047 | text-base: lettering | `text-simplex.png` | yes |
| `text-complex.pix` | Complex | text-base: lettering | `text-complex.png` | yes |
| `text-italic.pix` | Italic | text-base: lettering | `text-italic.png` | yes |
| `text-simplex-big.pix` | Simplex scaled into (1,6.5) (7,9.5): start (0.9949,6.8279), height 1.4128 | text-simplex: size | `text-simplex-big.png`, `text-simplex-big.prn`, `text-simplex-big-print.png` | yes |
| `text-red.pix` | colour 2; height now 0.2047 | text-base: colour | `text-red.png` | yes |
| `text-moved.pix` | moved to (3,7); height now 0.2047 | text-base: moved | `text-moved.png` | yes |
| `text-long.pix` | `The quick brown fox jumps over 9876` from (0.25,8) |  | `text-long.png` | yes |
| `text-punctuation.pix` | three texts: `"#$%&'()*+,-./` at (0.5,9.5), `:;<=>?@` at (0.5,8.25), `[\]^_{\|}~` at (0.5,7) |  | `text-punctuation.png` | yes |

## Settings and views (each is line-base with one setting changed; the line is unchanged)

| File | Contents | Pair: what differs | Picture | Opened |
|---|---|---|---|---|
| `grid-off.pix` | grid dots hidden | line-base: header 91 | `grid-off.png` | yes |
| `grid-double.pix` | grid spacing 0.5 | line-base: header 75 | `grid-double.png` | yes |
| `grid-half.pix` | grid spacing 0.125 | line-base: header 75 | `grid-half.png` | yes |
| `grid-snap-off.pix` | snap off: same picture as line-base | line-base: header 92 | `grid-snap-off.png` | yes |
| `layout-full.pix` | `Lout Full`, which is the default: same picture as line-base | line-base: nothing visible | `layout-full.png` | yes |
| `layout-portrait.pix` | `Lout Port` | line-base: header 26, 59 | `layout-portrait.png` | yes |
| `layout-landscape.pix` | `Lout Land` | line-base: header 26, 59 | `layout-landscape.png`, `layout-landscape.prn`, `layout-landscape-print.png` | yes |
| `view-zoom-in.pix` | saved zoomed in on x 0.69 to 3.31, y 7.50 to 8.99 | line-base: view | `view-zoom-in.png` | yes |
| `view-zoom-out.pix` | saved after one `ZOut` | line-base: view | `view-zoom-out.png` | yes |
| `view-pan.pix` | saved after `Pan` to (5,7) | line-base: view | `view-pan.png` | yes |

## Larger and saved twice

| File | Contents | Pair: what differs | Picture | Opened |
|---|---|---|---|---|
| `mixed.pix` | line, triangle, red diagonal-grid bar, green open circle, vertical-hatched half disc, three markers, Complex text `Mixed 1984` |  | `mixed.png`, `mixed.prn`, `mixed-print.png` | yes |
| `many-96-lines.pix` | 96 lines: one (0.25,10)-(0.75,10) and `Copy` to 8 columns 1 apart, 12 rows 0.25 apart. Opened again on a disk without the FONT files (see below) |  | `many-96-lines.png` | yes |
| `resaved.pix` | (1,9)-(4,9) saved, loaded, (1,7)-(4,7) added, saved under the same name | resaved-bak | `resaved.png` | yes |
| `resaved-bak.bak` | the `.BAK` that save left: only the first line. Opened under a `.PIX` name | resaved | `resaved-bak.png` | yes |

## Not here

- **An empty drawing:** `Save` does nothing when the picture has no elements (also after deleting everything), so no such file can be made.
- **Text with `!`:** the `!` key ends the string like Return.
- **80-column screen (`ASSIGN2.CPC`)**, plotter and screen 2 output, `Rdrw`: not used.
- DR Draw has no groups, symbols, dimensions, layers, line widths, text angles, splines or ellipses as objects (an ellipse is a scaled circle).

`many-96-lines.pix` (18K) saved on the normal working disk but did not load there: `not enough disk space, press DONE`. It loads on a disk with more free room.
