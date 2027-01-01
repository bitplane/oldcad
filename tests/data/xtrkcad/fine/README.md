# XTrkCad 1.1.2: one drawing of each kind

XTrkCad 1.1.2 for Windows 3.1, by Dave Bullis (Sillub Technology), unregistered, run under Wine 11. The drawings were made with the mouse on a hidden display. At the starting view of 8:1 one inch is 12 pixels, so the positions given are exact inches; grid snapping was off. Every `.xtc` was saved by the program, then opened again after a restart: the picture is of that. The set adds to the 40-odd files in the folder above.

Each name has the layout (`.xtc`, format VERSION 4), the program's Print to Bitmap at 5 dpi with titles and borders (`prints/`, as PNG, without the bytes 13 that the program puts before each 10), and File > Edit > Export of everything visible (`.xti`). An empty drawing has no export. Coordinates are inches right and up from the lower-left room corner. Bearings are clockwise from north. Unless said otherwise: room 96 × 48, scale N, layer 1, titles as the program starts them ("XTrkCad", "Title line 2").


## Draw tool: lines, arcs, circle, box

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **line-black**<br>xtc xti print | One line (10,10)-(30,20), black (colour 0), width 0. |  | yes |
| **line-red**<br>xtc xti print | Same line in Red, stored 16711680 (0xFF0000). | line-black: colour | yes |
| **line-width1**<br>xtc xti print | Same line, Width 1 typed at 8:1, stored 8. | line-black: width | yes |
| **line-width10**<br>xtc xti print | Same line, Width 10, stored 80. | line-black: width | yes |
| **line-width3-at-zoom-in**<br>xtc xti print | Width 3 typed with the view at 4:1, stored 12 (the shared WIDE has Width 3 at 8:1, stored 24). Line about (24.708333,22.6875)-(37.208333,22.6875). | line-width1: width and view scale | yes |
| **line-zero-length**<br>xtc xti print | A click without a drag: a line whose ends are both (20,20). |  | yes |
| **line-fraction**<br>xtc xti print | Line (10.25,10.75)-(30.5,20.083333). | line-black: position | yes |
| **polyline-open**<br>xtc xti print | Three lines (10,10)-(20,25)-(30,10)-(40,25). Each is its own DRAW object; there is no polyline record. |  | yes |
| **triangle-closed**<br>xtc xti print | Three lines (10,10)-(30,10)-(20,25)-(10,10). Closing adds nothing. | polyline-open | yes |
| **box**<br>xtc xti print | Box (10,10)-(30,22): four separate DRAW objects. |  | yes |
| **circle**<br>xtc xti print | Circle centre (20,20), radius 8: an arc with start 0, sweep 360. |  | yes |
| **arc-quarter**<br>xtc xti print | Arc radius 10, centre (20,20), start bearing 90, sweep 90. |  | yes |
| **arc-across-0deg**<br>xtc xti print | Arc radius 14.142, centre (20,10), start 315, sweep 90: passes through bearing 0. | arc-quarter | yes |
| **arc-270deg**<br>xtc xti print | Arc radius 10, centre (20,20), start 270, sweep 270. It was dragged the other way round from arc-quarter, and is still stored as a clockwise sweep. | arc-quarter | yes |

## Text

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **text-small**<br>xtc xti print | "ABC" at (20,20), size choice Small with base font Tahoma 72: stored 36. |  | yes |
| **text-medium**<br>xtc xti print | Same, Medium: 72. | text-small: size | yes |
| **text-large**<br>xtc xti print | Same, Large: 144. | text-small: size | yes |
| **text-basesize12**<br>xtc xti print | Medium with base font size 12: stored 12. | text-medium: base size | yes |
| **text-font-courier**<br>xtc xti print | Medium with base font Courier New 72. The record is the same as text-medium, so the font is not in the file. The picture after a restart uses the font that was current then. | text-medium: screen font only | yes |
| **text-accents**<br>xtc xti print | Medium, at (10,20): `aàbècüdñeçføgµh±i½j×kälß°`, one byte per character (Windows-1252). |  | yes |
| **text-quotes**<br>xtc xti print | Medium, at (10,20): `Say "stop" now`. Each quote mark is doubled in the file. |  | yes |
| **text-long**<br>xtc xti print | Small, at (2,20): "The quick brown fox jumps over the lazy dog. " three times, 135 characters. Wine crashed once just after this was saved; the file reopens. |  | yes |
| **text-empty**<br>xtc print | Text tool, position clicked, Enter with nothing typed: no object is saved. |  | yes |

