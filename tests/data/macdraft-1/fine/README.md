# MacDraft 1.2b: one of each

Made on 31 December 2026 with MacDraft 1.2b (Innovative Data Design, Inc., 1987) on System 7.5.3 in Basilisk II (Quadra 650), by a script that moves
the mouse: every drawing starts in a new window with the program's own settings, so two files of a pair differ only in what the table says
(and in scraps of memory in the first 0x272 bytes).

- NAME.mdft: MacDraft's own format, the data fork as saved (type DRWG, creator MDFT; there is no resource fork).
- NAME.pict: the same drawing saved again in PICT format (type PICT). MacDraft writes nothing else.
- pictures/NAME.png: NAME.mdft opened again after a restart of the emulated Mac. One inch is 72 dots; the page starts at the left and top edge
  of the drawing area. Small black squares are the handles of selected objects, which the file remembers.

Places are across, down from the top left corner of the page, in the drawing's real units. The numbers in the second column are what
read_mdft.py reads; they are the ones drawn. Left out there because they are the ordinary ones: scale 1 to 1, thin line
(weight 1), black ink (32), white fill (4). format.md explains the numbers.

Not here: printed output (no printer driver), an open polygon (the program closes every one), Show Area, Scale Rulers and Standard Rulers, custom fills in ink,
drawings of older MacDraft versions. MacDraft has no layers, hatching angles, symbols, attributes, splines through points or 3D.
The older set is one folder up.


## Lines

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| empty |  |  | nothing drawn | yes, PICT yes |
| line | line or polygon points (1", 1"), (3", 2") |  | line tool, upper left to lower right | yes, PICT yes |
| line-back | line or polygon points (3", 2"), (1", 1") | line | drawn from the other end | yes, PICT yes |
| line-up | line or polygon points (1", 2"), (3", 1") | line | rising | yes, PICT yes |
| line-level | line or polygon points (1", 1"), (3", 1") | line | level, still with the line tool | yes, PICT yes |
| line-moved | line or polygon points (2", 3"), (4", 4") | line | one inch right and down | yes, PICT yes |
| line-short | line or polygon points (1", 1"), (1.0625", 1") | line-level | one grid step long | yes, PICT yes |
| line-long | line or polygon points (0.125", 0.125"), (7.875", 5.75") | line | across the window | yes, PICT yes |
| line-ortho | horizontal line points (1", 1"), (3", 1") | line-level | the + tool: another object type | yes, PICT yes |
| line-ortho-down | vertical line points (1", 1"), (1", 3") | line-ortho | downwards | yes, PICT yes |
| line-ortho-back | horizontal line points (3", 1"), (1", 1") | line-ortho | drawn from right to left | yes, PICT yes |
| line-dash | line or polygon dashed points (1", 1"), (3", 2") | line | dashed | yes, PICT yes |
| line-w4 | line or polygon weight 4 ink 32 fill 4 points (1", 1"), (3", 2") | line | fourth solid line of the Line menu | yes, PICT yes |
| line-arrow-end | line or polygon arrow at end points (1", 1"), (3", 2") | line | arrowheads | yes, PICT yes |
| line-arrow-start | line or polygon arrow at start points (1", 1"), (3", 2") | line | arrowheads | yes, PICT yes |
| line-arrow-both | line or polygon arrow at end arrow at start points (1", 1"), (3", 2") | line | arrowheads | yes, PICT yes |
| dim-level | line or polygon dimension points (1", 1"), (3", 1") | line-level | dimension line, shows 2" | yes, PICT yes |
| dim-upright | line or polygon dimension points (1", 1"), (1", 3") | dim-level | upright | yes, PICT yes |
| dim-slant | line or polygon dimension points (1", 1"), (4", 3") | dim-level | slanting, shows 3 155/256" | yes, PICT yes |
| dim-odd | line or polygon dimension points (1", 1"), (3.3125", 1") | dim-level | shows 2 5/16" | yes, PICT yes |
| dim-to-line | line or polygon points (1", 1"), (3", 1") | dim-level | then changed back to a plain line | yes, PICT yes |

## Rectangles, round rectangles, circles, ovals

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| rect | rectangle at (1", 1") size 2" x 1" |  | the base of many pairs: thin black line, white fill | yes, PICT yes |
| rect-reverse | rectangle at (1", 1") size 2" x 1" | rect | drawn from the lower right corner | yes, PICT yes |
| rect-odd | rectangle at (1.125", 1.25") size 0.9375" x 0.6875" | rect | sizes that are not whole | yes, PICT yes |
| rect-corner | rectangle at (0", 0") size 1" x 1" | rect | at the corner of the sheet | yes, PICT yes |
| rect-square | rectangle at (1", 1") size 1" x 1" | rect | 1 inch square | yes, PICT yes |
| rect-flat | rectangle at (1", 1") size 2" x 0" | rect | no height | yes, PICT yes |
| rrect-p | round rectangle at (1", 1") size 2" x 1" corner radius 0.25" | rect | round rectangle, letter P | yes, PICT yes |
| rrect-p-small | round rectangle at (1", 1") size 1" x 0.5" corner radius 0.125" | rrect-p | half the size | yes, PICT yes |
| rrect-c | round rectangle at (1", 1") size 2" x 1" corner radius 0.3125" | rrect-p | letter C (constant radius) | yes, PICT yes |
| rrect-c-small | round rectangle at (1", 1") size 1" x 0.5" corner radius 0.25" | rrect-c | half the size | yes, PICT yes |
| radius-dragged | round rectangle at (1", 1") size 2" x 1" corner radius 0.3125" | rrect-p | corner handle pulled | yes, PICT yes |
| circle-d | circle (diameter) centre (2", 2") radius 1" |  | by diameter, level drag | yes, PICT yes |
| circle-d-slant | circle (diameter) centre (1.5", 1.5") radius 0.707031" | circle-d | slanting drag | yes, PICT yes |
| circle-r | circle (radius) centre (2", 2") radius 1" | circle-d | the same circle from its centre | yes, PICT yes |
| circle-r-down | circle (radius) centre (2", 2") radius 1" | circle-r | dragged down, not right | yes, PICT yes |
| oval | oval at (1", 1") size 2" x 1" | rect |  | yes, PICT yes |
| oval-tall | oval at (1", 1") size 1" x 2" | oval |  | yes, PICT yes |

