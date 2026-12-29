# BeckerCAD ST ranges, symbols, macros and font

Created in Abacus US-1.29 using a private writable floppy. The native drawing images are from File → Open after a full Hatari restart. The geometry is original and uses the factory layer 1, scale 1:1 and solid 0.35 mm pen.

| File | Contents | Reopened view |
|---|---|---|
| WBASE.CAD | Three ungrouped lines joining (45,65) → (85,45) → (105,75) → (45,65) mm, made by running the macro. | Drawing |
| WGROUP.CAD | Same geometry after Work → Group selected all three lines. The two CAD files differ only in the three stored group IDs. | Drawing |
| WPLACE.CAD | WGROUP plus WTRI loaded from disk and placed once. The second triangle joins (184.715,128.160) → (224.715,108.160) → (244.715,138.160) → (184.715,128.160) mm. | Drawing |
| WTRI.SYM | The three lines exported from the ungrouped range. It anchors at the bounding-box upper left when placed at 1:1. | Symbol placement |
| WGTRI.SYM | Same selection exported after grouping. Its bytes are identical to WTRI.SYM, so the group IDs did not transfer to this symbol. | Symbol placement |
| WTRI.MAC | ASCII CRLF macro authored in the built-in PS Interpreter. One `moveto` and three `lineto` commands draw the three triangle sides in WBASE. | Macro editor, result |
| WTRI.PRT | ASCII CRLF parts list saved after placing WTRI once. Its single row is `WTRI.SYM 1`. | Text reopened |
| WGLYPH.FNT | From the empty VF_EDIT set, an A drawn and assigned with two slopes and a slightly sloping crossbar. The remaining ordinary glyph slots are blank. | Font editor |

See working notes for the font byte layout and exact UI operations.
