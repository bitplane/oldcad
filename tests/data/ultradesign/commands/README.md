# Original test drawings

Run each `.uucm` in UltraDesign and save from the drawing screen. See the setup notes for command-file loading. All coordinates below are in millimetres.

| Command file | Contents |
| --- | --- |
| `empty.uucm` | No drawing objects |
| `line-a.uucm` | One line from (35, 28) to (105, 28) |
| `line-b.uucm` | The same line with end Y changed to 42 |
| `edit-base.uucm` | Two L shapes on the `Profile` layer and `GAGE` lettering on `Notes`. The arc and clip captures were made from this drawing. |
| `bracket.uucm` | Stepped outline with corners (24, 22), (155, 22), (155, 53), (94, 53), (94, 112), (24, 112). Cutouts from (36, 36) to (52, 59) and (64, 69) to (80, 98). The label `TAB` is at (34, 78) on layer `Marking` and pen `Mark`. |

The native captures also contain a mouse-drawn corner from (50, 60) to (149, 60) to (200, 164), and a mixed drawing with a line chain, an ellipse and the word `Panel`. To reproduce the mixed drawing, enter `line 35,28 105,28 115,72` and `text 165,120 "Panel"`. Render an ellipse at (263, 154) with radii 37 and 10.

`hatch-tile.uucm` makes one child group named `Tile`. It puts the parallelogram (30, 40), (45, 40), (49, 52), (34, 52) on `Boundary` and two strokes on `Hatch`, from (33, 43) to (44, 49) and from (39, 43) to (45, 46). The same native geometry was saved as a UVW and a ULB. CADVerter uses the UVW to write `hatch-tile.uhat`.

The witness version extends the tile with a dimension whose label reads `15.13`. The solid version fills the tile boundary. See the format notes for the native records.
