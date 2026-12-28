# VariCAD 9.0-2.3 reader test drawings

These fixtures were drawn and saved in the 2004 Windows trial of VariCAD on 28 December 2026. They use millimetres. The flat drawings start on A3 sheets at 1:1 unless the description gives a different setting. In 3D, X goes right, Y goes up, and Z goes towards the viewer in the front view. Box dimensions are given as Z depth, X width and Y height. The placement point is the centre of the back face.

Every named drawing has a native DWB. The solid exports are AP203 STEP and 3D IGES. The flat exports are Release 12 DXF and DWG and 2D IGES. Names ending in `-2d.igs` are flat, including the profiles used to make solids. Both sides of mixed drawings are in the same DWB.

## Boolean trees

- **tree-simple** has a box (30, 60, 40) at (0, 0, 0). A cylinder of diameter 16 and length 50, from (−40, 0, 15) along +X, cuts it. The resulting blind bore extends from X = −30 to X = 10. Only the cut box is visible.
- **tree-nested** starts with the same box and cylinder. A box (12, 8, 8) at (−10, 5, 10) cuts the cylinder before the cylinder cuts the large box. The small box spans X = −14 to −6, Y = 1 to 9, and Z = 10 to 22. Its intersection with the bore remains as a raised patch on the bore wall. The order is `large box − (cylinder − small box)`, with one visible result.

For both, the STEP export reopened as one solid. The simple bore has nine faces and the nested bore has 14. In DWB order, the simple case stores cylinder then large box. The nested file stores cylinder, small box, then large box. The 32-bit word numbered 13 before each transform is `[1, 1]` in the simple case and `[2, 1, 1]` in the nested case. The cylinder and the small box have word 14 set in the nested case.

## Groups and part metadata

- **group-none** has two independent boxes of colour 7. The left box is (18, 20, 14) at (−25, 0, 0) and the right box is (26, 16, 20) at (25, 0, 0).
- **group-pair** has the same boxes, both in `PAIR-A`. The group's “Include group membership when copying objects” checkbox is on and “Detect solids partially in group” is off. The STEP exports of the pair differ only in their names and timestamps. In DWB, both group members set word 18 to 1 and keep word 28 at 0. Their three typed size slots are zero while the outlines and extrusion depths still describe both boxes.

## Helices

Each flat side contains a circle centred at (100, 100) of radius 2. The circle is the normal section for the helix. The height is 39, the turn is 1080° and the pitch is 13. The helix was placed by entering (0, 0, 0).

- **helix-r17** has coil radius 17.
- **helix-r23** has coil radius 23.

The helix records have shape 6. Doubles 16 and 20 after the start of the matrix hold 39 and 1080. Doubles 17 and 21 both hold 17 in the first file and 23 in the second. The X position in double 9 is −17 or −23 respectively. This removes the accidental equality of pitch and radius in the older `spring` sample.

## Blocks

- **flat-loose** contains the connected line (60, 70) → (120, 70) → (120, 105) and a circle of radius 7 centred at (85, 88). Both objects are colour 7 on `outline`.
- **flat-block** groups exactly those two objects into a block named `ELBOW-MARK`, with insertion point (60, 70) and one connection point at (120, 105). Its associated **elbow-mark.bkb** was written with Save Block, selecting that block at its insertion point.

The DWB block has child types `0x4803` and `0x4802` and a type-11 record with the name, insertion point and connection point. The loose DXF has two LINEs and a CIRCLE. The block DXF has an INSERT that references the geometry in its BLOCKS section. The 2D IGES export contains the loose curves in both cases.

## File-linked assembly

- **fixture-part** has one box (18, 20, 14) at (0, 0, 0), marked as a part with Identify Part. Its name is `FIXTURE-BLOCK` and its material attribute is `TEST-STEEL`. The STEP and IGES show the box geometry. The identification and attributes were saved in DWB.
- **assembly-linked** has the same two boxes in the same places as `group-none`. The left box is an insertion of `fixture-part.dwb`; the right box is local and unnamed. Neither is in a 3D group. The assembly contains the left box's geometry as well as its link and attributes. Its size slots are zero and word 28 of its solid header is 1024. The local box retains its typed sizes.
- **assembly-linked.arc** is the Bill of Materials created from the assembly. It has one row for `FIXTURE-BLOCK`, quantity 1, material `TEST-STEEL`. The unnamed, local box is absent from the list.

VariCAD records `C:\vw\fixture-part.dwb` in these DWBs. It is the fixture's synthetic Windows drawing location. Put both DWBs there to resolve the link directly, or point VariCAD to `fixture-part.dwb` when it asks for the relocated file.

## Library symbol

