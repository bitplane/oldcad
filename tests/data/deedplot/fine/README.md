# DeedPlot 0.53: fine test files

Survey calls typed into David Perry Beiter's DeedPlot 0.53 for DOS (CAVE Inc., 1995; build `DPN021+0`, `DEEDPLT0.EXE`) by script, in DOSBox-X, and written with **W**. The program's built-in default user name `Sue Dough Nim` is in each header. Directions are degrees clockwise from north; distances are stored in feet. Unless the table says otherwise a file has title `PAIR`, start station `00` and one call to `01`, azimuth 90, 100 ft, no remarks, declination 0.

For each `NAME.PLT`:

- `NAME-calls.PRN`: the program's **D** report (original data and remarks), printed to LPT1 after reopening. CP437 text.
- `NAME-coords.PRN`: the **L** coordinate list (north, east), the same way.
- `pictures/NAME.png`: the file opened in a freshly started program; left the **D** screen (shows `NAME.PLT is present file.`), right the **M** screen map. The unregistered notice is drawn over the map. The map is scaled to fill the screen, so files that differ only in length (the single calls due east) give the same map, a line along the top edge.

## Files

| File | Contents (typed) | Pair of; what differs | Picture | Reopened |
| --- | --- | --- | --- | --- |
| BASE.PLT | `00` to `01`: direction `90`, distance `100` | the base of the one-call files | png | yes |
| AZ135.PLT | direction `135` | BASE: direction | png | yes |
| QD135.PLT | direction `s45e` (azimuth input mode): stored as 135 | AZ135: only the typed text | png | yes |
| QMODE.PLT | input mode Quadrants, `S45e`: stored as 135 | QD135: input mode (`Q` not `A`) | png | yes |
| QPAD.PLT | input mode Quadrants, keypad form `345`: stored as 135 | QMODE: typed form | png | yes |
| AZDEC.PLT | direction `30.258333333`: stored 30.25833 | BASE: direction | png | yes |
| AZDMS.PLT | direction `30/15/30` (degrees/minutes/seconds): stored 30.25833 | AZDEC: typed form | png | yes |
| AZ360.PLT | direction `360`: stored 360, not reduced to 0 | BASE: direction | png | yes |
| FRAC.PLT | direction `33.333`, distance `123.456` | BASE: both | png | yes |
| GRAD.PLT | input mode Gradians, `150`: **stored 150, not converted** | BASE: mode, direction | png | yes |
| MILS.PLT | input mode Mils, `90`: **stored 90, not converted** | BASE: mode only | png | yes |
| RAD.PLT | input mode Radians, `1.5707963`: **stored 1.570796, not converted** | BASE: mode, direction | png | yes |
| SEMI.PLT | input mode Semicircle, `135` | AZ135: mode | png | yes |
| SEMIW.PLT | input mode Semicircle, `-90`: stored 270 | SEMI: direction | png | yes |
| DECL10E.PLT | declination setting 10E: stored positions are at azimuth 100 | BASE: declination | png | yes |
| DECL10W.PLT | declination setting 10W: positions at 80 | DECL10E: sign | png | yes |
| RECALC.PLT | BASE reopened, declination set to 10E, recalculated, written: positions at 100, text still says 0 | BASE: line 3 only | png | yes |
| RECAL0.PLT | DECL10E reopened at declination 0, recalculated, written: positions at 90, text still says 10E | DECL10E: line 3 only | png | yes |
| FTDEC.PLT | distance `100.5` | BASE: distance | png | yes |
| FTIN.PLT | distance `100/6` feet/inches = 100.5 ft | FTDEC: typed form | png | yes |
| YDIN.PLT | `10/18` yards/inches = 30 ft | unit | png | yes |
| PLINK.PLT | `1/25` poles/links = 33 ft | unit | png | yes |
| CHLINK.PLT | `1/25` chains/links = 82.5 ft | unit | png | yes |
| UM.PLT | `100` metres = 328.0833 ft | BASE: unit | png | yes |
| UP.PLT | `100` poles = 1650 ft | BASE: unit | png | yes |
| UR.PLT | `100` ropes = 2000 ft | BASE: unit | png | yes |
| UG.PLT | `100` Gunter's chains = 6600 ft | BASE: unit | png | yes |
| UN.PLT | `100` New Mexico vara = 274.24 ft | BASE: unit | png | yes |
| UT.PLT | `100` Texas vara = 278 ft | BASE: unit | png | yes |
| UY.PLT | `100` yards = 300 ft | BASE: unit | png | yes |
| UU.PLT | `100` of a user unit of 6 ft = 600 ft | BASE: unit | png | yes |
| ZERO.PLT | distance `0`; the map says `Nothing to plot.` | BASE: distance | png | yes |
| NEGDIST.PLT | distance `-50` (program warns, stores -50 and draws backwards) | BASE: distance | png | yes |
| NEGXY.PLT | `270` 100, then `180` 100: negative east and north | BASE: quadrant of the plane | png | yes |
| BIG.PLT | distance `10000000`, stored `1E+07` | BASE: distance | png | yes |
| TINY.PLT | distance `0.001` | BASE: distance | png | yes |
| NOTITLE.PLT | empty title | BASE: title | png | yes |
| TITLENUM.PLT | title `40 acres`: line 2 reads `δ 040 acres`, no separator | BASE: title | png | yes |
| TITLEQ.PLT | title `Lot 5, "North" part` | BASE: title | png | yes |
| ACCENT.PLT | title `Café Peña` (CP437 bytes 0x82, 0xA4) | BASE: title | png | yes |
| REMQUOTE.PLT | call remark `Oak, "big" one` | BASE: remark | png | yes |
| LONGREM.PLT | call remark of 214 characters, one line | BASE: remark | png | yes |
| NAMED.PLT | TO station typed `PIN A` | BASE: station name | png | yes |
| STNQUOTE.PLT | TO station typed `A"B`: **the program cannot open its own file** (`Input past end of file`) | NAMED: name | png | **no** |
| PREFIXP.PLT | station prefix `P`: `P00`, `P01` | BASE: names | png | yes |
| PARCELS2.PLT | title `PARCEL ONE`, prefix A: A00, `90` 100, `0` 100. Second traverse, prefix B: from A00 `90` 200 to B03 (remark `Tie to parcel two`), `90` 50, `0` 50. No second title is asked for | two parcels in one file | png | yes |
| CLOPEN.PLT | title `CLOSURE`: `90` 100, `0` 100, `270` 100, `180` 90 (ends 10 ft short) | base of the closure files | png | yes |
| CLDECL.PLT | CLOPEN, **C**, adjustment declined, written | CLOPEN: nothing but the header time | png | yes |
| CLADJ.PLT | CLOPEN, **C**, adjusted (error in directions); program showed 2.6% of 390 and 0.22 acres | CLOPEN: line 3 of each record | png | yes |
| SIDEOPEN.PLT | CLOPEN's calls plus a side shot 02 to 05, `45` 50 | CLOPEN: one more call | png | yes |
| SIDEADJ.PLT | SIDEOPEN adjusted with 00 and 04 named, all stations on the loop; 2.3% of 440, 0.17 acres. The side shot spoils the result: 04 does not return to 00 | SIDEOPEN: line 3 | png | yes |
| ALL.PLT | title `BIT OF EVERYTHING`, start remark `Iron pin`. `n45e` 100 (`Stone wall`), `s45e` 50, `180` `100/6` (`Feet and inches`), `270` 30 m (`Metres`), `315` 40.5 ft, from 02 `45` 25 to 06 (`Side shot`), `30/15/30` 12.25 | bit of everything | png | yes |
| LOOP99.PLT | 99 calls of 10 ft, call i at azimuth i x 360/99 typed to 4 decimals: stations 00 to 99, a closed ring. **On reopening, the program lists and draws only 00 to 98**; station 99 is in the file | the size limit | png | yes, without station 99 |

