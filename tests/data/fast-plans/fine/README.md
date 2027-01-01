# Fast Plans 6.1 demo: one thing per drawing (31 December 2026 and 1 January 2027)

Fast Plans 6.1 demonstration version, Black Mountain Software, 1999-2000. Made by us in the program under Wine, driven by
script (`../../notes/how-to.md`). 79 drawings and one library file. `.DB0` is the only format the demo writes (BMP
export and rotate/mirror of a whole drawing are refused). Coordinates: mm, origin at the plan's centre, y up.
Every `.DB0` was opened again after a fresh start of the program, with the title bar checked; the picture is that.
The three with no objects open as `[name.LYT]` (layout view). They are additional to the set in `../`.

## Lines

New metric drawing, Tools > Line, typed length. Start point is where the pointer stood, not typed.

| file | contents | pair of | picture | reopened |
|---|---|---|---|---|
| empty | nothing (4 floor settings only) |  | pictures/empty.png | yes |
| line-right | line 10000 typed to the right, black, thin, solid | empty | pictures/line-right.png | yes |
| line-left | line 10000 typed left (start point differs too) | line-right | pictures/line-left.png | yes |
| line-up | line 10000 typed up (start point differs too) | line-right | pictures/line-up.png | yes |
| line-down | line 10000 typed down (start point differs too) | line-right | pictures/line-down.png | yes |
| line-right-twice | two lines of 10000, one under the other | line-right | pictures/line-right-twice.png | yes |
| line-red | colour red | line-right | pictures/line-red.png | yes |
| line-blue | colour blue | line-right | pictures/line-blue.png | yes |
| line-thick | solid thick: weight 2. Looks the same on screen | line-right | pictures/line-thick.png | yes |
| line-dashed | style dashed | line-right | pictures/line-dashed.png | yes |
| line-dotted | style dotted | line-right | pictures/line-dotted.png | yes |
| line-dotdash | style dot dash | line-right | pictures/line-dotdash.png | yes |
| line-erased | line drawn, then Edit > Erase: same bytes as empty | line-right | pictures/line-erased.png | yes |
| line-undone | line drawn, then Undo: same bytes as empty | line-right | pictures/line-undone.png | yes |
| line-moved | line moved straight down with Edit > Move (new y -1700, was 2050) | line-right | pictures/line-moved.png | yes |
| line-rotated-90 | Edit > Rotate 90 deg clockwise about the left end (stored 9999 long; same picture as line-down) | line-right | pictures/line-rotated-90.png | yes |
| line-rotated-30 | rotated 30 deg clockwise about the left end: 8660 across, 5000 down | line-right | pictures/line-rotated-30.png | yes |
| line-copy-paste | line and a pasted copy of it | line-right | pictures/line-copy-paste.png | yes |
| line-text-above | Tools > Line + Text, line 10000, SAMPLE above | line-right | pictures/line-text-above.png | yes |
| line-text-below | same, SAMPLE below | line-text-above | pictures/line-text-below.png | yes |
| multiline-3 | Draw Multilines, 3 lines of 10000 |  | pictures/multiline-3.png | yes |
| multiline-50 | Draw Multilines, 50 lines | multiline-3 | pictures/multiline-50.png | yes |
| multiline-typed-200 | 200 typed as the number of lines: the program drew 2 | multiline-3 | pictures/multiline-typed-200.png | yes |
| lines-grid-198 | 99 horizontal and 99 vertical lines (198 objects) | multiline-50 | pictures/lines-grid-198.png | yes |
| feet-line-12ft-6half | feet and inches drawing, line typed 12 ft 6 in 1/2: stored 3612 (1/24 inch); header field 5 = 0 | line-right | pictures/feet-line-12ft-6half.png | yes |

## Shapes