**elbow-mark.sym** has one symbol, `ELBOW-SYMBOL`, with the comment `Circle and right angle`. It contains the same outline and circle as `flat-loose`, with the original line attributes, insertion point at the left endpoint of the horizontal leg, and connection point at the top endpoint of the vertical leg.

**flat-symbol** inserts that symbol once. The insertion recorded in the DWB is approximately (59.689, 69.904) and the connection point is (119.689, 104.904). The circle and the two legs have the same relative dimensions as `flat-loose`. This is a single DWB **type 4** entity containing the name, comment, connection point, circle and connected line. The exported DXF contains an INSERT. The 2D IGES export was made from a second insertion of the same library symbol at the same screen point.

## Profile solids

**prismatic-loft** has a 40 × 30 base rectangle from (90, 90) to (130, 120) and a 20 × 15 top rectangle from (180, 90) to (200, 105), both retained on its flat side. Prismatic Loft (`pyr`) was used with height 32, the base insertion point (110, 105) and placement (0, 0, 0). The two profiles' separation in the drawing is reflected in the leaned solid.

**coil-135** uses Coil (`prr`) with a 135° rotation. Its open profiles run (100, 100) → (100, 112) → (135, 112) → (135, 100) and (100, 150) → (100, 156) → (135, 156) → (135, 150). Both are retained in 2D. The first endpoint of the larger profile was chosen as the insertion point and the solid was placed at (0, 0, 0). VariCAD wrote an empty STEP shape representation. The attempt to write 3D IGES stalled during conversion. Its flat exports contain both profiles.

## Visibility, sheet format and symbols

- **flat-blank-circle** is `flat-loose` with the circle blanked. Its DWB circle type is `0x0403` instead of `0x0003`. The DXF is byte-for-byte identical to the loose DXF and the flat IGES still contains all three curves. The circle is hidden when the DWB opens.
- **flat-a4** is `flat-loose` with the sheet changed from A3 to A4. Its geometry and scale are the same.
- **flat-annotations** has three horizontal reference lines at Y = 80, running from X = 55 to 125, 175 to 245 and 295 to 365. The first line has a machined finish mark of 3.2. The second has a fillet weld mark of size 4 and a 5 × 60 label, with its arrow on the line near X = 210. The third has a tolerance frame and leader near X = 330. The flatness frame shows 0.2 and a local value of 5, with two circled M marks.

The finish is a type-8 DWB object with eight shorts, the text `3.2` and 21 floats. The linear dimension length rule from the older format notes overreads this object by 16 bytes. Its following record starts at `0x5e6`, with type 2 for the weld leader. The weld consists of several records for its different pieces.

**flat-a4-border** adds the standard sheet border to `flat-a4`. The outer rectangle runs from (0, 0) to (210, 297) and the inner rectangle from (5, 5) to (205, 292). Both outlines belong to one native block named `Sheet Border`. The A4 sheet width and height appear as floats (210, 297) at `0x25a` in both files. The A3 control has (420, 297) at the same offset.

## Circular surface smoothness

**cylinder-low** and **cylinder-high** each contain a cylinder of diameter 24, length 38, starting at (10, 0, 0) and extending along +X. Low and High were selected in Solid Smoothness (`3dc`) before creating each cylinder. The high file is 576 bytes larger. The settings through offset `0x4bc` match, and the records from the solid header to the end of each file match byte for byte. The paired files give a display and preview comparison using the same solid definition.

## Solid transformations

- **cylinder-mirrored** starts with `cylinder-low`. Mirror Solid uses the original's YZ plane at X = 10 and creates an independent second cylinder. The copy starts at the same (10, 0, 0) and extends along −X to −28. The original extends to X = 48. The copy has matrix diagonal (−1, 1, 1) and word 28 is 4096. The original has the identity matrix and word 28 is zero. Both have the same typed diameter and length.
- **cylinder-scaled** applies Scale Solid with factor 2 and (0, 0, 0) as the centre to the original only. The result starts at (20, 0, 0), extends along +X to 96, and has diameter 48 and length 76. The placement and size values are doubled in DWB and its matrix remains the identity.

## Reading the pictures and exports

Every native file has a picture, `screen/FILENAME.png`, taken after reopening in VariCAD. The four mixed drawings also have `FILENAME.dwb-2d.png` for the flat side. The two tree wireframes show the blind bore and the patch retained by the nested tool. The BKB and SYM pictures show the block and symbol after loading their library files and inserting them. The ARC picture shows its reopened parts list.

DWG files were reopened in VariCAD. ezdxf opened the DXF files, and Open CASCADE the STEP and IGES exports. The coil's STEP has an empty shape. The DWB coil and its flat exports carry the actual test geometry.

These fixtures identify type 4 for symbols and bit `0x0400` for blanking an ordinary circle. The earlier notes' low-byte `0x80` observation and the remaining unidentified solid-header words are still open.

