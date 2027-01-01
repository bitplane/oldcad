# HOME PLAN 3.1 (MS-DOS, 1997) test plans, finer set

Made by us in the shareware 3.1 (Chuck Herndon, Home Plan Software), run in DOSBox-X. The first plain set is in `..`; this one does not repeat it. .PLN is the only format the program writes: it has no export. `all-print.pcl` is the LaserJet print of `all.pln` (scale 2, 1/8 inch to the foot, high quality), `pictures/all-print.png` its raster; the print carries "Plan by: < Unregistered >", the .PLN files carry no name.

Each picture in `pictures/` is the screen after the program was started afresh and that file loaded (cross hairs off; the arrow is the cursor). USA plans were opened in USA mode, the `m...` plans in Metric mode. All 69 opened.

Positions are screen pixels, y down (1 px = 1 inch on the default 53 x 39 ft plan, 25 mm in Metric). "Centre" is (319,234); 8 ft is 96 px. Positions of lines, rectangles, doors, dimensions, figures and edits were typed and the files match them. Arc centre, angles and radius, text box widths and wall outlines are the program's own figures, read from the file and checked against the picture. "Pair" names the file to compare with; `../name` is in the first set.

| file | contents | pair and difference | records: kind (x1,y1,x2,y2) 'string' |
|---|---|---|---|
| linediag.pln | line 8 ft right, 6 ft up | ../line1: angle | 0 (319,234,415,162) |
| linerev.pln | line drawn from right to left, 8 ft | ../line1: direction | 0 (319,234,223,234) |
| line1in.pln | the shortest line: one 1 inch step | linerev: length | 0 (319,234,320,234) |
| lineodd.pln | line of 3 ft 1 in starting 7 in right, 5 in below the centre | - | 0 (326,239,363,239) |
| rectthk.pln | rectangle 8 x 4 ft, thick line | ../rect: line type | 3 (319,234,415,282) thick |
| rectdot.pln | the same, dotted | ../rect: line type | 3 (319,234,415,282) dotted |
| rectrev.pln | rectangle drawn from bottom right to top left | ../rect: corner order | 3 (319,234,223,186) |
| studwall.pln | framing, 8 ft x 6 in (studs seen end-on) | ../frame16: size | 7 (319,234,415,240) '16' |
| rectt8.pln | double-wall rectangle 8 x 4 ft, thickness 8 | ../rectdbl: thickness | 255 (319,234,415,282) '8' |
| circdot.pln | circle radius 36, dotted | ../circle: line type | 5 (319,234,36,36) dotted |
| circt8.pln | double circle radius 36, thickness 8 | ../circdbl: thickness | 254 (319,234,36,36) '8' |
| oval.pln | oval, radius 48 across and 24 down | ../circle: radii | 5 (319,234,48,24) |
| arcthk.pln | arc on an 8 ft chord (Alt+)), rim 3 ft up, thick | ../arc: line type | 241 (367,298,53,127) '80' thick |
| arcvert.pln | arc on a 6 ft upright chord, bulging right; runs through 0 degrees | - | 241 (335,234,245,115) '40' |
| arcdeep.pln | arc of more than half a circle, rim 8 ft up; passes 0 degrees | arcthk: rim | 241 (367,211,335,205) '53' |
| arcneg.pln | shallow arc near the top edge: its centre is above the screen (y negative) | - | 241 (367,-21,219,321) '62' |
| wallbox.pln | four Alt+W walls closing an 8 x 6 ft room, drawn clockwise, thickness 4 | ../walls: four walls | 237 (319,234,415,238) '319234 415234 319238 411238'; 237 (411,234,415,306) '415234 415306 411238 411302'; 237 (319,302,415,306) '415306 319306 411302 323302'; 237 (319,234,323,306) '319306 319234 323302 323234' |
| walls8.pln | two walls, right 8 ft and down 6 ft, thickness 8 | ../walls: thickness | 237 (319,234,415,242) '319234 415234 319242 407242'; 237 (407,234,415,306) '415234 415306 407242 407306' |
| wallccw.pln | two walls, right 8 ft then up 6 ft (counterclockwise) | ../walls: turn direction | 237 (319,234,415,238) '319234 415234 319238 419238'; 237 (415,162,419,234) '415234 415162 419238 419162' |
| doorlu.pln | 3 ft door hinged at centre, doorway left, opened up | ../door (right, up): direction | 242 (319,234,319,198) '6' |
| doorld.pln | 3 ft door hinged at centre, doorway left, opened down | ../door (right, up): direction | 242 (319,234,319,270) '8' |
| doorur.pln | 3 ft door hinged at centre, doorway up, opened right | ../door (right, up): direction | 242 (319,234,355,234) '4' |
| doorul.pln | 3 ft door hinged at centre, doorway up, opened left | ../door (right, up): direction | 242 (319,234,283,234) '2' |
| doordr.pln | 3 ft door hinged at centre, doorway down, opened right | ../door (right, up): direction | 242 (319,234,355,234) '3' |
| doordl.pln | 3 ft door hinged at centre, doorway down, opened left | ../door (right, up): direction | 242 (319,234,283,234) '1' |
| dimvert.pln | upright dimension 6 ft | ../dim: direction | 8 (319,234,319,306) |
| dimodd.pln | dimension 7 ft 5 in | ../dim: length | 8 (319,234,408,234) |
| dimrev.pln | dimension 8 ft drawn right to left | ../dim: direction | 8 (319,234,223,234) |
| textlong.pln | text typed 71 characters long: 70 are kept | ../text: length | 2 (103,228,523,234) 'ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789 abcdefghijklmnopqrstuvwxyz +++++' |
| textsym.pln | text of punctuation: #1 (A/B) 50% & 'x' = 2+3; @*?! [ok] | ../text: characters | 2 (319,228,516,234) '#1 (A/B) 50% & 'x' = 2+3; @*?! [ok]' |
| textnone.pln | a line, then the text command confirmed with nothing typed 3 ft below: an empty text is stored | - | 0 (319,234,415,234); 2 (319,264,319,270) |
| text2.pln | two texts, FIRST LINE and SECOND LINE, 2 ft apart (no multi-line text exists) | - | 2 (319,228,377,234) 'FIRST LINE'; 2 (319,252,384,258) 'SECOND LINE' |
| figall.pln | all 21 figures, 7 to a row 7 ft apart, rows 10 ft apart, in table order | - | 21 records |
| figturn2.pln | sofa turned half way (Tab twice) | ../sofa: turn | 53 (319,234,0,0) '1.0' |
| figturn3.pln | sofa turned three quarters (Tab 3 times) | ../sofa: turn | 54 (319,234,0,0) '1.0' |
| chairt1.pln | chair turned a quarter | sizefig/clonefig chair: turn | 67 (319,234,0,0) '1.0' |
| figbig.pln | chair, + pressed 5 times while placing: size 1.5 | figsmall: size | 66 (319,234,0,0) '1.5' |
| figsmall.pln | chair, - pressed 3 times: size 0.7 | figbig: size | 66 (319,234,0,0) '0.7' |
| sizefig.pln | chair placed, then enlarged with Select Element (+ 3 times; size became 1.2) | figbig: way of sizing | 66 (319,234,0,0) '1.2' |
| figcopy.pln | bath tub, then copied 5 ft down with Shift+Alt+F and Ctrl+Enter | figmove: copy/move | 86 (319,234,0,0) '1.0'; 86 (319,294,0,0) '1.0' |
| figmove.pln | bath tub, then moved 5 ft down with Shift+Alt+F and Shift+Enter | figcopy | 86 (319,294,0,0) '1.0' |
| clonefig.pln | chair cloned twice with =, 5 ft apart: the clones hold the offset from the first in x2 | figcopy: way of copying | 66 (319,234,0,0) '1.0'; 66 (379,234,60,0) '1.0'; 66 (439,234,120,0) '1.0' |
| clonearc.pln | arc cloned 5 ft down | ../arc: clone | 241 (367,298,53,127) '80'; 241 (367,358,53,127) '80' |
| moveel.pln | 8 ft line moved 3 ft down with Select Element (Shift+Enter) | ../line1: moved | 0 (319,270,415,270) |
| copyel.pln | 8 ft line copied 3 ft down with Select Element (Ctrl+Enter); byte-identical to ../clone | moveel: copy/move | 0 (319,234,415,234); 0 (319,270,415,270) |
| delel.pln | lines of 8 and 4 ft; the first deleted with Select Element: it is gone from the file. Same bytes as purge | redo: one deleted | 0 (319,282,367,282) |
| purge.pln | the same two lines; the first deleted in View/Purge (Home, Del) | delel: way of deleting | 0 (319,282,367,282) |
| undo.pln | two lines, then Alt+U: the second is not in the file | redo: Shift+Alt+U | 0 (319,234,415,234) |
| redo.pln | the same, then Shift+Alt+U | undo | 0 (319,234,415,234); 0 (319,282,367,282) |
| sizeel.pln | circle radius 36 enlarged with Select Element (+ 3 times; radius 44) | ../circle: size | 5 (319,234,44,44) |
| movepl.pln | the two lines moved with Move Plan 5 presses right and down (10 px a press) | redo: moved | 0 (369,284,465,284); 0 (369,332,417,332) |
| moveedge.pln | 8 x 4 ft rectangle pushed to the top left with Move Plan: it stops inside the screen | ../rect: moved | 3 (19,14,115,62) |
| grpmove.pln | two lines and a 2 ft square, moved 6 ft right and down with Select Group | - | 0 (391,306,487,306); 0 (391,354,439,354); 3 (439,354,463,378) |
| grpcopy.pln | two lines copied 9 ft down as a group | grpdel | 0 (319,234,415,234); 0 (319,282,367,282); 0 (319,342,415,342); 0 (319,390,367,390) |
| grpdel.pln | three lines; the first two deleted as a group | grpcopy | 0 (319,378,391,378) |
| revhmix.pln | door (right, up), text ABC, sofa turned 1/4 at (403,174); then Reverse Horiz | revvmix | 242 (320,234,320,198) '6'; 2 (302,264,320,270) 'ABC'; 52 (236,174,0,0) '1.0' |
| revvmix.pln | the same; then Reverse Vertical | revhmix | 242 (319,235,319,271) '7'; 2 (319,205,337,199) 'ABC'; 54 (403,295,0,0) '1.0' |
| revhfig.pln | chairs turned 0 and 1/4, then Reverse Horiz: turns become 2 and 1 | revvfig | 68 (236,174,0,0) '1.0'; 67 (236,294,0,0) '1.0' |
| revvfig.pln | the same, then Reverse Vertical: turns become 0 and 3 | revhfig | 66 (403,295,0,0) '1.0'; 69 (403,175,0,0) '1.0' |
| wallrevh.pln | two walls (as ../walls), then Reverse Horiz | ../walls: mirrored | 237 (320,234,224,238) '320234 224234 320238 228238'; 237 (228,234,224,306) '224234 224306 228238 228306' |
| size13.pln | 8 ft line on the plan two sizes up (160 x 118 ft) [header: size 13] | ../line1: plan size | 0 (319,234,415,234) |
| sizemax.pln | 8 ft of cursor on the largest plan (1547 x 1136 ft) [header: size 39] | ../line1: plan size | 0 (319,234,415,234) |
| mline.pln | Metric: line of 96 px (2400 mm at 25 mm a pixel) [header: size 11, metric] | ../line1: mode | 0 (319,234,415,234) |
| mrect.pln | Metric: double-wall rectangle 2400 x 1200 mm, thickness 4 [header: size 11, metric] | ../rectdbl: mode | 255 (319,234,415,282) '4' |
| mfig.pln | Metric: sofa [header: size 11, metric] | ../sofa: mode | 51 (319,234,0,0) '1.0' |
| mdoor.pln | Metric: door 1200 mm, doorway right, opened up [header: size 11, metric] | ../door: mode | 242 (319,234,319,186) '5' |
| msize13.pln | Metric: 96 px line, plan two sizes up [header: size 13, metric] | mline: plan size | 0 (319,234,415,234) |
| all.pln | a bit of everything: 4 walls, door, rectangle, circle, sofa, bath tub, text, dimension, arc, thick line | - | 13 records |
| many.pln | 200 lines of 1 ft: 8 columns 3 ft apart, 25 rows 1 ft apart, from (79,90) | - | 200 records |

## Seen while making them

- `copyel` is byte-identical to `../clone`, and `delel` to `purge`: two routes, same file. Deleted and undone elements are not kept.
- `textnone`, `undo`, `size13`, `sizemax`, `mline` and `msize13` show the same 8 ft (96 px) line in the drawing area: they differ in the header (size, mode, seen on the bottom line), in an element that was left out, or in an empty text, which draws nothing.
- Reverse Horiz and Reverse Vertical move figures correctly but change their quarter turns the wrong way round (`revhfig`, `revvfig`, `revhmix`, `revvmix`).
- Alt+( and Alt+) made the same arc from the same keys (the second file was the same bytes as `../arc`, so only one is kept).
- Draw order is file order; there is no front/back command.

## Not here

- Colours (a screen setting, not in the plan), layers, groups, symbols of one's own, hatching, fills, points, polylines, splines: the program has none.
- Accented and other non-ASCII text: Alt+number-pad codes were ignored when typing (possibly the emulator).
- Square footage stores nothing. F9 (feet or mm on screen) is not stored with the drawing elements.
- Negative x/y on an element's ends: the cursor and Move Plan stop at the screen's edge; only `arcneg` has a negative number.
- Kind 4 (in the sample PLAN2): no 3.1 command found that writes it.