| file | contents | pair of | picture | reopened |
|---|---|---|---|---|
| circle | circle, radius 5000 |  | pictures/circle.png | yes |
| ellipse | ellipse dragged with the mouse (size not typed: 7510 x 3750) | circle | pictures/ellipse.png | yes |
| arc-up | arc, ends level, height 2000 |  | pictures/arc-up.png | yes |
| arc-down | height -2000 | arc-up | pictures/arc-down.png | yes |
| arc-right | ends upright, height 2000 |  | pictures/arc-right.png | yes |
| arc-left | height -2000 | arc-right | pictures/arc-left.png | yes |
| rectangle | 10000 x 6000 |  | pictures/rectangle.png | yes |
| rectangle-red | colour red | rectangle | pictures/rectangle-red.png | yes |
| rectangle-thick | thick: weight 2; looks the same on screen | rectangle | pictures/rectangle-thick.png | yes |
| rectangle-dashed | dashed chosen first: the program ignores it, same bytes as rectangle | rectangle | pictures/rectangle-dashed.png | yes |
| roundrect-r1000 | 10000 x 6000, corner radius 1000 | rectangle | pictures/roundrect-r1000.png | yes |
| roundrect-r2000 | radius 2000 | roundrect-r1000 | pictures/roundrect-r2000.png | yes |

## Text

Tools > Text, Arial bold 12 pt unless said. Type 4 = centred on the click, type 24 = starting at it.

