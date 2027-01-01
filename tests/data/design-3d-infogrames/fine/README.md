# Design 3D 1.0: small native files, one thing each

Program: Design 3D 1.0 (Amiga, 1988) by Arnaud Ribadeau Dumas, published by Infogrames. FS-UAE, A1200, Kickstart 3.1.
Disks: Bamiga Sector One part 18 pair (program CRC-32 `839981bd`; says "Cracked by The Chameleon" inside) for everything done in the editor.

## Three kinds of file here

1. **Converter-made** (33 files with a `.asc` beside them, except `wedgecnv`): written by `c/ASC_DESIGN` (© 1989 Gold Disk) on the Bamiga part 34 program disk (CRC-32 `c50f3e92`, editor never started there) from text we typed (make_fine_inputs.py). `NAME.asc` is what `c/DESIGN_ASC` dumps back. All 33 were later **opened in the editor with Project > Load > Object after a restart**.
2. **`ed-` files**: drawn in the editor and saved by it. Native ones, the Part and the VSO were opened again after a restart.
3. **`resaved-` files**: a converter-made file loaded and written again with Save as > Object, where that shows something.

Saving any of the 33 straight after loading it gave the same bytes except that **each object's first-facet number had gone up by 1** (offset 11, and 43 for a second object). The three `resaved-` files show the exceptions and the two-object case.

Pictures are the editor's screen after loading: front (top left), side, top (bottom left), and the fourth pane turned once and rendered with the Solid Model button (so a square is seen from above). Many are zoomed with the Z slider.

## Converter-made: the base `sqbase` (299 bytes)

One object, four points (0,0,0), (20,0,0), (20,20,0), (0,20,0), one facet `1 2 3 4`, links round the ring, colour 1, line pattern 65535, facet state 0, object ranges points 1–4 and facets 1–1, frame 0 20 / 0 20 / 0 0, palette of `../Wedge`. Picture, opened again: white filled square. Each `sq…` file differs only as below; the byte offsets are against `sqbase`.

| File | The one change | Bytes that differ | Seen when opened again |
|---|---|---|---|
| `sqcol2` | all four points colour 2 | 62, 100, 138, 176 | green square |
| `sqcol1pt` | point 1 only colour 2 | 62 | fill green (colour of point 1), outline part green, part white |
| `sqcol15` | all points colour 15 | 62, 100, 138, 176 | orange |
| `sqdashf0` | all line patterns 61680 (`f0f0`) | 64–65 and each 38 bytes on | dashed outline |
| `sqdashaa` | patterns 43690 (`aaaa`) | same places | fine dotted outline |
| `sqdash1` | patterns 1 | same places | scattered dots |
| `sqdash0` | patterns 0 | same places | no outline, fill only |
| `sqdash1p` | point 1 only `f0f0` | 64–65 | two sides dashed |
| `sqetat1` | facet state 1 | 202 | filled, like `sqbase` |
| `sqetat2` | facet state 2 | 202 | **not filled** |
| `sqetat3` | facet state 3 | 202 | **not filled** |
| `sqpalred` | palette entry 1 from 15 15 15 to 15 0 0 | 238, 270 (green and blue of entry 1) | everything drawn in entry 1 is red, the screen gadgets too |
| `sqnoface` | no facet (288 bytes; the facet range is 1–0) | shorter | not filled |
| `sqnolink` | facet but no connections | 12 bytes in the point records | no lines in the three flat views, facet still fills |
| `sqoneway` | point 2 lists only point 3, while point 1 still lists 2 | 104, 107, 109 | full square |
| `sqclose` | facet `1 2 3 4 1` (301 bytes) | longer | as `sqbase` |
| `sqrev` | facet `4 3 2 1` | 43, 45, 47, 49 | as `sqbase` |
| `sq2face` | two triangles `1 2 3` and `1 3 4` (306 bytes) | longer | a diagonal across the fill |
| `sqhalf` | point 3 X = 20.5 (frame follows) | 18, 126 | as `sqbase`, half a unit wider |
| `sqz5` | point 3 Z = 5 (frame follows) | 34, 37, 134, 137 | one corner raised, seen in front and side views |
| `sqframe` | frame typed as −5 25 / −5 25 / −5 5, points unchanged | 10 bytes in 14–37 | as `sqbase` |
| `sqrange0` | object ranges typed 0–4 and 0–1 | 7, 11 | as `sqbase` |

## Converter-made: others

