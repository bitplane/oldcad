# CAD 64 test drawings

Our own drawings, made in CAD 64 (publishers Orpheus Ltd and Aackosoft International; no author is known) on a C64 in VICE. Coordinates are X, Y of a corner and Z, the depth of its slice. CAD 64 writes two formats, `.fig` (figures) and `.scr` (screen).

The `*-reopened.png` pictures show the file loaded back into the program after a restart. For a `.fig` that means: load, then VIEW FIGURE at the starting view (LAT 45, LONG 60, DIST 1500, MAG 750).

## One-change pairs: each differs from `pair-base.fig` in one thing

| file | contents | picture |
|---|---|---|
| pair-base.fig | 1 figure, 2 slices, 3 sides: (142,85) (201,99) (63,99); Z 0 and 35 | pair-base-reopened.png |
| pair-high.fig | as base, second slice at Z 47 | pair-high-reopened.png |
| pair-move.fig | as base, third corner at (63,96) | pair-move-reopened.png |
| pair-sie4.fig | as base with 4 sides: a fourth corner at (63,94) | pair-sie4-reopened.png |

These four were saved without being viewed first, so the stored screen points equal X, Y.

## Other drawings

| file | contents | picture |
|---|---|---|
| prism.fig | 1 figure, 2 slices, 3 sides: (142,85) (207,101) (69,101); Z 0 and 35; stored screen points are the starting view | prism-reopened.png |
| prism.scr | the screen with that view and the SAVE/LOAD panel, file name I2 | prism-scr-reopened.png; prism-scr-decoded.png is the same file decoded by our reader |
| outline.scr | a closed six-sided outline and the SAVE/LOAD panel, file name ES1 | outline-scr-reopened.png |
| outline-one-slice.fig | the same outline as a figure without a second slice: (142,85) (206,98) (52,98) (52,5) (118,9) (128,77) | outline-one-slice-reopened.png: scattered lines, because CAD 64 cannot view one slice |

## Disk images

| image | holds |
|---|---|
| pairs.d64 | `BASE@@@@.FIG`, `HIGH@@@@.FIG`, `MOVE@@@@.FIG`, `SIE4@@@@.FIG`: the four pair files |
| prism.d64 | `I2@@@@@@.FIG`, `I2@@@@@@.SCR`: prism.fig and prism.scr |
| outline.d64 | `AB@@@@@@.FIG`, `ES1@@@@@.SCR`: outline-one-slice.fig and outline.scr |

Every loose file is byte for byte the file on its image.

## The film's wedding cake
- `bake.fig`: one figure, 12 sides, 6 slices, three tiers. Z of the slices 0, 24, 24, 48, 48, 72. Bottom ring x 87..152, y 64..131; middle
  x 96..143, y 74..122; top x 103..136, y 82..116. Picture after loading it in a freshly started CAD 64 and viewing it (default view, so
  hidden lines shown): `bake-reopened.png`.
- `bake.scr`: the screen, with the cake view and the SAVE menu panel as they stood, saved in that freshly started session; loaded back: `bake-scr-reopened.png`.
