# Thinking2D 3.0 test drawings, second set

Made in Thinking2D 3.0 (by Mayank Malik) under Wine and saved in its only drawing format, `.2d`.
The program was then closed and started again, each file was opened, **Last Step** was clicked
and the picture in `pictures/` (same name, `.png`) was taken. All 27 opened.

Coordinates are in High Metric units (0.01 mm) as typed, with Y counted **down** the sheet.
The files store Y negated. Unless said otherwise: black, solid pen, width 1, snapped to the grid.

## Polygon (`CPolygon`)

Made with the unlabelled button at the right end of the lower toolbar (no tooltip, no menu entry):
drag a base line, then click a third point. Replay draws only the base line.

| File | Contents |
| --- | --- |
| `polygon.2d` | Base (2500, 7500)–(7500, 7500), third point (5000, 3750). |
| `polyoff.2d` | Same base, third point (8750, 3750). |
| `polywide.2d` | As `polygon.2d`, width 4. |
| `polydash.2d` | As `polygon.2d`, Dash pen. |

## Arc-type fills (`CPieFill`)

| File | Contents |
| --- | --- |
| `fchord.2d` | Filled Chord toolbar button. Box (2500, 2500)–(7500, 5000), first pick click (9000, 3750), second pick drag (8750, 3750) to (5000, 1750). |
| `fpie.2d` | The same input with Filled Pie. Byte-identical to `fchord.2d`. |
| `rfchord.2d` | The same input, Filled Chord with Radial Tool on: the first drag is centre to rim. |

## Measured lines (`CMeasure`)

| File | Contents |
| --- | --- |
| `meas-h.2d` | (2500, 2500)–(7500, 2500), proposed label accepted: `5000 ` (one trailing space). |
| `meas-v.2d` | (2500, 2500)–(2500, 7500), label `5000 `. |
| `meas-d.2d` | (2500, 2500)–(5500, 6500), label `5000 `. |
| `meas-lbl.2d` | As `meas-h.2d`, label typed as `WIDTH 50` (no trailing space is stored). |

## Threads (`CTrigon`)

All drag from (2500, 2500) to (7500, 3750).

| File | Thread Distance value | Flip to Vertical Axis |
| --- | --- | --- |
| `thr-a.2d` | 10 (default) | off |
| `thr-b.2d` | 13 | off |
| `thr-c.2d` | 20 | off |
| `thr-flip.2d` | 10 | on |

## Text (`CText`), placed at (2500, 2500)

| File | Contents |
| --- | --- |
| `text-abc.2d` | `ABC` |
| `text-abd.2d` | `ABD` |
| `text-8bit.2d` | `AØ25 ±1° é µBC` in Windows-1252. (The dialog still held `ABC`, and the new text went in after the `A`.) |
| `text-long.2d` | 300 characters (`ABCDEFGHIJ` 30 times) typed. 23 bytes stored: the first 20 characters, then `BC 14 45`. |

After the restart `text-abc` and `text-abd` draw very large and run off the sheet, while
`text-8bit` and `text-long` draw small. No font or size is in any of the files.

## Colour, fill, history, centre marks

| File | Contents |
| --- | --- |
| `col-blk.2d` | Line (2500, 2500)–(7500, 2500), RGB (0, 0, 0). |
| `col-org.2d` | Same line, RGB (255, 128, 64). |
| `flood-a.2d` | Outline rectangle (2500, 2500)–(7500, 5000), Fill Brush click at (5000, 3750), Solid Fill. |
| `flood-b.2d` | Same, Diagonal Cross. The brush fill does not show on screen under Wine. |
| `two.2d` | Two lines from x = 2500 to 7500, at y = 2500 and y = 5000. |
| `back.2d` | As `two.2d`, then **Go Back** once (one line on screen) before saving. Byte-identical to `two.2d`. |
| `cen-on.2d` | Rectangle (2500, 2500)–(7500, 5000), View → Centre ticked. |
| `cen-off2.2d` | The same with Centre unticked. Byte-identical to `cen-on.2d`. The replay after restart shows the centre cross for both. |
