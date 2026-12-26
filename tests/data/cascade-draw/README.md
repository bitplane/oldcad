# Cascade DRAW test drawings

These are original drawings saved directly by the 1990 DOS program. Each has a matching PNG in pictures, captured in DRAW after closing and restarting the emulator. The dashed sheet edge and cursor in the pictures are screen aids. Coordinates below are the typed values, with positive Y up. Unless stated otherwise, the sheet is 17 × 11 inches at 1:1. The base names are the native DOS file names.

| File | Contents |
| --- | --- |
| EMPTY.DWG | Blank sheet. |
| LINE.DWG | Solid white line from (2,3) to (8,5), level 1, pen 1 and intensity 3. Basis for the single-setting pairs. |
| LINEX.DWG | LINE with the last X changed to 7.5. |
| DASH.DWG | LINE with Dash style. |
| CENTER.DWG | LINE with Center style. |
| PHANTOM.DWG | LINE with Phantom style. |
| POLY.DWG | Open polyline through (-4,-2), (2,-3), (4,1), (-1,3). |
| RECT.DWG | Outline rectangle with opposite corners (-5,-3) and (3,2). |
| FILLRECT.DWG | Same corners as RECT, with Solid fill. |
| GAPS.DWG | Polyline through (-5,-2), (-2,1), (1,-1), (4,2). The middle span is a MoveToPnt gap. |
| CIRC.DWG | Circle centred at (-3,1), with radius 2. |
| ARC.DWG | Counterclockwise arc from (2,-1) to (-1,2), centred at (-1,-1). |
| ARCCW.DWG | Same arc inputs with the direction toggled to clockwise. |
| ELLIP.DWG | Full ellipse using major-axis picks (-5,-1) and (3,1), then minor-axis pick (-1,2). DRAW stores a 60-segment approximation. |
| HALF.DWG | Half ellipse from the same picks. DRAW stores a 30-segment approximation. |
| POINTS.DWG | Plus at (-4,-2), cross at (-1,2), star at (2,0), dot at (4,3). |
| COLOR.DWG | LINE with red selected. |
| PALETTE.DWG | Seven horizontal lines from X=-6 to X=3. In order from Y=3 down to Y=-3 they are white, aqua, blue, green, magenta, red and yellow. |
| LEVEL.DWG | LINE on level 7. |
| HIDELVL.DWG | LEVEL with level 7 hidden and the screen redrawn. |
| PEN.DWG | LINE with pen 4. |
| INTENS.DWG | LINE with intensity 2. |
| LABEL.DWG | Font 0 text `Jig` anchored at (-4,2). Width, height and horizontal step are 0.600 inches. |
| LABELROT.DWG | LABEL turned 30 degrees counterclockwise. |
| GROUP.DWG | One group made from a line (-5,-2) to (-1,1) and a circle centred at (3,1) with radius 1. The group origin is at the line start. |
| ARROW.DWG | Two free arrowheads at (-4,-1) and (2,2), with the default angle, length 0.200 and length-to-width ratio 1.800. |
| METRIC.DWG | Line from (2,3) to (8,5) in millimetres on the default metric sheet at 1:1. |
| SCALE.DWG | LINE entered at scale factor 0.5 on the standard inch sheet. |
| THREE.DWG | Three full ellipses. Their (major endpoint, major endpoint, minor endpoint) picks are ((-7,-3),(-3,-2),(-5,-1)), ((-2,0),(1,1),(-1,2)), and ((2,-3),(7,-2),(4,0)). Tests the next size of physical file. |
| JIG.DWG | Drill jig practice piece. The closed outline is (-6,-3), (5,-3), (5,1), (2,3), (-6,3). The holes are centred at (-4,-1), (2,-1), (-1,1.5), with radii 0.65, 0.50 and 0.40 inches. Default text `Jig` is at (-5,2). |

The fixtures use a blank logon, a zeroed drawing buffer and a fixed guest date of 1 January 1990. The DWG header still contains the program's own settings and DOS base name. The drawing bytes were extracted from the floppy without editing. See the format notes for the record layout and reader.

## Additional drawing and editing fixtures

These files use the same clean launcher. Each picture is from a fresh DRAW session reopening the saved drawing. The recovery image shows the `.BDG` bytes opened as a copied `.DWG`.