| file | contents | pair of | picture | reopened |
|---|---|---|---|---|
| text | SAMPLE, centred, horizontal |  | pictures/text.png | yes |
| text-left-end | SAMPLE to the right of the cursor (type 24) | text | pictures/text-left-end.png | yes |
| text-vertical | vertical (angle 2700) | text | pictures/text-vertical.png | yes |
| text-vertical-left | vertical, to the right of the cursor | text-vertical | pictures/text-vertical-left.png | yes |
| text-red | red | text | pictures/text-red.png | yes |
| text-24pt | 24 pt | text | pictures/text-24pt.png | yes |
| text-regular | weight 400 | text | pictures/text-regular.png | yes |
| text-italic | italic chosen: not saved, same bytes as text-regular | text-regular | pictures/text-italic.png | yes |
| text-courier | Courier bold | text | pictures/text-courier.png | yes |
| text-changed | SAMPLE, then Edit > Change text to CHANGED | text | pictures/text-changed.png | yes |
| text-empty | Enter on an empty box: the program writes the word text | text | pictures/text-empty.png | yes |
| text-accents | `café ångström ß £ ½ ±` (cp1252) | text | pictures/text-accents.png | yes |
| text-spaces | `  two  spaces 1 2 ` with the leading, double and trailing spaces | text-left-end | pictures/text-spaces.png | yes |
| text-two-lines | `first line`, `second line`: two records | text-left-end | pictures/text-two-lines.png | yes |
| text-79 | 79 characters: abcdefghij1234567890 repeated | text-left-end | pictures/text-79.png | yes |
| text-80 | 80 characters (the box's limit; record and screen damaged, see below) | text-79 | pictures/text-80.png | yes |
| text-long | 84 characters typed, cut to 80: same bytes as text-80 | text-80 | pictures/text-long.png | yes |

## Dimensions

Other > Manual Dimension on an empty drawing.

| file | contents | pair of | picture | reopened |
|---|---|---|---|---|
| dim-horizontal | two points 200 pixels apart, program's own number 5005 |  | pictures/dim-horizontal.png | yes |
| dim-vertical | upright, 5000 | dim-horizontal | pictures/dim-vertical.png | yes |
| dim-typed | number overtyped in the Measurement box: 4321 | dim-horizontal | pictures/dim-typed.png | yes |

## Walls

Closed plans are 8000 x 5000 outside, solid brick 230, secondary lines below, unless said. `base-8x5` in `../` is the base.

| file | contents | pair of | picture | reopened |
|---|---|---|---|---|
| base-veneer240 | brick veneer 240 (4 lines, gaps 110 55 75) | ../base-8x5 | pictures/base-veneer240.png | yes |
| base-cavity275 | cavity brick 275 (4 lines, gaps 110 55 110) | base-veneer240 | pictures/base-cavity275.png | yes |
| base-walls100 | 100 walling | ../base-8x5 | pictures/base-walls100.png | yes |
| wall-one-below | one external wall, 6000 typed to the right, secondary line below |  | pictures/wall-one-below.png | yes |
| wall-one-above | secondary line ABOVE: stored right to left, direction 2700 | wall-one-below | pictures/wall-one-above.png | yes |
| walls-secondary-above-four | ABOVE, typed Right 8000, Up 5000, Left 8000, Down 5000: does not close, the second wall starts at the first wall's typed start | wall-one-above | pictures/walls-secondary-above-four.png | yes |
| wall-angled | 6000 to the right, then an angled wall (key a): 5711 long, direction 1511 | wall-one-below | pictures/wall-angled.png | yes |
| intwall-110 | internal wall 110, 2000 down from the top wall | ../base-8x5 | pictures/intwall-110.png | yes |
| intwall-75 | width 75 | intwall-110 | pictures/intwall-75.png | yes |
| intwall-corner | the same, carried on 1500 to the right: two internal walls meeting | intwall-110 | pictures/intwall-corner.png | yes |
| window-bottom-1728 | window 1728 x 1152 in the bottom wall, sizes and cill shown | ../base-8x5 | pictures/window-bottom-1728.png | yes |
| window-bottom-900x600 | 900 x 600 | window-bottom-1728 | pictures/window-bottom-900x600.png | yes |
| window-bottom-no-sizes | 1728 x 1152 with show sizes off | window-bottom-1728 | pictures/window-bottom-no-sizes.png | yes |
| door-and-window | `../door-sliding` plus a window in the bottom wall (no size label) | ../door-sliding | pictures/door-and-window.png | yes |
| room-named | New Room (fixed) `bed`, 3000 x 2500, both sizes | ../base-8x5 | pictures/room-named.png | yes |
| room-named-no-sizes | show NO sizes | room-named | pictures/room-named-no-sizes.png | yes |
| three-floors | `../two-floors` plus a second floor, same outline, custom wall 270 | ../two-floors | pictures/three-floors.png | yes |

## Library symbol

Our own symbol, `test block`: a 2000 x 1000 rectangle with a circle of radius 400. Placing copies its records in.

| file | contents | pair of | picture | reopened |
|---|---|---|---|---|
| symbol-source | the drawing it was taken from: rectangle 2000 x 1000 and circle |  | pictures/symbol-source.png | yes |
| test block.MSM | the library file written by Libraries > ADD (Miscellaneous) | symbol-source | none (a library, shown by symbol-once) | placed from it |
| symbol-once | placed once |  | pictures/symbol-once.png | yes |
| symbol-twice | placed twice | symbol-once | pictures/symbol-twice.png | yes |
| symbol-rotated-90 | turned 90 deg while placing (1 mm rounding) | symbol-once | pictures/symbol-rotated-90.png | yes |

## Together

| file | contents | pair of | picture | reopened |
|---|---|---|---|---|
| everything | window, sliding door, fixed room, symbol, circle r 500, red line 1500, text TEST HOUSE, a dimension (4005) | door-and-window | pictures/everything.png | yes |

## Seen in these files

- Text of 80 characters: the font field reads `Q`, a `Q` is appended and the screen shows the text with its start gone.
- Italic, and dashed on a rectangle, are not saved. Thick lines look thin on screen.
- Pictures that are the same: empty / line-erased / line-undone; rectangle / -dashed / -thick; text-regular / -italic;
  text-80 / text-long; line-right / line-thick; line-down / line-rotated-90.

## Not here, and why

- Doors of each type, opening, stairs, design rooms, split and changed walls, expand: in `../`.
- No layers, fills, hatching, splines, polylines, groups or 3D in the program. No justification or text angle other than
  horizontal and vertical. No front and back order.
- Rectangles (and rounded ones) turn only in 90 degree steps ("RECT and RNDRECT objects only rotate in 90, 180 and 270
  degree increments"), so no symbol at 30 degrees; no scaled or mirrored symbol (no command; mirror is refused).
- Not made: site plan (refused), closed internal wall end (the + key had no effect from script), a second wall that does
  not start from the first's end, background and room colours, Datum and Find Centre (they write no object that we know of).
- The demo allows 6 external walls, 6 windows and outside doors, and 4 rooms.
