# JustCad 4.00 test files

The first six files were made in Jon Hoke's JustCad 4.00. The PNGs show the files
opened in the same application. The three reusable definitions are shown
applied in blank drawings.

| File | Contents | Image after reopening |
|---|---|---|
| line.jcd | One 120-inch horizontal solid aqua line from (136.25, −81.25) to (256.25, −81.25), on the default working layer 1. Only the filename extension was added after saving. | JCD reopened |
| line-box.jcd | Same line, with four solid aqua lines forming a closed rectangular box below it on layer 1. The box spans approximately (189.0909, −137.2466) to (223.0455, −105.8803) inches. | JCD reopened |
| line-box.dxf | JustCad's ASCII Release 12 export of the same five segments. All are LINE entities on layer `clay`. | DXF imported |
| box.jca | Associate containing the box's four segments with the reference at its top-left corner. | Associate opened and placed |
| stripe.jch | Hatch tile containing one 120-inch horizontal stroke, with the original in-file name `tripestripe`. The placement shows three horizontal hatch strokes inside a clicked rectangular boundary. | Hatch opened and placed |
| parallel.jcm | Two-line definition named `parallel`, from the separate line and the box's top edge. Its strokes are about 24.6303 inches apart. | Multiple Lines opened and used |

The drawing coordinates use the DXF orientation with positive Y up. All files
below were saved by JustCad 4.00 as well.

## Single-line controls

The common line runs from (175, −63.75) to (295, −63.75) inches.

| File | Contents | Reopened |
|---|---|---|
| stroke-solid.jcd | Solid aqua line on layer 1. | Image |
| on-zero.jcd | Same line, moved to layer 0 by **Change**. | Image |
| stroke-red.jcd | Same layer-0 line with its pen changed from aqua to red. | Image |
| dashline.jcd | Same endpoints as the solid control, drawn with dash selected on layer 1. | Image |
| ortho.jcd | Dashed line and a horizontal 120-inch dimension with a typed 30-inch offset. The label is `10'-0"`. | Image |

## Entity, text and layer controls

The mixed drawing was built gradually. The initial red and aqua lines
coincide, so their separately colored strokes are easiest to see in the
single-line controls. Arc and circle dimensions below refer to drawing
geometry in inches.

| File | Contents | Reopened |
|---|---|---|
| circle.jcd | The coincident layer-0 solid red and layer-1 dashed aqua lines, plus an aqua circle centred at (487.5, −113.75) with radius 40. | Image |
| arc.jcd | Circle drawing plus an aqua arc centred at (212.5, −192.5), radius 42, 0° through 270° counterclockwise. | Image |
| ellipse.jcd | Arc drawing plus a horizontal dashed ellipse centred at (393.75, −243.75), with semiaxes 68.75 and 37.5. | Image |
| text-ab.jcd | Ellipse drawing plus two left-justified AB labels, one immediately below the other, both MS Sans Serif, four inches high. | Image |
| point.jcd | Text drawing plus one point near (434.17, −180.66). | Image |
| palatino.jcd | Point drawing with one AB label changed to Palatino Linotype. | Image |
| radius.jcd | Point drawing plus the 40-inch circle's radius dimension, labelled `3'-4"`. | Image |
| layername.jcd | Radius drawing with working layer 1 named `profile`. | Image |
| layerwork.jcd | Same as layername with working layer set to 0. | Image |
| layerhide.jcd | Same as layerwork, saved after hiding `profile`. The two files are byte-identical and both reopen with the layer visible. | Image |
| mixed.dxf | JustCad's Release 12 export of the visible layerwork geometry. It includes 49 lines, one circle, one arc and three text records on `clay`. The point is omitted. JustCad reimports the two round entities as a single misplaced circle. | Imported image |
| mixedshape.jca | Associate made from palatino, using the left endpoint of the coincident lines as insertion reference. It includes both lines, circle, arc, ellipse, point and two AB labels. | Opened and placed |

Three single-line files were renamed to restore their `.jcd` extension.
Their contents are the bytes returned by JustCad's save command.

## Free-mode controls

These four saves came from the same running ReactOS session after the guest
date was advanced from January 9 to January 23, 2027 and JustCad was relaunched.
The three trial-only menus had disappeared.

| File | Contents | Reopened |
|---|---|---|
| free-line.jcd | A startup line was visible before saving, but the output contains just the 103-byte default header. It reopens blank. | Image |
| free-new.jcd | One 100-inch dashed aqua line on layer 1, created after explicitly setting the working layer in a cleared drawing. | Image |
| free-mixed.jcd | Free-mode resave of layerhide with no edits. Byte-for-byte identical to layerhide. | Image |
| free-edit.jcd | One new 45-inch dashed aqua line on layer 0, saved with **Save Selected** from free-mixed. It also contains the name `profile` for the other layer. | Image |

## Further definition and text pairs

| File | Contents | Reopened |
|---|---|---|
| text-edit.jcd | Layername drawing with one AB label extended to ABAB3 using TE. The other label still reads AB. | Image |
| layernames.jcd | Text-edit drawing with layer 0 named `frame` in addition to layer 1 named `profile`. | Image |
| ringtile.jch | One aqua circle, radius about 21.03 inches, and a 50.47-inch dashed aqua stroke in a 78.11 × 71.66-inch tile named `ringtile`. | Opened and placed |
| twopens.jcm | Definition named `twopens`, with an aqua dashed stroke and a red dotted reference stroke 18.07 inches apart. The upper solid line in the image is the existing line in the destination drawing. | Opened and drawn |

## Numeric display, angular dimension and leader

| File | Contents | Reopened |
|---|---|---|
| stroke-decimal.jcd | Same solid aqua line as stroke-solid, with 2 Place Feet selected. The screenshot measures it at `10.00'`. | Image |
| probe-arc-angle.jcd | Decimal-display line drawing plus named layer 2 `detail` and a 270° counterclockwise arc starting west and ending north. It wraps through 0°. | Image |
| angular.jcd | Arc angle drawing plus a `90.000°` dimension using the arc's centre and its two endpoints, dimensioned north to west. | Image |
| leader.jcd | Angular drawing plus a leader labelled REF, with its arrow snapped to the arc's western endpoint. | Image |