| File | Contents |
| --- | --- |
| ARWENDS.DWG | Solid Flow head at the upper end of the line from (-6,-1) to (-1,2). Open heads at both ends of the line from (1,-2) to (6,-2). Length 0.7 and length-to-width ratio 1.8. Picture |
| ARWSTYLE.DWG | All seven arrow styles at free placement and length 0.8. Flow, Vee, Arch and Direction at X=-5, -2, 1 and 4 respectively on Y=2. Stylized, Slash and Dot at X=-5, -2 and 1 on Y=-2. Picture |
| ATTREDIT.DWG | Rectangle (-5,-2) to (-1,1) filled with Edit KIND 131 and changed to red with Edit COLOR. White line (1,-2) to (6,2) changed from Solid to Dash with Edit STYLE. Picture |
| BACKUP.DWG | Line (-5,-2) to (-1,1), saved, reopened for editing and saved again with an added circle centred at (3,1), radius 1. Picture |
| BACKUP.BDG | DRAW's automatic backup of the first BACKUP save. It contains just the line. Copied to RECOVER.DWG for reopening. Picture |
| CURVES.DWG | Three-point arc through (-7,1), (-5,3), (-3,1). Start/end/radius arc from (2,1) to (6,1), radius 2.5. Three-point circle through (-6,-3), (-5,-2), (-4,-3). Concentric circles centred at (4,-2) with absolute rim picks (4.8,-2) and (5.6,-2). Picture |
| CUSTOM.DWG | Custom 18 × 12 cm sheet at 1:2, using centimetres. Line picks (-3,-2) and (3,2). Picture |
| DELETED.DWG | Line (-5,-2) to (-1,1) and radius-1 circle centred at (3,1). Circle deleted with `36`, then saved without packing. Picture |
| DELGROUP.DWG | Same construction as NEWORIG before moving its origin. The group was deleted as a unit. The sheet reopens empty, while the file retains the group and its two members. Picture |
| EDITRECT.DWG | Line (-6,-2) to (-2,0) resized to length 2 with Calc. SCALE. Its origin was moved by rectangle to (-6,2), then copied by origin to (-1,-2). A circle centred at (3,1) with radius 1 was deleted by rectangle. Picture |
| ELLDASH.DWG | ELLIP's three axis picks with Dash selected. The dashed spans are stored as segment moves and strokes. Picture |
| ELLFILL.DWG | ELLIP's three axis picks with Solid fill selected. Picture |
| FONT2.DWG | Same text, dimensions and anchor as LABEL, with font 2. Its reopened VGA image matches LABEL. Picture |
| GRIDDEFS.DWG | A level-1 line from (-5,-2) to (-1,1), and a level-7 line from (1,-2) to (6,2). Levels 6–9 were disabled with Set Range Off. Grid settings are line mode, reference interval 3, red reference and green work lines, X spacing 0.5 and Y spacing 0.75, and hit window 0.25. Picture, with the grid enabled after reopening |
| LINEEDIT.DWG | Four line edits. Upper-left line (-6,3) to (-1,3) has a gap from X=-5 to X=-3. Upper-right line (1,3) to (6,3) trimmed to (4,3). First span of the polyline (-6,0), (-3,1), (-1,0) erased. Middle vertex of (1,-2), (3,-1), (5,-2) moved to (3,1). Picture |
| MIRROR.DWG | Polyline (-1,-3), (3,-1), (2,2) mirrored about the Y axis through its origin with Copy On. Picture |
| MOVECOPY.DWG | Line initially (-6,-2) to (-3,0) was moved by origin to start at (-6,1). Copied by rectangle using corners (-7,0), (-2,4) and new lower-left (3,-3); the copy starts at (4,-2). An untouched radius-1 circle is centred at (1,-1). Picture |
| NESTED.DWG | Line (-6,-2) to (-2,0) and radius-1 circle at (2,1) grouped together, then nested in a group with a radius-1 circle at (5,-2). Picture |
| NEWORIG.DWG | Line (-6,-2) to (-2,0) and radius-1 circle at (2,1) grouped, then group origin moved from (-6,-2) to (0,0). Picture |
| PACKED.DWG | Same construction and deletion as DELETED, followed by Pack. The deleted circle is gone from the logical record stream. Old allocation bytes remain after its end. Picture |
| RTRECT.DWG | Rectangle with angle 30° and opposite picks (-5,-3) and (1,3). Picture |
| STRETCH.DWG | Polyline (-5,-3), (-1,1), (1,-1) rescaled about its origin using X=1.5 and Y=0.5. Endpoints after scaling are (1,-1) and (4,-2). Picture |
| TEXTSTEP.DWG | Font-0 `Step` at (-5,-2) and `Down` at (1,2), with typed width 0.5, height 0.65 and XStep 0.65. YStep was +0.3 and -0.3 respectively. Both saved glyph vectors lean right after requesting Slnt +25 for the first and -25 for the second. Picture |
| TURNREP.DWG | Line (0,0) to (4,1), rotated with a 60° increment and two repeats, for three lines at the same origin. Picture |
| UNERASE.DWG | GAPS construction with its missing middle span restored using UnErase Seg. and a pick at (-2,1). Picture |
| UNNEST.DWG | NESTED construction after Unnest ALL. The three visible primitives are independent. Both group records remain marked as deleted. Picture |

## Film drawing

VENT.DWG is the closed root-cellar vent drawn and saved in the
Cascade DRAW tutorial. The sheet is 17 × 11 inches
at 1:1. Reopened picture.

- **Level 1, white** contains the fixed 16.00 × 6.60 inch face, centered at
  (0,0), with horizontal guides at Y = ±2.55. Four R0.12 mounting holes are
  centered at X = ±7.20, Y = ±2.93.
- **Level 2, white** holds the five fixed slots at X = −5.00, −2.50, 0,
  2.50 and 5.00. The sides are 1.00 inch apart. They run from Y = −1.55 to
  +1.55, with R0.50 ends reaching Y = ±2.05. Each slot has its origin at
  its center.
- **Level 3, aqua** holds the shutter as one assembly. The matching five
  slots, the rectangle and its handle are all shifted 1.25 inches right of
  their open positions. In the saved, closed position the sheet spans
  X = −5.75 to 7.75, Y = ±2.50. Its handle spans X = 7.10 to 7.50,
  Y = ±0.60. Each white slot has a 0.25-inch lap at either side.
- **Level 4** holds the white title and the yellow closed label, travel
  arrow, slot and pitch labels, and a 0.25-inch witness mark at the
  right edge of the middle fixed slot.

DRAW wrote the native DWG to its work floppy. The picture is from a fresh
DOSBox-X session opening those bytes. DRAW displays all twenty semicircular
caps. The workshop Python reader stops at the first cap's arc direction
word, `0x0001`.
