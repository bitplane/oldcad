# Claris CAD 2.0v3 test drawings

These were drawn or exported in Claris CAD 2.0v3. The **.bin** suffix
denotes MacBinary II. The wrapper restores the named Macintosh file,
its Finder type and creator, and its forks. The drawings were reopened
in Claris CAD. The Object Data file was reopened in SimpleText. See
how to restore a fixture to HFS.

Coordinates below are in the displayed inches at 1:1 scale, with
positive Y upwards. When the ruler origin differs, sheet positions
are given from the upper-left corner.

| File | Contents | Picture after opening |
|---|---|---|
| `blank.cad.bin` | Empty drawing with one layer, Layer#1. | Blank |
| `line-a.cad.bin` | One horizontal line from (1, −2) to (4, −2). | Line-A |
| `line-b.cad.bin` | Same start and direction as Line-A, ending at (5, −2). The object ID is unset. | Line-B |
| `line-id.cad.bin` | Copy of Line-B with Object ID 7. | Line-ID |
| `rectangle.cad.bin` | One unfilled 4 × 3 inch rectangle with corners (1, −2) and (5, −5). | Rectangle |
| `hatch.cad.bin` | The same rectangle with the default diagonal line hatch. One rectangle record and a group of 40 line records. | Hatch |
| `circle.cad.bin` | One unfilled circle centered at (3, −3.5) with radius 1.5 inches. | Circle |
| `arc.cad.bin` | One circular arc of radius 1.5 inches. It spans 135° across the upper side of the same circle, from the upper-left to its rightmost point. | Arc |
| `text.cad.bin` | One caption `CAD 1991` starting at (1, −2). | Text |
| `dimension.cad.bin` | One horizontal 3-inch line from (1, −2) to (4, −2), with a linear dimension below it. The visible label is `3.000`. | Dimension |
| `wall.cad.bin` | Two joined wall segments through (1, −2), (5, −2) and (5, −4), 0.125 inches wide, with no end caps. | Wall |
| `layers.cad.bin` | Layer#1 has a line from (1, −2) to (4, −4). Detail has a circle centered at (5, −3.5), radius 1 inch. The base layer also retains a deleted circle record. | Layers |
| `library.cad.bin` | Copy of Rectangle with its rectangle added to the internal library under the name `Panel`. | Library |
| `line-template.cst.bin` | Line-ID saved as Stationery. Opens as an untitled copy with the line and its ID. | Stationery |
| `line-picture.pict.bin` | PICT export of Line-ID. The reopened picture shows the horizontal line. | PICT |
| `line-macdraw.md2.bin` | MacDraw II 1.1 export of Line-ID using the supplied XTND filter. Claris CAD reopens it as a converted drawing. | MacDraw II |
| `line-report.txt` | Object Data text exported from Line-ID. One row with ID 7, count 1, length 4.00000 and area 0.00000. It has tabs and a terminal carriage return. | Object Data in SimpleText |

The files keep the program's original data, including unused records
and bytes outside the object runs. The selection handles in some
pictures are part of the editor display.

## Seed-drying screen from the film

The recorded drawing is a 1:3 plan on Layer#1. The outer rectangle is
16 × 12 in. and has a heavier pen than the inner rectangle. The
13 × 9 in. opening is centered between four 1½ in. rails. Four 45°
corner lines mark the miters. A crosshatch rotated 45° represents
the mesh. The sheet has three inch dimensions (16, 12 and 1½),
a title and notes for the clear opening and the ⅛ in. allowance
at each cupboard edge.

| File | Contents and reopen check | Picture |
|---|---|---|
| Seed-Drying Screen | Editable Claris CAD 2.0v3 drawing saved in the film. Reopened after restarting the Macintosh at the saved 125% view. | Native drawing |
| Screen-Stationery | Stationery made from the native drawing. Opens as an untitled copy at 125%. | Stationery |
| Screen-PICT | PICT of the full drawing. Opens through Claris CAD's conversion at 100% with a 1:1 ruler. | PICT |
| Screen-MacDraw | MacDraw II 1.1 XTND export. Converts in Claris CAD at 100% with the 1:3 ruler. | MacDraw II |
| Screen-Data | Object Data for the outer rectangle after temporarily assigning ID 1. One tab-separated row with ID 1, count 1, perimeter 56.00000 in. and area 192.00000 sq. in., ending with a Macintosh carriage return. | SimpleText |