## Arcs

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| arc-e-n | arc centre (2.5", 2.5") radius 1" from 90 sweep -90 (degrees clockwise from the top) |  | quarter, right to top | yes, PICT yes |
| arc-n-w | arc centre (2.5", 2.5") radius 1" from 0 sweep -90 (degrees clockwise from the top) | arc-e-n | quarter, top to left | yes, PICT yes |
| arc-w-s | arc centre (2.5", 2.5") radius 1" from 270 sweep -90 (degrees clockwise from the top) | arc-e-n | quarter, left to bottom | yes, PICT yes |
| arc-s-e | arc centre (2.5", 2.5") radius 1" from 180 sweep -90 (degrees clockwise from the top) | arc-e-n | quarter, bottom to right | yes, PICT yes |
| arc-n-e | arc centre (2.5", 2.5") radius 1" from 0 sweep 90 (degrees clockwise from the top) | arc-e-n | quarter, top to right: the same arc as arc-e-n, drawn the other way | yes, PICT yes |
| arc-half | arc centre (2.5", 2.5") radius 1" from 90 sweep -180 (degrees clockwise from the top) | arc-e-n | longer or shorter | yes, PICT yes |
| arc-270 | arc centre (2.5", 2.5") radius 1" from 90 sweep -270 (degrees clockwise from the top) | arc-e-n | longer or shorter | yes, PICT yes |
| arc-45 | arc centre (2.5", 2.5") radius 1" from 90 sweep -44 (degrees clockwise from the top) | arc-e-n | longer or shorter | yes, PICT yes |
| arc-across-zero | arc centre (2.5", 2.5") radius 0.970703" from 135 sweep -89 (degrees clockwise from the top) | arc-e-n | from below the level to above it | yes, PICT yes |
| arc-3pt | arc (3 points) centre (1.99805", 1.99805") radius 0.998047" from 270 sweep 180 (degrees clockwise from the top) | arc-half | through three points: another object type | yes, PICT yes |

## Polygons and curves

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| triangle | line or polygon points (1", 1"), (3", 1"), (2", 2"), (1", 1") |  |  | yes, PICT yes |
| polygon-5 | line or polygon points (2", 1"), (3", 2"), (2.5", 3"), (1.5", 3"), (1", 2"), (2", 1") | triangle | five corners | yes, PICT yes |
| polygon-crossed | line or polygon points (1", 1"), (2", 2"), (3", 1"), (4", 2"), (1", 1") | triangle | four corners, crossing itself; double-clicking the last corner always closes the shape | yes, PICT yes |
| free | free entry points (1", 2"), (1.125", 1.875"), (1.25", 1.76367"), (1.375", 1.65234"), (1.5", 1.58203"), (1.75", 1.5"), (1.875", 1.51367"), (2", 1.54102"), (2.25", 1.69336"), (2.375", 1.80469"), (2.5", 1.92969"), (2.75", 2.17969"), (3", 2.375"), (3.125", 2.44336"), (3.375", 2.5"), (3.625", 2.42969"), (3.75", 2.3457"), (3.875", 2.25"), (1", 2") |  | Free Entry, a wave | yes, PICT yes |
| smooth-closed | smoothed polygon points (1", 1"), (3", 1"), (1", 2"), (1", 1") | flip-none | Edit > Reshape > Smooth | yes, PICT yes |
| smooth-crossed | smoothed polygon points (1", 1"), (2", 3"), (3", 1"), (4", 3"), (1", 1") | unsmooth | Smooth | yes, PICT yes |
| unsmooth | line or polygon points (1", 1"), (2", 3"), (3", 1"), (4", 3"), (1", 1") | smooth-crossed | smoothed, then Unsmooth | yes, PICT yes |
| smooth-free | free entry points (1", 2"), (1.125", 1.87695"), (1.25", 1.76367"), (1.375", 1.66211"), (1.53125", 1.57812"), (1.71875", 1.52344"), (1.875", 1.51562"), (2.03125", 1.57227"), (2.21875", 1.68164"), (2.375", 1.80664"), (2.5", 1.92969"), (2.65625", 2.08203"), (2.84375", 2.25195"), (3", 2.37109"), (3.15625", 2.43945"), (3.34375", 2.48047"), (3.53125", 2.45312"), (3.71875", 2.35547"), (3.60352", 2.25195"), (2.91602", 2.16602"), (1.95898", 2.08398"), (1", 2") |  | another wave, Smooth | yes, PICT yes |
| poly-corner-dragged | line or polygon points (1", 1"), (4", 0.5"), (2", 2"), (1", 1") | triangle | one corner pulled | yes, PICT yes |
| poly-split-handle | line or polygon points (1", 1"), (3.9375", 1"), (2.97852", 1.04297"), (2", 3"), (1", 1") |  | Split Poly Handle on the corner at 3", 1", then that corner pulled | yes, PICT yes |