| File | Contents | Seen when opened again |
|---|---|---|
| `one2obj` | Two squares (second at X 40–60) as two objects, ranges 1–4/1–1 and 5–8/2–2. 494 bytes. | two squares, the second cut off by the pane |
| `two1obj` | The same geometry as one object. 462 bytes. | the same |
| `line` | Two linked points (0,0,0), (20,0,0), no facet. | a line |
| `point` | One point at the origin, no link, no facet. | nothing: a lone point is not drawn |
| `hexagon` | One six-point facet, linked round. | hexagon |
| `numbers` | Six unlinked points for the number format: (1, −1, 0.5), (0.25, 0.125, 0.1), (100, −100, 1000), (10000, −10000, 65536), (3.141593, −2.718282, 0.001), (1000000, 0, −1000000). | nothing: unlinked points are not drawn |
| `hub10` | Point 1 linked to ten others, the most the record holds. | a fan of lines, cut off by the pane |
| `hub11` | **Out of range on purpose.** Eleven links typed: the file says 11 at point-record offset 16 but holds only ten slots, and the dump shows 0 for the eleventh. `read_design3d.py` rejects it. | the same fan |
| `xpal255` | **Out of the 0–15 range on purpose.** Palette entry 1 typed as 255 16 4660; stored as `00ff`, `0010`, `1234`. | screen in pink-red, palette entry 1 |
| `wedgecnv` | `../Wedge.asc` converted. 415 bytes; differs from `../Wedge` (saved by the editor) only at byte 11: first facet 1 here, 2 there. | the wedge |

## Editor-made

| File | Contents | Pair of | Opened again |
|---|---|---|---|
| `ed-empty` | Project > New, then saved. 136 bytes: one all-zero object record and the palette. |  | nothing |
| `ed-rect` | Rectangle tool, grid on (5 units): (0,0) to (20,20) in the top view, height Z=5 picked in the front view. Points (0,0,5), (20,0,5), (20,20,5), (0,20,5), facet `1 2 3 4`, colour 1, pattern 65535, object ranges points 1–4, facets 0–1. | base of the `ed-rect…` files | white square |
| `ed-rect-green` | the same with the green swatch picked first: colour 2 | `ed-rect`: colour bytes | green square |
| `ed-rect-dashed` | the same with a dashed line pattern picked in the left strip: pattern 52428 (`cccc`) | `ed-rect`: pattern words | dashed outline |
| `ed-two-rects` | `ed-rect`, then a second rectangle (30,0)–(40,10) without New. **One** object, 8 points, 2 facets, facets 0–2. | `ed-rect` | two squares |
| `ed-text-AL` | Text tool, `AL`, box dragged in the front view. **Two objects, one per letter**: points 1–28 / facets 0–16 and 29–40 / 17–24. Depth 3 along Y. |  | the letters |
| `ed-edge-from-polygon` | Polygon tool, clicks at (0,0), (30,0), (30,20), (0,0), then Z=5. The screen showed a triangle, but **what was saved is an edge**: 2 points (0,0,5), (30,0,5), one facet `1 2 1`. The steps for a true polygon were not found. |  | one line |
| `ed-collapsed-from-ellipse` | Ellipse tool. The preview showed an ellipse, but **what was saved has radius 0**: 24 points (the Points / Circle setting) all at (20,10,5), one facet of 24. The steps for a true ellipse were not found. |  | a dot |
| `ed-rect.part` | `ed-rect` written with Save as > Part: ranges points 0–4, facets 1–1 | `ed-rect`: two range bytes, offsets 7 and 11 | opened with Load > Part: white square |
| `ed-rect.vso` | `ed-rect` with Save as > VSO: `3DG1`, 4 points, 2 faces (both windings), colour 1 | `ed-rect` | opened with Load > VSO: square; the screen takes the VSO import colours |
| `ed-rect.iff` | `ed-rect` screen with Save as > Screen: ILBM 640×256, 4 planes, grid on | `ed-rect` | not opened in the editor (it has no picture load); picture is the decoded file |
| `ed-rect-wire` | `ed-rect` with Save as > Wire drawing (32086), 4 paths | `ed-rect` | no load for 32086; picture is drawn from its vectors |
| `ed-rect-solid` | `ed-rect`, perspective turned, Save as > Solid drawing: 2 paths | `ed-rect-wire` | no load for 32086; picture is drawn from its vectors |

## Written again by the editor

| File | From | What changed |
|---|---|---|
| `resaved-one2obj` | `one2obj` | first facet of both objects +1 (offsets 11 and 43) |
| `resaved-sqrange0` | `sqrange0` (ranges typed 0–4 / 0–1) | first point 0 → 1, first facet 0 → 1 |
| `resaved-hub10` | `hub10` | besides offset 11, the **tenth link slot** of point 1 came back as 1 instead of 11 (count still 10). `hub11` did the same. |

The pictures of the `resaved-` files are those of the files they came from.

## Not here, and why

- A true ellipse, polygon, arc, spin, clone or curve: the gestures were not worked out (arc drew nothing; spin, clone and curve were not tried).
- Units, scale, lamps, palette editing and Joining through the menus: not made. One try at System = Inch left the Parameters panel blank and the editor unresponsive until a restart.
- Moved, turned or deleted objects; animation files beyond those in `../`; plot and printer output.
- `sqetat1`–`3` vary the facet state only through the converter; the menu that sets it was not used.