## Notes

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **note-empty-modified**<br>xtc xti print | A note marker at (20,20), editor opened, File > Modify, closed without text. Stored length 0 and no text line (the shared MARKER has length 1 and an empty line). |  | yes |

## Layers (toolbar layer 1 is stored as index 0)

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **layers-1-2-3**<br>xtc xti print | Lines (10,y)-(40,y) with y = 10, 20, 30 on layers 1, 2, 3. Layer 1 current. |  | yes |
| **layers-2-3-hidden**<br>xtc xti print | Same with layers 2 and 3 switched off: mask -7. | layers-1-2-3: visibility | yes |
| **layer-10**<br>xtc xti print | One line (10,10)-(40,10) on layer 10, current layer 10: index 9. |  | yes |
| **track-straight-layer5**<br>xtc xti print | The straight of track-straight on layer 5: index 4. | track-straight: layer | yes |

## Things done to objects

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **ops-base-two-lines**<br>xtc xti print | Lines (10,10)-(30,20) and (10,30)-(30,30). |  | yes |
| **ops-one-deleted**<br>xtc xti print | The first line selected and deleted. It is gone from the file; the other keeps ID 2. | ops-base-two-lines: delete | yes |
| **ops-delete-undone**<br>xtc xti print | Delete, then Undo. | ops-base-two-lines: nothing left over | yes |
| **ops-moved**<br>xtc xti print | First line moved by (5,5). Only the DRAW origin changes, to (5,5). | ops-base-two-lines: move | yes |
| **ops-moved-negative**<br>xtc xti print | First line moved by (-12,-12), so it runs from (-2,-2) to (18,8), partly off the room. | ops-base-two-lines: negative | yes |
| **ops-rotated**<br>xtc xti print | First line turned 270° about (20,10): DRAW origin (29.999973,-10.000013), angle 270, local points unchanged. | ops-base-two-lines: rotate | yes |
| **ops-copy-paste**<br>xtc xti print | First line copied and pasted. The copy is ID 3 with origin (-9.6469,-9.6469). | ops-base-two-lines | yes |
| **ops-moved-to-layer4**<br>xtc xti print | Move To Current Layer with layer 4 current: first line on index 3. | ops-base-two-lines: layer of one object | yes |

## Setup

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **titles-set**<br>xtc xti print | Titles "Signal box plan" and "Second title line"; one N straight (10,10)-(30,10). | track-straight: titles | yes |
| **room-48x24**<br>xtc xti print | Room 48 × 24, same straight. | track-straight: room | yes |
| **track-scale-nn3**<br>xtc xti print | Layout scale Nn3 before drawing: header and the track say Nn3. | track-straight: scale | yes |
| **track-scale-ho**<br>xtc xti print | Layout scale HO before drawing (the shared HO changes the scale after drawing and keeps N track). | track-straight: scale | yes |