## Line and fill looks

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| rect-dash | rectangle dashed at (1", 1") size 2" x 1" | rect | line of the Line menu | yes, PICT yes |
| rect-w2 | rectangle weight 2 ink 32 fill 4 at (1", 1") size 2" x 1" | rect | line of the Line menu | yes, PICT yes |
| rect-w3 | rectangle weight 3 ink 32 fill 4 at (1", 1") size 2" x 1" | rect | line of the Line menu | yes, PICT yes |
| rect-w4 | rectangle weight 4 ink 32 fill 4 at (1", 1") size 2" x 1" | rect | line of the Line menu | yes, PICT yes |
| rect-w5 | rectangle weight 5 ink 32 fill 4 at (1", 1") size 2" x 1" | rect | line of the Line menu | yes, PICT yes |
| rect-w6 | rectangle weight 6 ink 32 fill 4 at (1", 1") size 2" x 1" | rect | line of the Line menu | yes, PICT yes |
| rect-w7 | rectangle weight 7 ink 32 fill 4 at (1", 1") size 2" x 1" | rect | line of the Line menu | yes, PICT yes |
| rect-w8 | rectangle weight 8 ink 32 fill 4 at (1", 1") size 2" x 1" | rect | line of the Line menu | yes, PICT yes |
| rect-w6-inside | rectangle weight 6 ink 32 fill 4 line inside at (1", 1") size 2" x 1" | rect-w6 | where the line sits | yes, PICT yes |
| rect-w6-outside | rectangle weight 6 ink 32 fill 4 line outside at (1", 1") size 2" x 1" | rect-w6 | where the line sits | yes, PICT yes |
| rect-fill-none | rectangle weight 1 ink 32 fill 0 at (1", 1") size 2" x 1" | rect | Fill > No: see-through | yes, PICT yes |
| rect-fill-white | rectangle at (1", 1") size 2" x 1" | rect | white chosen from the menu; the same object as rect | yes, PICT yes |
| rect-fill-gray-light | rectangle weight 1 ink 32 fill 12 at (1", 1") size 2" x 1" | rect | one fill each | yes, PICT yes |
| rect-fill-gray | rectangle weight 1 ink 32 fill 20 at (1", 1") size 2" x 1" | rect | one fill each | yes, PICT yes |
| rect-fill-black | rectangle weight 1 ink 32 fill 32 at (1", 1") size 2" x 1" | rect | one fill each | yes, PICT yes |
| rect-fill-slant | rectangle weight 1 ink 32 fill 6 at (1", 1") size 2" x 1" | rect | one fill each | yes, PICT yes |
| rect-fill-level | rectangle weight 1 ink 32 fill 30 at (1", 1") size 2" x 1" | rect | one fill each | yes, PICT yes |
| rect-fill-brick | rectangle weight 1 ink 32 fill 38 at (1", 1") size 2" x 1" | rect | one fill each | yes, PICT yes |
| rect-fill-last | rectangle weight 1 ink 32 fill 63 at (1", 1") size 2" x 1" | rect | one fill each | yes, PICT yes |
| fills-all | 64 objects |  | all fills except No: 16 across in the order of the menu from top to bottom, one row for each column of the menu (the first is white, drawn before any choice) | yes, PICT yes |
| oval-black | oval weight 1 ink 32 fill 32 at (1", 1") size 2" x 1" | oval | black fill | yes, PICT yes |
| circle-black | circle (diameter) weight 1 ink 32 fill 32 centre (2", 2") radius 1" | circle-d | black fill | yes, PICT yes |
| triangle-black | line or polygon weight 1 ink 32 fill 32 points (1", 1"), (3", 1"), (2", 2"), (1", 1") | triangle | black fill | yes, PICT yes |
| polygon-crossed-black | line or polygon weight 1 ink 32 fill 32 points (1", 1"), (2", 2"), (3", 1"), (4", 2"), (1", 1") | polygon-crossed | black fill | yes, PICT yes |
| arc-black | arc weight 1 ink 32 fill 32 centre (2.5", 2.5") radius 1" from 90 sweep -90 (degrees clockwise from the top) | arc-e-n | black fill, a pie slice | yes, PICT yes |
| ink-gray | rectangle weight 6 ink 20 fill 4 at (1", 1") size 2" x 1" | rect-w6 | line drawn in a pattern (Option key with the Fill menu) | yes, PICT yes |
| ink-slant | rectangle weight 8 ink 6 fill 4 at (1", 1") size 2" x 1" | rect-w8 | line drawn in a pattern (Option key with the Fill menu) | yes, PICT yes |
| ink-none | rectangle weight 6 ink 0 fill 4 at (1", 1") size 2" x 1" | rect-w6 | no line at all | yes, PICT yes |
| pattern-not-edited | rectangle weight 1 ink 32 fill 6 at (1", 1") size 2" x 1" |  |  | yes, PICT yes |
| pattern-edited | rectangle weight 1 ink 32 fill 6 at (1", 1") size 2" x 1" | pattern-not-edited | two dots of this fill changed with Edit Pattern: the old and new pattern follow the objects | yes, PICT yes |

## Text

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| text | text at (1", 2.10938") font 3 size 12 'Sample' |  | Geneva 12 | yes, PICT yes |
| text-moved | text at (3", 4.10938") font 3 size 12 'Sample' | text | elsewhere | yes, PICT yes |
| text-1-letter | text at (1", 2.10938") font 3 size 12 'S' | text | other characters | yes, PICT yes |
| text-signs | text at (1", 2.10938") font 3 size 12 '!"#$%&()\*+,-./:;<=>?@[]^_{\|}~' | text | other characters | yes, PICT yes |
| text-accents | text at (1", 2.10938") font 3 size 12 'éüñàøç©™' | text | other characters | yes, PICT yes |
| text-long | text at (1", 2.10938") font 3 size 12 'The quick brown fox jumps over the lazy dog, 0123456789, and then the fox goes home to bed.' | text | other characters | yes, PICT yes |
| text-lines | text at (1", 2.10938") font 3 size 12 'one\rtwo\rthree' | text | three lines | yes, PICT yes |
| text-size-9 | text at (1", 2.10938") font 3 size 9 'Sample' | text | size | yes, PICT yes |
| text-size-10 | text at (1", 2.10938") font 3 size 10 'Sample' | text | size | yes, PICT yes |
| text-size-14 | text at (1", 2.10938") font 3 size 14 'Sample' | text | size | yes, PICT yes |
| text-size-18 | text at (1", 2.10938") font 3 size 18 'Sample' | text | size | yes, PICT yes |
| text-size-24 | text at (1", 2.10938") font 3 size 24 'Sample' | text | size | yes, PICT yes |
| text-size-36 | text at (1", 2.10938") font 3 size 36 'Sample' | text | size | yes, PICT yes |
| text-size-48 | text at (1", 2.10938") font 3 size 48 'Sample' | text | size | yes, PICT yes |
| text-size-72 | text at (1", 2.10938") font 3 size 72 'Sample' | text | size | yes, PICT yes |
| text-chicago | text at (1", 2.10938") font 0 size 12 'Sample' | text | font | yes, PICT yes |
| text-courier | text at (1", 2.10938") font 22 size 12 'Sample' | text | font | yes, PICT yes |
| text-helvetica | text at (1", 2.10938") font 21 size 12 'Sample' | text | font | yes, PICT yes |
| text-monaco | text at (1", 2.10938") font 4 size 12 'Sample' | text | font | yes, PICT yes |
| text-new-york | text at (1", 2.10938") font 2 size 12 'Sample' | text | font | yes, PICT yes |
| text-palatino | text at (1", 2.10938") font 16 size 12 'Sample' | text | font | yes, PICT yes |
| text-symbol | text at (1", 2.10938") font 23 size 12 'Sample' | text | font | yes, PICT yes |
| text-times | text at (1", 2.10938") font 20 size 12 'Sample' | text | font | yes, PICT yes |
| text-zapf | text at (1", 2.10938") font 13 size 12 'Sample' | text | font | yes, PICT yes |
| text-bold | text at (1", 2.10938") font 3 size 12 bold 'Sample' | text | style | yes, PICT yes |
| text-italic | text at (1", 2.10938") font 3 size 12 italic 'Sample' | text | style | yes, PICT yes |
| text-underline | text at (1", 2.10938") font 3 size 12 underline 'Sample' | text | style | yes, PICT yes |
| text-hollow | text at (1", 2.10938") font 3 size 12 hollow 'Sample' | text | style | yes, PICT yes |
| text-shadow | text at (1", 2.10938") font 3 size 12 shadow 'Sample' | text | style | yes, PICT yes |
| text-bold-italic | text at (1", 2.10938") font 3 size 12 bold italic 'Sample' | text | style | yes, PICT yes |
| text-lines-center | text at (1", 2.10938") font 3 size 12 centred 'one\rtwo\rthree' | text-lines |  | yes, PICT yes |
| text-lines-right | text at (1", 2.10938") font 3 size 12 right 'one\rtwo\rthree' | text-lines |  | yes, PICT yes |
| text-lines-half | text at (1", 2.10938") font 3 size 12 1-1/2 spaced 'one\rtwo\rthree' | text-lines |  | yes, PICT yes |
| text-lines-double | text at (1", 2.10938") font 3 size 12 double spaced 'one\rtwo\rthree' | text-lines |  | yes, PICT yes |
| text-mixed-case | text at (1", 2.10938") font 3 size 12 'saMPle teXt' |  | as typed | yes, PICT yes |
| text-upper | text at (1", 2.10938") font 3 size 12 UPPERCASE 'saMPle teXt' | text-mixed-case | the menu changes what is shown, not what is stored | yes, PICT yes |
| text-lower | text at (1", 2.10938") font 3 size 12 lowercase 'saMPle teXt' | text-mixed-case | the menu changes what is shown, not what is stored | yes, PICT yes |
| text-title | text at (1", 2.10938") font 3 size 12 Title 'saMPle teXt' | text-mixed-case | the menu changes what is shown, not what is stored | yes, PICT yes |
| text-restyled | text at (1", 2.10938") font 3 size 24 bold 'Sample' | text | made bold and 24 point afterwards | yes, PICT yes |
| text-at-1-8in | text 1/8"=1' at (8' 0", 16' 10.5") font 3 size 12 'Sample' | text | at 1/8" = 1' | yes, PICT yes |
| text-scaled | text 1/8"=1' at (8' 0", 16' 10.5") font 3 size 12 'Sample' | text-at-1-8in | Edit > Scale Text; no difference | yes, PICT yes |
| text-unscaled | text 1/8"=1' unscaled at (8' 0", 16' 10.5") font 3 size 12 'Sample' | text-at-1-8in | Edit > Unscale Text | yes, PICT yes |

