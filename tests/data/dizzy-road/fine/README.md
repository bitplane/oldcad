# One of each: Dizzy road files

Small jobs made with Paul Kunkel's Dizzy (`DIZZY.EXE`, 21 July 1994) and `TDIZZY.EXE`, from the October 1994 Simtel `DIZZY.ZIP`, in DOSBox-X. All coordinates are our own. They add to the earlier sets in the folder above and do not repeat them on purpose.

## How the files were made

- `SEQ`, `PVI`, `SUP` and `UNSORT.IN` are input text we wrote (Dizzy has no editor). It reads them unchanged.
- `ASC` is the program's own rewrite on exit of the control points we wrote, plus what it computed.
- `CR5`: Dizzy cannot create one, so a script wrote the 38-byte header (name `TESTJOB`) and control records; TDIZZY then added points and updated it.
- `RL`, `PL5` and `RD5` are program exports, made with offsets back at zero. `PL5` uses the direct form unless noted. Export nodes and the road start point are added to the coordinate file too.
- N is northing, E easting. `(a,b)` is (N,E). Controls are at elevation 100 unless said. Without a PVI new points have elevation -9999.

## Pictures

`pictures/NAME.png` was taken from copies after DOSBox-X was restarted: `TYPE` of the saved ASC (not for CR5), then the program opening that file. The default new point number shows that it read the saved points, and the station list that it worked on the same road. The program draws nothing, so mirrored or turned roads give the same station list and differ in the listing only. Every job opened again. `curve-full-circle` opens and computes correctly; only its RL export is wrong.

## Table

