# Finer test drawings: Elite Software Drawing Board 6.01.195 (2011 demo)

Made by us in the program (Elite Software Development, Bryan, Texas; drawing control MetaDraw by Bennet-Tec) under Wine 11. Each drawing starts from an empty Letter page, portrait, 1/4" = 1'-0", feet and inches (`../blank.dbp`), gets one thing, and is saved with File > Save As. Coordinates are in feet, x right and y down from the page's top left corner.

Then the program was restarted and each `.dbp` opened again: `pictures/NAME.png` is the page then, and `.wmf`, `.emf` and `.mdp` (MetaDraw) were exported from that reopened drawing with File > Export. DXF is left out: its exports hold no objects (see `../README.md`), and BMP is tens of MB each.

Reader: `../../notes/tools/readdbp.py`; format: `../../notes/format.md`.

Not here: rooms, walls, doors, windows, ducts and other smart figures (the Rhvac and Ductsize catalogs have Copy greyed and dragging fails under Wine); a font other than Arial (a name typed in the Font box did not reach the file); rounded-rectangle corner radius, free rotate, margins, page sizes other than Letter, grid settings, a new layer, "Save Copy of Drawing As Template" (`.dtp`), a catalog file of our own.


## Lines and numbers

| name | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| line-base | line (5,10)-(15,10) |  | png | yes |
| line-fraction | line (5'3.25",10'1.5") to (15'7.75",12'0.125") | line-base | png | yes |
| line-huge | line (0,10) to (10000,10) | line-base | png | yes |
| line-tiny | line 0.25" long at (5,10) | line-base | png | yes |
| line-zero | line of no length at (5,10) | line-base | png | yes |
| line-vertical | line (5,10) to (5,30) | line-base | png | yes |
| line-negative | line drawn (5,10)-(15,10), then dragged left and up by 10 and 3 ft: it stops at the page edge, (0,7)-(10,7) | line-base | png | yes |

## Shapes (drag, snapped to the 6" grid, or typed)

| name | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| rect-base | rectangle left 5, top 10, 10 x 5 |  | png | yes |
| rect-reversed-drag | the same rectangle dragged from bottom right to top left | rect-base | png | yes |
| circle | ellipse Left 5, Top 10, 10 x 10 |  | png | yes |
| ellipse-wide | ellipse Left 5, Top 10, 20 x 2'6" | circle | png | yes |
| arc-drag-down-right | arc dragged (5,10) to (15,15): a quarter of an ellipse |  | png | yes |
| arc-drag-up-right | arc dragged (5,15) to (15,10) | arc-drag-down-right | png | yes |
| arc-drag-down-left | arc dragged (15,10) to (5,15) | arc-drag-down-right | png | yes |
| arc-drag-up-left | arc dragged (15,15) to (5,10) | arc-drag-down-right | png | yes |
| arc-end-bottom | arc in box (20,10)-(30,20) from the top, its other end dragged to the bottom: half circle |  | png | yes |
| arc-end-left | the same with the end dragged to the left: three quarters | arc-end-bottom | png | yes |
| pie-end-left | pie with the same three quarters | arc-end-left | png | yes |
| pie-drag-up-left | pie dragged (15,15) to (5,10) |  | png | yes |
| chord-drag-up-right | chord dragged (5,15) to (15,10) |  | png | yes |
| polyline-5 | polyline (5,10) (10,20) (15,10) (20,20) (25,10), clicked |  | png | yes |
| polygon-5 | polygon (10,10) (20,15) (17,25) (7,25) (4,15), clicked |  | png | yes |
| polygon-star | polygon (15,10) (21,27) (6,16) (24,16) (9,27): edges cross |  | png | yes |
| polygon-star-blue | the same with fill blue: the middle stays unfilled | polygon-star | png | yes |
| bezier-curve | bezier dragged (5,20)-(20,30), then Edit Object: the second control point dragged down, the third up |  | png | yes |

## Line and fill

| name | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| line-red | line colour red | line-base | png | yes |
| line-blue | line colour blue | line-base | png | yes |
| line-width-100 | Line Width typed 100 | line-base | png | yes |
| line-dash | Line Style Dash | line-base | png | yes |
| line-dot | Dot | line-base | png | yes |
| line-dashdot | Dash dot | line-base | png | yes |
| line-dashdotdot | Dash dot dot | line-base | png | yes |
| line-invisible | Invisible: nothing shows | line-base | png | yes |
| rect-fill-yellow | fill yellow | rect-base | png | yes |
| rect-fill-blue | fill blue, solid | rect-base | png | yes |
| rect-fill-transparent | fill blue, style Transparent | rect-fill-blue | png | yes |
| rect-fill-horizontal | fill blue, Horizontal line | rect-fill-blue | png | yes |
| rect-fill-vertical | fill blue, Vertical line | rect-fill-blue | png | yes |
| rect-fill-updiag | fill blue, "Upward diagonal" (the lines on screen run down to the right) | rect-fill-blue | png | yes |
| rect-fill-downdiag | fill blue, "Downward diagonal" (lines run up to the right) | rect-fill-blue | png | yes |
| rect-fill-cross | fill left white, Cross: nothing shows | rect-base | png | yes |
| rect-fill-cross-blue | fill blue, Cross | rect-fill-blue | png | yes |
| rect-fill-diagcross | fill blue, Diagonal cross | rect-fill-blue | png | yes |
| rect-shadow-light | Shadow X 2', Y 2', Shadow Light | rect-base | png | yes |
| rect-shadow-solid | Shadow X 2', Y 2', Shadow Solid (looks like Light on screen) | rect-shadow-light | png | yes |
| rect-shadow-offset-red | Shadow Solid, X 3', Y 1', colour red | rect-shadow-solid | png | yes |

## Text

| name | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| text-base | `Hello 123`, clicked at (5,12), box width 15 ft, Arial, size typed 200 (shows as 197.43), Enclosed Multiline, left, middle |  | png | yes |
| text-size-400 | size typed 400 | text-base | png | yes |
| text-bold | Bold True | text-base | png | yes |
| text-italic | Italic True | text-base | png | yes |
| text-underline | Underline True | text-base | png | yes |
| text-strikethrough | Strikethrough True | text-base | png | yes |
| text-red | text colour red | text-base | png | yes |
| text-align-right | Horizontal Alignment Right | text-base | png | yes |
| text-valign-top | Vertical Alignment Top | text-base | png | yes |
| text-style-standard | Text Style Standard | text-base | png | yes |
| text-style-boxed | Text Style Boxed | text-base | png | yes |
| text-rotation-45 | Rotation typed 45: stored, not drawn turned | text-base | png | yes |
| text-standard-rotated-45 | Text Style Standard, then Rotation typed 45: the field stayed 0 | text-style-standard | png | yes |
| text-rotate-right | Format > Rotate Right: stored as -90, not drawn turned | text-base | png | yes |
| text-two-lines | `First line`, Ctrl+Enter, `Second line` |  | png | yes |
| text-accents | `ærø café 20° ±½ ñ µ` |  | png | yes |
| text-long | `The quick brown fox jumps over the lazy dog. ` six times, size 100, width 25 ft |  | png | yes |

## Dimension lines

| name | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| dim-base | dimension line (5,10)-(20,10), text 15'-0" |  | png | yes |
| dim-vertical | (8,10)-(8,25) |  | png | yes |
| dim-diagonal | (5,10)-(20,30), reads 25'-0" |  | png | yes |
| dim-reversed | drawn right to left, (15,10) to (5,10) |  | png | yes |
| dim-red | Line Color red | dim-base | png | yes |
| dim-open-arrow | Arrow Style Open Arrow | dim-base | png | yes |
| dim-no-arrow | Arrow Style None | dim-base | png | yes |
| dim-arrow-12in | Arrow Width and Length 12" | dim-base | png | yes |

## Turned, flipped, ordered, copied, grouped

| name | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| tri-base | polygon (10,15) (20,15) (10,30) |  | png | yes |
| tri-rotate-right | Format > Rotate Right | tri-base | png | yes |
| tri-rotate-left | Rotate Left | tri-base | png | yes |
| tri-flip-h | Flip Horizontal | tri-base | png | yes |
| tri-flip-v | Flip Vertical | tri-base | png | yes |
| two-rects-base | yellow rectangle (5,10)-(15,15), then blue (10,12.5)-(20,17.5) over it |  | png | yes |
| two-rects-back | blue sent to back | two-rects-base | png | yes |
| line-deleted | lines at y=10 and y=20, the first deleted: it is gone from the file |  | png | yes |
| rect-copy | rect-base, Copy, Paste, the copy moved to Left 20, Top 25 | rect-base | png | yes |
| group-nested | (a square and a circle grouped) grouped again with a line |  | png | yes |
| group-ungrouped | the square and circle grouped, then ungrouped |  | png | yes |
| many-200-lines | 20 groups of 10 vertical lines, 2 ft high: groups at Left 2, 9, 16, 23 and Top 3, 8, 13, 18, 23 (the first at (2,3)) |  | png | yes |

## Layers, sheets, settings

| name | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| layers-two | line (5,10)-(15,10) on (None) and line (5,20)-(15,20) on layer Floor Plan |  | png | yes |
| layer-hidden | Floor Plan: Visible off | layers-two | png | yes |
| layer-locked | Floor Plan: Select off | layers-two | png | yes |
| layer-color-red | the Floor Plan line's Line Color set to Auto, the layer's Line Color red | layers-two | png | yes |
| layer-renamed | Floor Plan renamed "Walls" | layers-two | png | yes |
| sheet-other-grayed | line (5,10)-(15,10) on sheet Default, then second sheet "Upper" made current with rectangle (5,20)-(15,25); Default set to "Visible and grayed" |  | png | yes |
| sheet-other-normal | line (5,10)-(15,10) on sheet Default, then second sheet "Upper" made current with rectangle (5,20)-(15,25); Default set to "Visible and normal" | sheet-other-grayed | png | yes |
| sheet-other-hidden | line (5,10)-(15,10) on sheet Default, then second sheet "Upper" made current with rectangle (5,20)-(15,25); Default set to "Not visible" | sheet-other-grayed | png | yes |
| units-meters | the line, units Meters | line-base | png | yes |
| units-feet-typed-minus | line, units Feet, then StartX typed -10 and StartY -5: taken as 0.83 ft and 0.42 ft (10" and 5") | line-base | png | yes |
| scale-1-96 | the line drawn at 1/4" scale, then Multiplier 96 (the drawn numbers change with it: see the reader) | line-base | png | yes |
| page-landscape | the line, Page Setup Landscape | line-base | png | yes |

## Catalog symbols (the program's own figures)

| name | what is in it | pair of | picture | opened again |
|---|---|---|---|---|
| symbol-twin-bed | Furniture catalog "Twin Bed" pasted, Left 5, Top 10, Width 3'3", Height 6'3" |  | png | yes |
| symbol-twin-bed-twice | two of them, the second at Left 20 | symbol-twin-bed | png | yes |
| symbol-scaled-uneven | Width 10', Height 4' | symbol-twin-bed | png | yes |
| symbol-rotate-right | Rotate Right | symbol-twin-bed | png | yes |
| symbol-flip-h | Flip Horizontal | symbol-twin-bed | png | yes |
| symbol-flip-v | Flip Vertical (the bed looks the same) | symbol-twin-bed | png | yes |
| symbol-grouped-with-rect | the bed grouped with a rectangle (15,10)-(20,15) | symbol-twin-bed | png | yes |
| symbol-ungrouped | the bed ungrouped into its parts | symbol-twin-bed | png | yes |
| symbol-chair | "Chair", Width 2', Height 2' |  | png | yes |
| symbol-round-table | "Round Table", 4' x 4' (stored as a plain ellipse) |  | png | yes |

## Pictures that come out the same
- `line-base`, `layer-hidden` (the hidden line is gone, leaving the one line), `units-meters`.
- `layers-two`, `layer-locked`, `layer-renamed`: locking and renaming show nothing.
- `rect-base`, `rect-reversed-drag`, `rect-fill-transparent` (blue fill not drawn), `rect-fill-cross` (white hatch).
- `rect-shadow-light`, `rect-shadow-solid`.
- `text-base`, `text-rotation-45`, `text-rotate-right` (the turn is stored but not drawn), `text-style-boxed`; `text-style-standard`, `text-standard-rotated-45`.
- `line-tiny`, `line-zero` (a dot). `line-invisible` is blank.