## Turned and mirrored

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| turn-0 | rectangle at (3", 2") size 2" x 1" |  |  | yes, PICT yes |
| turn-5 | rectangle turned 5 clockwise at (3", 2") size 2" x 1" | turn-0 | turned about its centre; the box is that of the turned shape, the real size stays | yes, PICT yes |
| turn-30 | rectangle turned 30 clockwise at (3", 2") size 2" x 1" | turn-0 | turned about its centre; the box is that of the turned shape, the real size stays | yes, PICT yes |
| turn-45 | rectangle turned 45 clockwise at (3", 2") size 2" x 1" | turn-0 | turned about its centre; the box is that of the turned shape, the real size stays | yes, PICT yes |
| turn-90 | rectangle turned 90 clockwise at (3", 2") size 2" x 1" | turn-0 | turned about its centre; the box is that of the turned shape, the real size stays | yes, PICT yes |
| turn-135 | rectangle turned 135 clockwise at (3", 2") size 2" x 1" | turn-0 | turned about its centre; the box is that of the turned shape, the real size stays | yes, PICT yes |
| turn-180 | rectangle turned 180 clockwise at (3", 2") size 2" x 1" | turn-0 | turned about its centre; the box is that of the turned shape, the real size stays | yes, PICT yes |
| turn-minus-30 | rectangle turned 330 clockwise at (3", 2") size 2" x 1" | turn-0 | turned about its centre; the box is that of the turned shape, the real size stays | yes, PICT yes |
| turn-back | rectangle at (3", 2") size 2" x 1" | turn-0 | turned by 30, then Rotate to Zero | yes, PICT yes |
| turn-triangle | line or polygon turned 30 clockwise points (3", 2"), (5", 2"), (3", 3"), (3", 2") |  | other kinds, turned | yes, PICT yes |
| turn-line | line or polygon turned 30 clockwise points (3", 2"), (5", 2") |  | other kinds, turned | yes, PICT yes |
| turn-dim | line or polygon dimension turned 30 clockwise points (3", 2"), (5", 2") |  | other kinds, turned | yes, PICT yes |
| turn-oval | oval turned 30 clockwise at (3", 2") size 2" x 1" |  | other kinds, turned | yes, PICT yes |
| turn-rrect | round rectangle turned 30 clockwise at (3", 2") size 2" x 1" corner radius 0.25" |  | other kinds, turned | yes, PICT yes |
| turn-arc | arc turned 30 clockwise centre (2.5", 2.5") radius 1" from 90 sweep -90 (degrees clockwise from the top) |  | other kinds, turned | yes, PICT yes |
| turn-text | text turned 90 clockwise at (3", 3.10938") font 3 size 12 'Sample' |  | other kinds, turned | yes, PICT yes |
| turn-mirrored | line or polygon mirrored turned 330 clockwise points (3", 2"), (5", 2"), (3", 3"), (3", 2") | turn-triangle | then mirrored | yes, PICT yes |
| mirrored-turn | line or polygon mirrored turned 30 clockwise points (3", 2"), (5", 2"), (3", 3"), (3", 2") | turn-mirrored | mirrored first, then turned | yes, PICT yes |
| flip-none | line or polygon points (1", 1"), (3", 1"), (1", 2"), (1", 1") |  |  | yes, PICT yes |
| flip-horizontal | line or polygon mirrored points (1", 1"), (3", 1"), (1", 2"), (1", 1") | flip-none | the points stay as drawn; upside down is mirrored and turned by 180 | yes, PICT yes |
| flip-vertical | line or polygon mirrored turned 180 clockwise points (1", 1"), (3", 1"), (1", 2"), (1", 1") | flip-none | the points stay as drawn; upside down is mirrored and turned by 180 | yes, PICT yes |
| flip-text | text mirrored at (1", 2.10938") font 3 size 12 'Sample' | text |  | yes, PICT yes |