## Other files

| File | Contents |
| --- | --- |
| MAP-BASE-9pin.PRN, MAP-ALL-9pin.PRN | **M** to the printer at 40 ft per inch, generic 9-pin driver, of BASE and ALL: `ESC @`, `ESC A 8` and 80 `ESC K` bands of 480 columns. It is a turned dump of the screen, with the unregistered notice and worm over the plot |
| settings/PDEFAULT.PLT | `PARAMTRS.PLT` as made at first start |
| settings/PSAVED.PLT | saved from **I** with nothing changed |
| settings/PDECL.PLT | with declination 10E |
| settings/PCOLOR.PLT | with colour blue 0, green 63, red 0 |
| settings/PQUADIN.PLT | with direction input Quadrants |
| settings/PPRN24.PLT, PSEIKO.PLT | with the 24-pin and Seikosha printers |

The files in `settings/` share the extension but are not drawings; the program reads one only under the name `PARAMTRS.PLT`.

## Not made

- Curves, arcs, circles, text placed on the map, colours, layers, line styles, symbols, 3D: the program has none. A drawing is a list of straight calls.
- An empty drawing: **W** with no data answers `Unknown data format` and leaves a file of 0 bytes, not kept.
- DXF or other vector exports: the program writes none. Its only outputs are PLT, the text reports and the printer raster.
- Deleted calls: there is no delete command (**T** throws out everything; `-` steps back one field while entering).
- A call list over 99 stations: not possible to reopen (LOOP99).
- Files of the companion program CAVEMAP1, which the help says DeedPlot reads: we do not have it.
