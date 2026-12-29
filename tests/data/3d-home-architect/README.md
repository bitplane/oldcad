# Original 3D Home Architect 1.1 test files

The drawings were made from a new blank plan in retail 1.1. Lengths given for walls are centreline lengths. All plans use inches. The 1994 presentation does not write drawing files.

| File | Contents | Reopened file or rendered output |
| --- | --- | --- |
| WALL4.PL1 | One horizontal standard wall, 123″ long and 4″ thick, from (-48, 49) to (75, 49). | Plan |
| WALL6.PL1 | Same wall, changed to 6″ thick in Wall Specification. The cleaned files differ by one byte. | Plan |
| ROOM.PL1 | Four 4″ walls enclosing a 123″ × 82″ centreline rectangle. No furnishings, door or window. | Plan |
| DOORWAY.PL1 | ROOM with a standard 36″ × 80″ doorway in the lower wall, centred at (8, -33). The door leaf was left unswung. | Plan |
| SHELL.PL1 | DOORWAY with one standard 36″ × 36″ window in the upper wall at (7, 49), with 44″ sill height. Also saved with the materials sidecar below. | Plan |
| SHELL.PB1 | Editor-generated previous save of the same first-floor geometry. Reopened under the restoration name RECOVER.PL1. | Recovered plan |
| SHELL.MT1 | Materials list for SHELL with plywood subfloor row SF1 priced at $12.50 per unit. | Rebuilt materials list |
| SHELL.TXT | Tab-separated export of that materials list, with the SF1 price and the other item rows at zero price. | Text export |
| SHELL.WMF | Selected plan view of the four walls, doorway and window. Export width 6″. | Metafile render |
| ROOM3D.WMF | Selected rectangle around the rendered first-floor STOREYS overview, which has the same geometry as SHELL. Shows the open top, doorway and window. Export width 6″. | Metafile render |
| SHELL2D.DXF | DXF Current from SHELL. Twenty line entities on FL1-WALLS and FL1-OPEN. | DXF render |
| STOREYS.PL0 | Foundation derived from Floor 1. Four walls 8″ thick and 24″ high, with 18″ footings. | Foundation |
| STOREYS.PL1 | Floor 1 of the multi-storey project. Same first-floor geometry as SHELL. | Floor 1 |
| STOREYS.MT1 | The saved first-floor materials list carried over by Save As. Byte-identical to SHELL.MT1 and independently reopened with STOREYS. | Rebuilt materials list |
| STOREYS.PL2 | Four outside walls derived from Floor 1, with a north–south 4″ partition at X = 12. | Floor 2 |
| STOREYS.PL3 | Four outside walls derived from Floor 2. | Floor 3 |
| STOREYS.PL4 | Four outside walls derived from Floor 3. | Floor 4 |
| STOREYS.DXF | DXF All from STOREYS. Contains the foundation and four floors, split by FL0–FL4 layer prefix. | DXF render by floor |
| STOREYS.PS | One-page monochrome Windows Apple LaserWriter print stream of Floor 1. Uses Ctrl+D framing. | PostScript render |

Keep the five STOREYS floors and their MT1 sidecar together. The native files came from the application. The pathname characters temporarily written into the native headers were cleared before reopening these copies. The geometry, framing, offsets and other bytes were preserved. The exporters are output paths in 1.1. Their images are independent renders of those files, and the native file images were captured in 1.1 after restart. The DXF images show ENTITIES by floor, the WMF images are rasterized metafiles, and the PostScript image was rendered from a copy with the two framing bytes removed.

[objects](objects/README.md) has a second set: one plan for each kind of thing the editor can place, and pairs that differ in one detail.