## Things done to objects

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| edit-two | rectangle at (1", 1") size 1" x 1"; rectangle at (3", 1") size 1" x 1" |  | two squares | yes, PICT yes |
| edit-deleted | rectangle at (1", 1") size 1" x 1" | edit-two | the second one cleared: gone from the file | yes, PICT yes |
| edit-all-deleted |  | empty | both cleared | yes, PICT yes |
| edit-unselected | rectangle at (1", 1") size 1" x 1" |  | one square, not selected | yes, PICT yes |
| edit-duplicate | rectangle at (1", 1") size 1" x 1"; rectangle at (1.0625", 1.0625") size 1" x 1" | edit-unselected | Cmd-D | yes, PICT yes |
| edit-duplicate-moved | rectangle at (1", 1") size 1" x 1"; rectangle at (4.0625", 1.0625") size 1" x 1" | edit-duplicate | copy moved | yes, PICT yes |
| edit-pasted | rectangle at (1", 1") size 1" x 1"; rectangle at (1.0625", 1.0625") size 1" x 1" | edit-duplicate | copied and pasted instead | yes, PICT yes |
| edit-copy-over | rectangle at (1", 1") size 1" x 1"; rectangle at (1.0625", 1.0625") size 1" x 1"; rectangle at (1.125", 1.125") size 1" x 1" | edit-pasted | pasted twice | yes, PICT yes |
| edit-moved | rectangle at (2", 3") size 2" x 1" | rect | moved by one inch across and two down | yes, PICT yes |
| resize-by-handle | rectangle at (1", 1") size 3" x 2" | rect | lower right corner pulled | yes, PICT yes |
| stretched | rectangle at (1", 1") size 2" x 1" | edit-unselected | right side moved with the Stretch tool | yes, PICT yes |
| order-white-front | rectangle weight 1 ink 32 fill 32 at (1", 1") size 2" x 1"; rectangle at (2", 1.5") size 2" x 1.5" |  | a black and a white rectangle | yes, PICT yes |
| order-white-back | rectangle at (2", 1.5") size 2" x 1.5"; rectangle weight 1 ink 32 fill 32 at (1", 1") size 2" x 1" | order-white-front | white one sent to the back: the order in the file changes | yes, PICT yes |
| order-none-front | rectangle weight 1 ink 32 fill 32 at (1", 1") size 2" x 1"; rectangle weight 1 ink 32 fill 0 at (2", 1.5") size 2" x 1.5" | order-white-front | no fill in place of white | yes, PICT yes |
| locked | rectangle locked at (1", 1") size 2" x 1" | rect | Arrange > Lock | yes, PICT yes |
| unlocked-again | rectangle at (1", 1") size 2" x 1" | rect | locked, then unlocked | yes, PICT yes |
| align-none | rectangle at (1", 1") size 1" x 1"; rectangle at (3", 1.5") size 0.5" x 1.5" |  |  | yes, PICT yes |
| align-tops | rectangle at (1", 1") size 1" x 1"; rectangle at (3", 1") size 0.5" x 1.5" | align-none | Align Objects | yes, PICT yes |
| align-centres | rectangle at (1.75", 1") size 1" x 1"; rectangle at (2", 1.5") size 0.5" x 1.5" | align-none | Align Objects | yes, PICT yes |
| not-distributed | rectangle at (1", 1") size 1" x 1"; rectangle at (3", 2") size 0.5" x 0.5"; rectangle at (5", 1") size 0.25" x 0.25"; line or polygon points (1", 4"), (6", 4") |  |  | yes, PICT yes |
| distributed | rectangle at (2.5", 3.5") size 1" x 1"; rectangle at (2.75", 3.75") size 0.5" x 0.5"; rectangle at (2.875", 3.875") size 0.25" x 0.25"; line or polygon points (0.5", 4"), (5.5", 4") | not-distributed | Distribute on Line, then a click on the line at 3", 4": this put the middle of everything there, the line too | yes, PICT yes |
| reshape-round | round rectangle at (1", 1") size 2" x 1" corner radius 0.25" | rect | Round Corners | yes, PICT yes |
| reshape-square | rectangle at (1", 1") size 2" x 1" | rrect-p | Square Corners | yes, PICT yes |
| reshape-arc-to-circle | circle (radius) centre (2.5", 2.5") radius 1" | arc-e-n | Arc to Circle | yes, PICT yes |
| reshape-circle-to-arc | arc centre (2", 2") radius 1" from 0 sweep 90 (degrees clockwise from the top) | circle-d | Circle to Arc | yes, PICT yes |