## Track

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **track-straight**<br>xtc xti print | Straight (10,10)-(30,10), N. |  | yes |
| **track-curve-left**<br>xtc xti print | Curve from (10,10) heading east to (30,30): centre (10,30), radius 20. |  | yes |
| **track-curve-right**<br>xtc xti print | Curve from (10,30) heading east to (30,10): centre (10,10), radius 20. | track-curve-left: direction | yes |
| **track-curve-across-0deg**<br>xtc xti print | Curve from (10,10) heading north-east to about (30,10): centre (19.987897,0.01213), radius 14.125; passes through bearing 0. |  | yes |
| **track-curve-split**<br>xtc xti print | track-curve-left split at bearing 135: two CURVE records joined at (24.142136,15.857864). | track-curve-left: split | yes |
| **track-join-noease**<br>xtc xti print | Straights (5,10)-(25,10) and (50,25)-(50,45) joined with easements None: one CURVE, radius 18.249916, no JOINT. |  | yes |
| **track-join-sharp**<br>xtc xti print | Same with Sharp: two JOINT records, R 9.75, L 7. | track-join-noease: easement | yes |
| **track-join-broad**<br>xtc xti print | Same with Broad: R 16.5, L 11.75. | track-join-noease: easement | yes |
| **track-scurve-easement**<br>xtc xti print | Curve from (35,20) to (50,35) and curve from (30,17) to (15,2), radius 15 each, joined with Normal easements: a third curve of the other hand and one JOINT with the S-curve flag 1. The link between objects 1 and 3 has ends 0.012 in apart as written by the program. |  | yes |
| **track-turntable-d10**<br>xtc xti print | Turntable, diameter 10 typed (stored radius 5), at (40,24), no tracks. |  | yes |
| **track-turntable-3stalls**<br>xtc xti print | Same with three stalls drawn outwards with Modify, to about (60,24), (40,42) and (28,36): three T links on the turntable. | track-turntable-d10: stalls | yes |

## Turnouts (Peco Code 55 library supplied with the program)

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **turnout-medium-right**<br>xtc xti print | Medium Right SL-E395F, active end at (20,20), angle 0. |  | yes |
| **turnout-medium-left**<br>xtc xti print | Medium Left SL-E396F, same place. | turnout-medium-right: hand | yes |
| **turnout-medium-right-45deg**<br>xtc xti print | Medium Right at (30,20) turned counterclockwise by 45°: stored angle -44.999962. | turnout-medium-right: angle | yes |
| **turnout-wye**<br>xtc xti print | Wye SL-1797 at (20,20). |  | yes |
| **crossing-8deg**<br>xtc xti print | 8° Crossing SL-E74F at (20,20). Degree sign stored as byte B0. |  | yes |
| **turnout-two**<br>xtc xti print | Two Medium Right, at (10,20) and (40,20), not connected: each carries its own geometry. | turnout-medium-right: count | yes |

## Structures (tree library supplied with the program)

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **structure-tree**<br>xtc xti print | 6" Shade Tree at (20,20), angle 0. |  | yes |
| **structure-tree-turned**<br>xtc xti print | Same, angle 270. | structure-tree: angle | yes |
| **structure-two-trees**<br>xtc xti print | Shade tree at (20,20) and a fir tree at (30,20). | structure-tree: count | yes |

## Bigger

| File | Contents | Pair of: what differs | Reopened |
| --- | --- | --- | --- |
| **mixed**<br>xtc xti print | A turnout, two straights and a curve along y = 10, a fir tree, and on layer 2 a blue width-1 box, a red circle and the text "Depot". |  | yes |
| **many-objects**<br>xtc xti print | 320 lines 4 in long: five drawn, then Select All, Copy, Paste and a move, six times over. |  | yes |

## About the files

- The program writes its bitmaps as text, so a byte 13 stands before every byte 10 and some are longer than their header says. Without those, all 62 had the size in their header.
- The pictures of `line-zero-length` and `text-empty` show an empty room, as they should. Text is small at the 8:1 view. The two tree pictures `structure-tree` and `structure-tree-turned` look nearly alike; the angle in the file differs.

## Not here

- **Circle track, Parallel, TableEdge, Tunnel:** greyed out or documented as registered-only in this unregistered copy.
- **Note text and File > Notes:** under Wine the note editor shows no typed characters and saves length 0; File > Notes crashes the program. So there is no note with text and no `NOTE MAIN` record.
- **Dimensions, fills, hatching, ellipses, splines, groups, freehand:** the program has none.
- **Parts List, Print:** the report window fails under Wine and there is no printer. Macro and custom library files are in the folder above.
- **Reader:** `../../notes/tools/xtrkcad.py` reads all of these; `../../notes/tools/check-fine.py` compares them with the numbers above.
