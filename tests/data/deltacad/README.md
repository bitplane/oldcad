# DeltaCad 2.4 fixture drawings

All drawings were made in DeltaCad. Each row has a native DC and a DXF export. Coordinates below are final drawing coordinates in the program's default drawing units.

| Files | Contents |
| --- | --- |
| EMPTY | Blank default sheet |
| LINE | Line from (0, 0) to (2, 1) |
| OFFSET | Same line shifted by (1.25, 0.5) |
| DOWNLINE | Line from (1.25, -0.5) to (5.25, -2.5) |
| ORTHO | Horizontal line from (-0.5, 0.25) to (1.5, 0.25), and vertical line from (0.25, -1) to (0.25, 1.5) |
| POINT | Red permanent point at (1.25, 0.5) |
| RECT | Outline rectangle from (1.25, -0.5) to (5.25, -2.5) |
| LINEBOX | LINE and RECT together |
| CIRCLE | Center (1, -0.5), radius 0.625 |
| ARC | Same center and radius, start at (1.625, -0.5), entered sweep 110 degrees |
| ELLIPSE | Center (1, -0.5), horizontal radius 1.25 and vertical radius 0.5 |
| TRIANGLE | Outline through (0, 0), (2, 0.25) and (2.5, 1.5) |
| REDLINE | LINE in red |
| DASH | LINE with Hidden style and Thin weight |
| LAYER15 | LINE on a layer named CUT_REFERENCE_1 |
| SPLINE | Open curve through (0, 0), (1, 1.25), (2.75, 0.75) and (3.25, 1.5) |
| TEXT | Single-line label SLOT A at (0.5, -0.25) |
| DIM | Horizontal 2.00 dimension from (0, 0) to (2, 0), with label at (1, 1) |
| PLATE | Rectangle (0, 0) to (4, 2), two holes at (0.625, 0.5) and (3.125, 1.25) with radii 0.25 and 0.375, and a width dimension below it |
| GROUP | The same plate as one group named MOUNTING PLATE A1 |

LINEBOX.SYM contains a single symbol copied from LINEBOX.DC. The section is LineBox and the symbol is Fixtures.

## Additional dimension, shape and group pairs

| Files | Contents |
| --- | --- |
| DIMVERT | Vertical 2.00 dimension from (0, 0) to (0, 2), with the label at (1, 1) |
| DIMSLOPE | Angled 3.60 dimension between (0, 0) and (3, 2), with the dimension line at 30° and label at (2, 2.75) |
| DIMOBLQ | Same input as DIMSLOPE, with explicit extension lines at 75° |
| DIMLEAD | Arrowhead at (0, 0), elbow at (1, 0.75) and text EDGE at (1.75, 0.75) |
| DIMPOLAR | Radius-1 circle centered at (0, 0). Diameter label 2.00 DIA at (1.4, 1.25) and radius label 1.00 R at (-1.6, -1.2) |
| DIMANGLE | Lines (0, 0)–(3, 0) and (0, 0)–(1.5, 2), with a reflex angle labeled 233° at (1.75, 1.2). Measures counterclockwise from the leftward ray of the first line to the upper ray of the second |
| RECTFILL | Same corners as RECT, with solid black fill |
| POLYGON | Outline polygon through (0, 0), (2, 0), (2.25, 1.75) and (-0.25, 1.5) |
| SPLCLOSE | Closed continuous spline through the same four points as POLYGON |
| PENTAGON | Regular outline pentagon centered at (1, -0.5), with a corner at (2, -0.5) |
| ELLROT | Same entered center and radii as ELLIPSE, with the major axis at 30° |
| ELLROFF | Same entered radii and angle as ELLROT, with its center moved to (2.25, 0.75) |
| ELLARC | Elliptical Arc with entered construction points (0, 0), (0.75, 1.25) and (2.5, 0.5) |
| GRPCOPY | Two instances of the GROUP plate definition with insertion points (2, 0.625) and (7, 0.625) |
| GRPXFORM | GRPCOPY with its second instance mirrored, scaled by 0.8 and rotated 27.5° counterclockwise |
| GRPNEST | Outer group PLATE AND REFERENCE MARKER NO 1 at (1.5, 0.25), containing the GROUP plate at its original location and a line from (-1, -1.5) to (-0.5, -1.5) |

FIXTURE.SYM has two sections and two symbols. **Assembly / Nested plate** contains the GRPNEST group with its nested definition and marker line. **Construction / Line and box** contains the two objects in LINEBOX.DC. The symbol placement previews show both entries loaded from the saved library and pasted onto blank sheets.

The `pictures` directory has a reopen view named for each DC and DXF file. The symbol views are named for the library and, for FIXTURE.SYM, its section. The two older additional views show the native line-and-box and plate.

## Film drawing

The boat shuttle was drawn in DeltaCad for the tutorial. Its native DC, DXF export and symbol library each have a picture taken after reopening.