## Groups

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| group-2 | group at (1", 1") size 3" x 1"; (rectangle at (1", 1") size 1" x 1"); (rectangle at (3", 1") size 1" x 1") | edit-two | two squares grouped | yes, PICT yes |
| group-undone | rectangle at (1", 1") size 1" x 1"; rectangle at (3", 1") size 1" x 1" | group-2 | then ungrouped | yes, PICT yes |
| group-3 | group at (1", 1") size 5" x 1"; (rectangle at (1", 1") size 1" x 1"); (rectangle at (3", 1") size 1" x 1"); (rectangle at (5", 1") size 1" x 1") | group-2 | three | yes, PICT yes |
| group-of-1 | group at (1", 1") size 1" x 1"; (rectangle at (1", 1") size 1" x 1") | edit-unselected | one square grouped | yes, PICT yes |
| group-2-and-loose | group at (1", 1") size 3" x 1"; (rectangle at (1", 1") size 1" x 1"); (rectangle at (3", 1") size 1" x 1"); rectangle at (5", 1") size 1" x 1" | group-3 | the third square stays outside: this pair shows where a group ends | yes, PICT yes |
| group-after-loose | rectangle at (1", 1") size 1" x 1"; rectangle at (3", 1") size 1" x 1"; group at (5", 1") size 1" x 1"; (rectangle at (5", 1") size 1" x 1") | group-2-and-loose | two loose squares, then a group of one | yes, PICT yes |
| group-loose-group | group at (1", 1") size 3" x 1"; (rectangle at (1", 1") size 1" x 1"); (rectangle at (3", 1") size 1" x 1"); rectangle at (1", 3") size 1" x 1"; rectangle at (3", 3") size 1" x 1"; rectangle at (5", 3") size 1" x 1" | group-2-and-loose | a group and three loose squares | yes, PICT yes |
| group-nested | group at (1", 1") size 5" x 1"; (group at (1", 1") size 3" x 1"); ((rectangle at (1", 1") size 1" x 1")); ((rectangle at (3", 1") size 1" x 1")); (rectangle at (5", 1") size 1" x 1") | group-3 | a group and a square, grouped | yes, PICT yes |
| group-mixed | group at (1", 1") size 4.26367" x 1.20312"; (rectangle at (1", 1") size 1" x 1"); (circle (diameter) centre (3.5", 1.5") radius 0.5"); (text at (5", 2.10938") font 3 size 12 'Ab') |  | square, circle and text | yes, PICT yes |
| group-moved | group at (2", 3") size 3" x 1"; (rectangle at (1", 1") size 1" x 1"); (rectangle at (3", 1") size 1" x 1") | group-2 | moved | yes, PICT yes |
| group-rotated | group turned 30 clockwise at (1", 1") size 3" x 1"; (rectangle at (1", 1") size 1" x 1"); (rectangle at (3", 1") size 1" x 1") | group-2 | turned: only the group has the angle, but the page boxes of its members are those of the turned ones | yes, PICT yes |
| group-mirrored | group mirrored at (1", 1") size 4" x 1"; (rectangle at (1", 1") size 1" x 1"); (line or polygon points (3", 1"), (5", 1"), (3", 2"), (3", 1")) |  | square and triangle, grouped and mirrored | yes, PICT yes |
| text-turned-group | group turned 45 clockwise at (1", 1") size 2.26367" x 2.20312"; (text at (3", 3.10938") font 3 size 12 'Ab'); (rectangle at (1", 1") size 1" x 1") |  | text and square, grouped and turned | yes, PICT yes |

## Scales

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| scale-1to1 | rectangle at (1", 1") size 2" x 1"; line or polygon dimension points (1", 3"), (3", 3") |  | rectangle and dimension line: the same mouse moves in every drawing of this part | yes, PICT yes |
| scale-10x | rectangle 10X at (0.1", 0.1") size 0.2" x 0.1"; line or polygon 10X dimension points (0.1", 0.3"), (0.3", 0.3") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-4x | rectangle 4X at (0.25", 0.25") size 0.5" x 0.25"; line or polygon 4X dimension points (0.25", 0.75"), (0.75", 0.75") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-2x | rectangle 2X at (0.5", 0.5") size 1" x 0.5"; line or polygon 2X dimension points (0.5", 1.5"), (1.5", 1.5") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-half | rectangle 1 to 2 at (2", 2") size 4" x 2"; line or polygon 1 to 2 dimension points (2", 6"), (6", 6") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-3in | rectangle 3"=1' at (4", 4") size 8" x 4"; line or polygon 3"=1' dimension points (4", 12"), (12", 12") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-1-1-2in | rectangle 1 1/2"=1' at (0' 8", 0' 8") size 1' 4" x 0' 8"; line or polygon 1 1/2"=1' dimension points (0' 8", 2' 0"), (2' 0", 2' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-1in | rectangle 1"=1' at (1' 0", 1' 0") size 2' 0" x 1' 0"; line or polygon 1"=1' dimension points (1' 0", 3' 0"), (3' 0", 3' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-3-4in | rectangle 3/4"=1' at (1' 4", 1' 4") size 2' 8" x 1' 4"; line or polygon 3/4"=1' dimension points (1' 4", 4' 0"), (4' 0", 4' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-1-2in | rectangle 1/2"=1' at (2' 0", 2' 0") size 4' 0" x 2' 0"; line or polygon 1/2"=1' dimension points (2' 0", 6' 0"), (6' 0", 6' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-1-4in | rectangle 1/4"=1' at (4' 0", 4' 0") size 8' 0" x 4' 0"; line or polygon 1/4"=1' dimension points (4' 0", 12' 0"), (12' 0", 12' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-1-8in | rectangle 1/8"=1' at (8' 0", 8' 0") size 16' 0" x 8' 0"; line or polygon 1/8"=1' dimension points (8' 0", 24' 0"), (24' 0", 24' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-10ft | rectangle 1"=10' at (10' 0", 10' 0") size 20' 0" x 10' 0"; line or polygon 1"=10' dimension points (10' 0", 30' 0"), (30' 0", 30' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-20ft | rectangle 1"=20' at (20' 0", 20' 0") size 40' 0" x 20' 0"; line or polygon 1"=20' dimension points (20' 0", 60' 0"), (60' 0", 60' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-30ft | rectangle 1"=30' at (30' 0", 30' 0") size 60' 0" x 30' 0"; line or polygon 1"=30' dimension points (30' 0", 90' 0"), (90' 0", 90' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-40ft | rectangle 1"=40' at (40' 0", 40' 0") size 80' 0" x 40' 0"; line or polygon 1"=40' dimension points (40' 0", 120' 0"), (120' 0", 120' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-50ft | rectangle 1"=50' at (50' 0", 50' 0") size 100' 0" x 50' 0"; line or polygon 1"=50' dimension points (50' 0", 150' 0"), (150' 0", 150' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-100ft | rectangle 1"=100' at (100' 0", 100' 0") size 200' 0" x 100' 0"; line or polygon 1"=100' dimension points (100' 0", 300' 0"), (300' 0", 300' 0") | scale-1to1 | Set Scale | yes, PICT yes |
| scale-1to1-shapes | line or polygon points (1", 1"), (3", 2"); line or polygon points (4", 1"), (6", 1"), (5", 2"), (4", 1"); circle (diameter) centre (1.5", 3.5") radius 0.5"; oval at (3", 3") size 1" x 0.5"; round rectangle at (5", 3") size 1" x 1" corner radius 0.25"; text at (1", 5.10938") font 3 size 12 'Ab' |  | line, triangle, circle, oval, round rectangle, text | yes, PICT yes |
| scale-1-4in-shapes | line or polygon 1/4"=1' points (4' 0", 4' 0"), (12' 0", 8' 0"); line or polygon 1/4"=1' points (16' 0", 4' 0"), (24' 0", 4' 0"), (20' 0", 8' 0"), (16' 0", 4' 0"); circle (diameter) 1/4"=1' centre (6' 0", 14' 0") radius 2' 0"; oval 1/4"=1' at (12' 0", 12' 0") size 4' 0" x 2' 0"; round rectangle 1/4"=1' at (20' 0", 12' 0") size 4' 0" x 4' 0" corner radius 1' 0"; text 1/4"=1' at (4' 0", 20' 5.25") font 3 size 12 'Ab' | scale-1to1-shapes | at 1/4" = 1' | yes, PICT yes |
| scale-changed | rectangle at (1", 1") size 2" x 1"; line or polygon dimension points (1", 3"), (3", 3") | scale-1to1 | scale changed to 1 to 2 afterwards: the objects keep their real size | yes, PICT yes |
| metric-1to1 | rectangle 1:1 at (25mm, 25mm) size 50mm x 25mm; line or polygon 1:1 dimension points (25mm, 75mm), (75mm, 75mm) | scale-1to1 | Metric | yes, PICT yes |
| metric-10to1 | rectangle 10:1 at (2.5mm, 2.5mm) size 5mm x 2.5mm; line or polygon 10:1 dimension points (2.5mm, 7.5mm), (7.5mm, 7.5mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-4to1 | rectangle 4:1 at (6.25mm, 6.25mm) size 12.75mm x 6.5mm; line or polygon 4:1 dimension points (6.25mm, 19mm), (19mm, 19mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-2to1 | rectangle 2:1 at (12.5mm, 12.5mm) size 25.5mm x 13mm; line or polygon 2:1 dimension points (12.5mm, 38mm), (38mm, 38mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to2 | rectangle 1:2 at (50mm, 50mm) size 100mm x 50mm; line or polygon 1:2 dimension points (50mm, 150mm), (150mm, 150mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to5 | rectangle 1:5 at (130mm, 130mm) size 250mm x 120mm; line or polygon 1:5 dimension points (130mm, 380mm), (380mm, 380mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to10 | rectangle 1:10 at (250mm, 250mm) size 500mm x 250mm; line or polygon 1:10 dimension points (250mm, 750mm), (750mm, 750mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to20 | rectangle 1:20 at (500mm, 500mm) size 1000mm x 500mm; line or polygon 1:20 dimension points (500mm, 1500mm), (1500mm, 1500mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to50 | rectangle 1:50 at (1300mm, 1300mm) size 2500mm x 1200mm; line or polygon 1:50 dimension points (1300mm, 3800mm), (3800mm, 3800mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to100 | rectangle 1:100 at (2500mm, 2500mm) size 5000mm x 2500mm; line or polygon 1:100 dimension points (2500mm, 7500mm), (7500mm, 7500mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to200 | rectangle 1:200 at (5000mm, 5000mm) size 10000mm x 5000mm; line or polygon 1:200 dimension points (5000mm, 15000mm), (15000mm, 15000mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to500 | rectangle 1:500 at (13000mm, 13000mm) size 25000mm x 12000mm; line or polygon 1:500 dimension points (13000mm, 38000mm), (38000mm, 38000mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to1000 | rectangle 1:1000 at (26000mm, 26000mm) size 50000mm x 24000mm; line or polygon 1:1000 dimension points (26000mm, 76000mm), (76000mm, 76000mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-1to2000 | rectangle 1:2000 at (50000mm, 50000mm) size 100000mm x 50000mm; line or polygon 1:2000 dimension points (50000mm, 150000mm), (150000mm, 150000mm) | metric-1to1 | Set Scale | yes, PICT yes |
| metric-converted | rectangle 1:1 position in units at (25.4mm, 25.4mm) size 50.8mm x 25.4mm; line or polygon 1:1 dimension position in units points (25.4mm, 76.2mm), (76.2mm, 76.2mm) | scale-1to1 | changed to Metric, then Edit > Convert Units | yes, PICT yes |
| decimal-in-1to1 | rectangle at (1", 1") size 2" x 1"; line or polygon dimension points (1", 3"), (3", 3") | scale-1to1 | sizes in decimal inches (Set Size Units): other stored units | yes, PICT yes |
| decimal-ft-1to1 | rectangle at (0.08', 0.08') size 0.16' x 0.08'; line or polygon dimension points (0.08', 0.24'), (0.24', 0.24') | scale-1to1 | sizes in decimal feet | yes, PICT yes |
| decimal-in-10x | rectangle 10X at (0.1", 0.1") size 0.2" x 0.1"; line or polygon 10X dimension points (0.1", 0.3"), (0.3", 0.3") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-4x | rectangle 4X at (0.25", 0.25") size 0.5" x 0.25"; line or polygon 4X dimension points (0.25", 0.75"), (0.75", 0.75") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-2x | rectangle 2X at (0.5", 0.5") size 1" x 0.5"; line or polygon 2X dimension points (0.5", 1.5"), (1.5", 1.5") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-half | rectangle 1 to 2 at (2", 2") size 4" x 2"; line or polygon 1 to 2 dimension points (2", 6"), (6", 6") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-3in | rectangle 3"=1' at (4", 4") size 8" x 4"; line or polygon 3"=1' dimension points (4", 12"), (12", 12") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-1-1-2in | rectangle 1 1/2"=1' at (8", 8") size 16" x 8"; line or polygon 1 1/2"=1' dimension points (8", 24"), (24", 24") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-1in | rectangle 1"=1' at (12", 12") size 24" x 12"; line or polygon 1"=1' dimension points (12", 36"), (36", 36") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-3-4in | rectangle 3/4"=1' at (16", 16") size 32" x 16"; line or polygon 3/4"=1' dimension points (16", 48"), (48", 48") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-1-2in | rectangle 1/2"=1' at (24", 24") size 48" x 24"; line or polygon 1/2"=1' dimension points (24", 72"), (72", 72") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-1-4in | rectangle 1/4"=1' at (48", 48") size 96" x 48"; line or polygon 1/4"=1' dimension points (48", 144"), (144", 144") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-1-8in | rectangle 1/8"=1' at (96", 96") size 192" x 96"; line or polygon 1/8"=1' dimension points (96", 288"), (288", 288") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-10ft | rectangle 1"=10' at (120", 120") size 240" x 120"; line or polygon 1"=10' dimension points (120", 360"), (360", 360") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-20ft | rectangle 1"=20' at (240", 240") size 480" x 240"; line or polygon 1"=20' dimension points (240", 720"), (720", 720") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-30ft | rectangle 1"=30' at (360", 360") size 720" x 360"; line or polygon 1"=30' dimension points (360", 1080"), (1080", 1080") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-40ft | rectangle 1"=40' at (480", 480") size 960" x 480"; line or polygon 1"=40' dimension points (480", 1440"), (1440", 1440") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-50ft | rectangle 1"=50' at (600", 600") size 1200" x 600"; line or polygon 1"=50' dimension points (600", 1800"), (1800", 1800") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-in-100ft | rectangle 1"=100' at (1200", 1200") size 2400" x 1200"; line or polygon 1"=100' dimension points (1200", 3600"), (3600", 3600") | decimal-in-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-10x | rectangle 10X at (0.008', 0.008') size 0.016' x 0.008'; line or polygon 10X dimension points (0.008', 0.024'), (0.024', 0.024') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-4x | rectangle 4X at (0.02125', 0.02125') size 0.04125' x 0.02'; line or polygon 4X dimension points (0.02125', 0.0625'), (0.0625', 0.0625') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-2x | rectangle 2X at (0.0425', 0.0425') size 0.0825' x 0.04'; line or polygon 2X dimension points (0.0425', 0.125'), (0.125', 0.125') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-half | rectangle 1 to 2 at (0.15', 0.15') size 0.35' x 0.2'; line or polygon 1 to 2 dimension points (0.15', 0.5'), (0.5', 0.5') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-3in | rectangle 3"=1' at (0.325', 0.325') size 0.675' x 0.35'; line or polygon 3"=1' dimension points (0.325', 1'), (1', 1') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-1-1-2in | rectangle 1 1/2"=1' at (0.65', 0.65') size 1.35' x 0.7'; line or polygon 1 1/2"=1' dimension points (0.65', 2'), (2', 2') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-1in | rectangle 1"=1' at (1', 1') size 2' x 1'; line or polygon 1"=1' dimension points (1', 3'), (3', 3') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-3-4in | rectangle 3/4"=1' at (1.3', 1.3') size 2.7' x 1.4'; line or polygon 3/4"=1' dimension points (1.3', 4'), (4', 4') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-1-2in | rectangle 1/2"=1' at (2', 2') size 4' x 2'; line or polygon 1/2"=1' dimension points (2', 6'), (6', 6') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-1-4in | rectangle 1/4"=1' at (4', 4') size 8' x 4'; line or polygon 1/4"=1' dimension points (4', 12'), (12', 12') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-1-8in | rectangle 1/8"=1' at (8', 8') size 16' x 8'; line or polygon 1/8"=1' dimension points (8', 24'), (24', 24') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-10ft | rectangle 1"=10' at (10', 10') size 20' x 10'; line or polygon 1"=10' dimension points (10', 30'), (30', 30') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-20ft | rectangle 1"=20' at (20', 20') size 40' x 20'; line or polygon 1"=20' dimension points (20', 60'), (60', 60') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-30ft | rectangle 1"=30' at (30', 30') size 60' x 30'; line or polygon 1"=30' dimension points (30', 90'), (90', 90') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-40ft | rectangle 1"=40' at (40', 40') size 80' x 40'; line or polygon 1"=40' dimension points (40', 120'), (120', 120') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-50ft | rectangle 1"=50' at (50', 50') size 100' x 50'; line or polygon 1"=50' dimension points (50', 150'), (150', 150') | decimal-ft-1to1 | Set Scale | yes, PICT yes |
| decimal-ft-100ft | rectangle 1"=100' at (100', 100') size 200' x 100'; line or polygon 1"=100' dimension points (100', 300'), (300', 300') | decimal-ft-1to1 | Set Scale | yes, PICT yes |

## Units, grid, view, sheet

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| units-decimal-inches | line or polygon 1/4"=1' dimension points (48", 48"), (160", 48") |  | dimension line at 1/4" = 1', Set Size Units | yes, PICT yes |
| units-decimal-feet-inches | line or polygon 1/4"=1' dimension points (48", 48"), (160", 48") |  | dimension line at 1/4" = 1', Set Size Units | yes, PICT yes |
| units-decimal-feet | line or polygon 1/4"=1' dimension points (4', 4'), (13.5', 4') |  | dimension line at 1/4" = 1', Set Size Units | yes, PICT yes |
| units-fraction-inches | line or polygon 1/4"=1' dimension points (4' 0", 4' 0"), (13' 4", 4' 0") |  | dimension line at 1/4" = 1', Set Size Units | yes, PICT yes |
| units-1-place | line or polygon 1/4"=1' dimension points (48", 48"), (160", 48") | units-decimal-feet-inches | one decimal place | yes, PICT yes |
| units-mm | line or polygon 1:20 dimension points (500mm, 500mm), (1700mm, 500mm) |  | dimension line at 1:20, Set Size Units | yes, PICT yes |
| units-cm | line or polygon 1:20 dimension points (500mm, 500mm), (1700mm, 500mm) |  | dimension line at 1:20, Set Size Units | yes, PICT yes |
| units-dm | line or polygon 1:20 dimension points (500mm, 500mm), (1700mm, 500mm) |  | dimension line at 1:20, Set Size Units | yes, PICT yes |
| units-m | line or polygon 1:20 dimension points (500mm, 500mm), (1700mm, 500mm) |  | dimension line at 1:20, Set Size Units | yes, PICT yes |
| grid-off | rectangle at (0.998047", 0.998047") size 2" x 1" | rect | snap off | yes, PICT yes |
| grid-off-free | line or polygon points (1.01172", 1.01367"), (2.98438", 1.98438") | grid-off | line with ends off the grid | yes, PICT yes |
| grid-lines-hidden | rectangle at (1", 1") size 2" x 1" | rect | a setting, not an object | yes, PICT yes |
| grid-quarter | rectangle at (1", 1") size 2" x 1" | rect | a setting, not an object | yes, PICT yes |
| rulers | rectangle at (1", 1") size 2" x 1" | rect | a setting, not an object | yes, PICT yes |
| zoom-out | rectangle at (1", 1") size 2" x 1" | rect | a setting, not an object | yes, PICT yes |
| zoom-in | rectangle at (1", 1") size 2" x 1" | rect | a setting, not an object | yes, PICT yes |
| size-2x1 | rectangle at (1", 1") size 2" x 1" | rect | Drawing Size, pages across x down | yes, PICT yes |
| size-1x2 | rectangle at (1", 1") size 2" x 1" | rect | Drawing Size, pages across x down | yes, PICT yes |
| size-6x5 | rectangle at (1", 1") size 2" x 1" | rect | Drawing Size, pages across x down | yes, PICT yes |
| size-2x2-far | rectangle at (10", 3") size 2" x 1" | rect | drawn on the second page | yes, PICT yes |

## Bigger

| file | what the reader finds in it | pair of | what it is | opened again |
|---|---|---|---|---|
| everything | 12 objects |  | a bit of everything | yes, PICT yes |
| many-240 | 240 objects |  | 240 squares, 1/16" steps down and across; copies of copies, so many lie on top of each other | yes, PICT yes |
