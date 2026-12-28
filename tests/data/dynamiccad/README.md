# Original test drawings

Each drawing was made in DynamicCAD Rev 2.10. Its `.drw` holds geometry and its `.dbm` holds drawing settings. Its `.pic` is the IFF canvas output made after reopening the saved drawing. Coordinates below are columns and rows in major grid divisions, with rows increasing downward. They are the saved snapped positions.

| Base name | Saved contents |
| --- | --- |
| `empty` | No geometry. Five row/level pairs followed by a section terminator. |
| `line` | One solid line from (10, 10) to (17.5, 13), level 1. Also has a `C9` record. |
| `linemove` | Same start and level, with the end column changed to 20. Its file omits the `C9` record. |
| `steps` | Nine level 1 horizontal lines ending at column 15.5. Start column and row pairs are (10, 10), (10.5, 11.5), (10.5, 13), (10.5, 14.5), (10.5, 15.5), (11, 17), (11, 18.5), (11, 19.5), and (11.5, 21). |
| `quarter` | Four level 1 horizontal lines with every-grid snap. Starting points are (10.25, 10.25), (10.5, 11.5), (10.75, 13.75), and (11, 14). Each ends at column 16 on its starting row. |
| `styles` | Level 1 four-unit dashed line from (10, 10.5) to (21, 10.5) and solid line from (10, 14.5) to (21, 14.5). Level 2 red label at (21, 14.5) reads `TAB`. Level 2 arc has start/radius point (29, 11.5), direction point (26.5, 14), and center (27, 11). |
| `bracket` | Six level 1 edges through (8.5, 9.5), (21, 9.5), (21, 13.5), (16, 13.5), (16, 18), (8.5, 18) and back to (8.5, 9.5). One circle has coincident arc points (8.5, 9.5) and center (12, 11.5). The circle overlaps the outline. |

The DRW/DBM pairs were reopened after cold boot. Each PIC is the 640 × 400 view captured from the reopened pair and was decoded as an IFF ILBM image. The `styles.pic` view shows level 2 as saved. Switching to level 1 and repainting showed both lines. Native files contain text records and settings only. The IFF chunk lists have a bitmap header, palette, bitmap planes and display mode. The pairs and PICs were collected without FS-UAE sidecars.

## Additional drawings

Each pair below was made and reopened in DynamicCAD Rev 2.10. Its PIC was exported from the reopened view using **Plot → Save Screen**. Coordinates use the same major grid divisions as the first table. Level 1 is used unless otherwise stated.

| Base name | Saved contents | Reopened picture |
| --- | --- | --- |
| `dims` | One horizontal measured line from (8, 12.5) to (22.5, 12.5). The computed dimension is `3.625` at (15.25, 8.5). Two extension lines, two interrupted dimension strokes and the opposing arrow symbols `DB` and `ZB` are separate records. | dims.pic |
| `hatch` | Three outline edges from (9, 8.5) through (23, 8.5) and (23, 17.5) to (9, 17.5), and a diagonal from (22.5, 8.5) to (9, 17.5). Inside the selected rectangle are 88 hatch strokes of weight `M`, produced with both directions and every-second-grid spacing. | hatch.pic |
| `pseudos` | `OUTLET` at (10.5, 12) and `RECPT1` at (18, 12) from `ARCH1.LIB`, one built-in `EG` mark at (20.5, 17), and the label `OUTLETS` at (10, 16.5). The two library definitions are embedded. | pseudos.pic |
| `custom` | Source triangle through (8.5, 9), (16, 9) and (8.5, 16), with an `EG` mark at (10.5, 11.5). The group became a new pseudo named `TRITAG`, placed at (22.5, 11.5) and repeated at (21, 18). The native definition includes coordinates in the 655xx range. | custom.pic |
| `isoplane` | Three two-segment right angles. The blue one is (8, 10.5) → (13.5, 10.5) → (13.5, 14) on level 2005. The brown one is (16, 17) → (21, 17) → (21, 20) on level 1007. The ochre one is (14.5, 4.5) → (19, 4.5) → (19, 7.5) on level 3008. The DBM enables isometric presentation and clears the display and search lists. | isoplane.pic |
| `drafting` | Horizontal-first and vertical-first doglegs, a line with a 45-degree transition and a line ending in a quarter circle. The horizontal label `CENTER` is centered and `VERTICAL` uses the vertical center anchor. The DRW also retains four zero-length segments from entry. | drafting.pic |
| `roundings` | A horizontal construction with a quarter arc at each end, residual vertical line and arc records to its left, and a two-unit dashed line (opcode `E`) from (7, 21) to (15, 21). | roundings.pic |
| `uform` | Output from the `U` compound tool. On the right are two straight records meeting at (24, 14) and two quarter arcs. On the left there are two more straight records and two arcs from the initial points. | uform.pic |
| `circuit` | Two `RES1` pseudos anchored at (10.5, 12.5) and (20.5, 12.5), with pins 1 and 2, references `R1` and `R2`, and values `1K` and `2K`. A single wire from (14.5, 12.5) stops at (19, 12.5), visibly short of the second resistor. | circuit.pic |
| `series` | The same two components and labels. The right end of the single wire advances to (19.5, 12.5) to meet the second resistor. | series.pic |

circuit.net and series.net are native outputs from **File → Net → Net List for Auto** for the two circuit drawings. Each contains one NUL byte and no net records. These capture the result of extraction in this release, including the gap-closed case. Its bundled `.net` files can contain actual text signal and pin records.

All PICs are IFF ILBM bitmaps. The files here contain geometry, settings, program-supplied symbols and the test labels. Emulator metadata and the supplied sample drawings are excluded.
