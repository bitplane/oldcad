# Cascade DRAW test drawings

These are original drawings saved directly by the 1990 DOS program. Each has a matching PNG in [pictures](pictures), captured in DRAW after closing and restarting the emulator. The dashed sheet edge and cursor in the pictures are screen aids. Coordinates below are the typed values, with positive Y up. Unless stated otherwise, the sheet is 17 × 11 inches at 1:1. The base names are the native DOS file names.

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

The fixtures use a blank logon, a zeroed drawing buffer and a fixed guest date of 1 January 1990. The DWG header still contains the program's own settings and DOS base name. The drawing bytes were extracted from the floppy without editing. See the [format notes](../notes/format.md) for the record layout and reader.
