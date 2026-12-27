# UltraDesign 1.0 fixtures

UltraDesign V1.0(44)-F wrote the native drawings and library. CADVerter
V1.0(44) wrote the exports. The native files are the original saves.
Coordinates are in millimetres.

The filmed seed metering slide has its own
native save, exchange and plot files, and reopened pictures.

| Stem | Files | Contents |
| --- | --- | --- |
| empty | UVW, DXF | Empty drawing. |
| line-a | UVW, DXF | Line from (35, 28) to (105, 28). |
| line-b | UVW, DXF | Line from (35, 28) to (105, 42). |
| corner | UVW, DXF | Line chain through (50, 60), (149, 60) and (200, 164). |
| mixed | UVW, DXF | Line chain through (35, 28), (105, 28) and (115, 72), text `Panel` at (165, 120), and an ellipse centred at (263, 154) with radii 37 and 10. The DXF uses a scaled block for the ellipse. |
| bracket | UVW, DXF, PIC | Stepped outline through (24, 22), (155, 22), (155, 53), (94, 53), (94, 112) and (24, 112), closed. Rectangular cutouts span (36, 36) to (52, 59) and (64, 69) to (80, 98). Text `TAB` is at (34, 78) on layer `Marking` and pen `Mark`. The PIC is a 640 × 512 ILBM image. |
| hatch-tile | UVW, DXF, ULB, UHAT | One group, `Tile`, with a parallelogram through (30, 40), (45, 40), (49, 52) and (34, 52) on layer `Boundary`. Layer `Hatch` has strokes (33, 43) to (44, 49) and (39, 43) to (45, 46). ULB stores the same geometry as a library. UHAT stores one repeating pattern. |
| witness | UVW, DXF | Hatch tile with two additional witness lines, from approximately (29.868, 41.009) to (24.136, −1.982) and (44.868, 39.009) to (39.136, −3.982). The label `15.13` is at approximately (31.900, −3.500). |
| solid | UVW, DXF | The witness drawing with a solid fill of the tile boundary. |
| patterned | UVW, DXF | The stepped bracket with the `Tile` hatch pattern. Keep `hatch-tile.uhat` in the hatch drawer to reopen the pattern. |

CADVerter omits the native fills. `patterned.dxf` matches `bracket.dxf`
byte for byte. `solid.dxf` matches `witness.dxf`. The matching DXFs
share their comparison image. CADVerter reopens the DXF geometry, and
imported lettering can look different. The PNGs with `.dxf` in their
names are converter views. The other PNGs are native drawing views.
The command files reproduce six input drawings.

## Leftover bytes in native files

The attribute writer leaves bytes after the first NUL in fixed-width
name fields. For example, the printable fragments below are at
zero-based file offsets in this set. They are scraps of layer, pen,
style and chunk names. Font names in their own fields are references.

| Files | Example offsets and fragments |
| --- | --- |
| line-a, line-b, mixed | `0x266` LYER, `0x2d6` Defa |
| empty, corner | `0x332` LYER, `0x452` ne_Pen, `0x4c2` Witn, `0x51d` tyle, `0x52a` Witn |
| bracket, patterned | `0x2aa` LYER, `0x303` lt_Pen, `0x30a` LYER, `0x37a` Mark |
| hatch-tile UVW and ULB, witness, solid | `0x33c` LYER, `0x3ac` Defa |

Some low bytes of the vector flag words differ between the UVW and ULB
tile even though the segment geometry and attribute IDs agree. Read
names up to their first NUL and preserve uncertain flags as raw values.

## Arc, clip and plotting fixtures

| File | Contents | Reopened view |
| --- | --- | --- |
| edit-base.uvw | Four line segments forming two L shapes, through (25, 25), (75, 25), (75, 70) and through (90, 55), (135, 55), (135, 110). Lettering `GAGE` at (38, 90). Lines are on `Profile` and lettering is on `Notes`. | UltraDesign |
| edit-arc.uvw, edit-arc.dxf | Base drawing with an elliptical arc on `Notes`. Center (130, 48), radii 24 and 9, start 1.17128 radians, end 2.73474 radians, rotation zero. The DXF represents the elliptical arc as a scaled block and its lettering looks different on import. | UltraDesign, CADVerter |
| edit-clip.uvw | The elliptical arc alone, exported by **Clip Buffer → Save**. Its center, radii, angles and attribute references match `edit-arc.uvw`. | UltraDesign |
| layout.upu | Two UVWs on a US Letter sheet. `bracket.uvw` is placed at (0, 0) with scale 0.6. `hatch-tile.uvw` is placed at (3.5, 3) inches with scale 0.8. Both have zero rotation. | PasteUp |
| eps-driver.upd | Supplemental driver setup with the `PS US/A P` comment and sheet bounds of approximately 215.9 × 279.4 mm. Load **Encapsulated-PS.Pdr** before loading this preset. | PasteUp setup |
| layout.eps, layout.ps | The two-drawing composition plotted to EPS and printer PostScript. Both exports use the same 43 line segments, including `TAB` as lettering strokes. | EPS, PS |
| layout.hpgl, layout.dmpl, layout.dxy | The same composition plotted using the HPGL, DMPL and Roland drivers. The step counts differ between drivers. Each contains 43 pen-down segments. | HPGL, DMPL, Roland |

Launch PasteUp from the directory containing `layout.upu`, `bracket.uvw`
and `hatch-tile.uvw`. Keep the normal driver directory available. The
layout was saved again by PasteUp using relative drawing references. The
plot pictures render the actual lines from the saved plot files.
CADVerter also reopened the HPGL plot. Opening the Roland file in a fresh CADVerter session gave a blank preview. The
PasteUp preview also shows the limits of each view.