| Folder (file stem) | Contents | Pair of / differs | Picture |
| --- | --- | --- | --- |
| line-east (`EAST`) | Straight, (1000,1000) to E1100. Query station 50. | base | png |
| line-north (`NORTH`) | Straight to N1100. Station 50. | line-east: direction | png |
| line-3-4-5 (`SLANT`) | Straight to N1060 E1080, length 100. Station 50. | line-east: slant | png |
| line-start-station-1000 (`STA1000`) | line-east with first station 1000. Query 1050. | line-east: start station | png |
| polyline-open (`OPEN`) | `.1*4`: three 100 sides, east, north, west. Interval 0. | polyline-closed | png |
| polyline-closed (`CLOSED`) | `.1*4 1`: the same square closed, length 400. | polyline-open: one more id | png |
| arc-left (`ARCLEFT`) | Tangent 100 east, left quarter circle radius 50 (centre N1050 E1100), tangent 100 north. Interval 50, length 278.54. | base of the arc pairs | png |
| arc-right (`ARCRIGHT`) | Mirror: turns right, centre N950 E1100. | arc-left: turn | png |
| arc-short-90 (`SHORT90`) | `.1 -2 3`, radius 50, centre (1000,1000), from E1050 to N1050. Interval 25. | arc-long-270: sign of PT | png |
| arc-long-270 (`LONG270`) | `.1 -2 -3`, the 270° way. Interval 100, length 235.62. | arc-short-90 | png |
| arc-long-270-transfer (`LONGXFER`) | Same, PL5 written with TDS File Transfer = Y (`CR 9-10` form). | arc-long-270: PL5 syntax | png |
| arc-half-positive-pt (`HALFPOS`) | 180°, radius 50, from E1050 to E950, `.1 -2 3`: goes through N1050 (left). | arc-half-negative-pt: sign | png |
| arc-half-negative-pt (`HALFNEG`) | `.1 -2 -3`: goes through N950 (right). | arc-half-positive-pt | png |
| arc-half-from-other-end (`HALFREV`) | `.3 -2 1`: starts at E950, goes through N950 (left). | arc-half-positive-pt: direction of travel | png |
| arc-across-azimuth-zero (`AZZERO`) | Radius 100 right turn, heading 315° through 0° to 45°. Station 78.54 is at E900. |  | png |
| curve-reverse (`REVERSE`) | Left 90° radius 50, then right 90° radius 50 (PRC). |  | png |
| curve-compound (`COMPOUND`) | Left 90° radius 100, then left 90° radius 50 (PCC at N1100 E1100). |  | png |
| curve-full-circle (`CIRCLE`) | `.1 -2 -1`, radius 100, centre E1100, counterclockwise, length 628.32. **The RL is wrong** (middle vertex 90° round) and the PL5 has no centre. |  | png |
| seq-two-lines-and-note (`TWOLINES`) | arc-left with the sequence split over two lines, with `@` notes. Lines 2 to 3 picked. | arc-left: SEQ layout | png |
| seq-second-baseline (`SECOND`) | Two baselines in one SEQ. Line 2 picked: `.3 4`, north from (2000,2000). |  | png |
| seq-reversed (`REVERSED`) | `.5 4 -3 2 1`: arc-left travelled backwards. | arc-left: direction | png |
| offset-right-10 (`OFFRIGHT`) | line-east, horizontal offset 10, station 50: N990. | offset-left-10 | png |
| offset-left-10 (`OFFLEFT`) | Offset -10: N1010. | offset-right-10 | png |
| offset-expression-8+4div2 (`OFFEXPR`) | Offset typed `8+4/2`: same points as offset-right-10. | offset-right-10: same result | png |
| offset-right-10-on-arc (`OFFARC`) | arc-left, offset 10 (outside of the bend). | arc-left: offset | png |
| profile-grade (`GRADE`) | Road 200 east. PVI 100 to 110, one 5% grade. Stations 0,50,100,150,200. | profile-grade-break | png |
| profile-grade-break (`BREAK`) | 10% to station 100, then level. Z 100,106,110,110,110 at 0,60,100,140,200. | profile-crest-curve: curve length | png |
| profile-crest-curve (`CREST`) | Same with an 80 curve at 100: Z 109 at station 100. | profile-grade-break | png |
| profile-sag-curve (`SAG`) | PVIs 110, 100, 108 at 0, 100, 200, curve 80. | profile-crest-curve | png |
| profile-short-of-road (`PSHORT`) | PVI covers 50 to 150 only: elevation -9999 at 0 and 200. No RD5. |  | png |
| vertical-offset-plus-half (`VPLUS`) | profile-grade, vertical offset `.5`. | profile-grade | png |
| vertical-offset-minus-2pct (`VPERCENT`) | Offset 10 right, vertical `-2%`: 0.2 below grade. | profile-grade | png |
| super-crown-right (`CROWNR`) | SUP -0.02 both sides, offset 10, vertical `S`. | super-raised-right | png |
| super-raised-right (`TILTR`) | Right slope runs from -0.02 at 0 to 0.06 at 200. | super-crown-right: one SUP row | png |
| super-remote-grade (`REMOTE`) | Offset -13, vertical `S(-10)+.5`: 0.3 above centreline grade. |  | png |
| coords-negative (`NEGATIVE`) | Negative northing, easting and elevation. | line-east | png |
| coords-millions (`MILLIONS`) | N5412345.678, E1234567.891, Z1234.567. | line-east: size | png |
| coords-tiny (`TINY`) | Line 0.00123456 long, Z 0.00001, station 0.00061728. | line-east: size | png |
| point-numbers-high (`HIGHID`) | Points 9990 and 9995. New points follow. | line-east: numbers | png |
| text-long-and-empty (`LONGTEXT`) | Descriptions of 36 characters (cut to 20), empty, and with leading spaces. | line-east: text | png |
| text-accents-cp437 (`ACCENTS`) | CP437 descriptions: `Café über ß 45°`, `ÄÖÜ ç ñ`. | line-east: text | png |
| text-quotes-and-comma (`COMMATXT`) | `"IRON PIN" 5/8` and `PIN, CAPPED`. | line-east: text | png |
| point-overwritten (`OVERPT`) | Station 25 saved as point 3, then station 75 written over it with **O**. | line-east | png |
| untouched-rewrite (`UNTOUCH`) | Opened and saved with nothing computed. Points 3,7,12. Typed empty elevation comes back as 0. | records-out-of-order: input order | png |
| records-out-of-order (`UNSORT`) | The same three typed as 7,3,12 (`UNSORT.IN`, our input). **Saved without point 7.** | untouched-rewrite | png |
| many-points (`MANY`) | arc-left at interval 1: 287 points. | arc-left | png |
| everything (`ALL`) | Tangent, reverse curve radius 60, tangent; 4 PVIs with two curves; SUP both sides; offsets 12 then -12, vertical `S`; interval 50; all exports (PL5 = transfer form). |  | png |
| cr5-line (`CLINE`) | TDIZZY: line-east in CR5. | line-east: format | png |
| cr5-arc-left (`CARC`) | TDIZZY: arc-left, slots in number order. | cr5-arc-left-unordered | png |
| cr5-arc-left-unordered (`CARCFREE`) | Non-sequential file, controls stored 5,3,1,4,2. | cr5-arc-left: record order | png |
| cr5-profile-crest (`CCREST`) | TDIZZY: profile-crest-curve. | profile-crest-curve: format | png |
| cr5-offset-left-10 (`COFFLEFT`) | TDIZZY: offset-left-10. | offset-left-10: format | png |
| cr5-coords-negative (`CNEG`) | TDIZZY: coords-negative. | coords-negative: format | png |
| cr5-text-long-and-accents (`CTEXT`) | 17-byte descriptions, CP437. | text-accents-cp437: format | png |

## Not here

- Spirals, points on screen, layers, colours, text objects and symbols: the program has none.
- `ROADOUT` and `GEO` only send files down a serial line and write none.
- `DIZZY.MT`, the working file, is in `../ascii-gap/`.
- A right-hand full circle, and a positive PT equal to the PC, were not tried.

## Reader

`read_dizzy.py` reads all 277 native, input and export files here. Its points match the typed controls, and computed points agree with the sequence, profile and slopes to the rounding of the station labels. The one mismatch in plan lengths is the program's own full-circle `RL`. A full-circle `PL5` gives no centre.
