# Dizzy road alignment test files

These are new, small survey jobs made with Paul Kunkel’s Dizzy and TDIZZY, dated July 1994, from the October 1994 archive. The original control points, sequence, PVI and superelevation inputs were typed from our own geometry. The ASC and CR5 files are the saved results from the appropriate executable. PL5, RD5 and RL are program exports. The tests use synthetic coordinates in consistent linear units. The files do not declare a coordinate system or unit.

Every directory has `reopened-dos.png`, taken after a DOSBox-X restart while running a new station query against a disposable copy of the saved data. Each has `reopened-plot.png`, drawn from a separate read of the saved native and export files. Dizzy’s own screen is textual. These plots show the actual geometry read from files, including separate plan panels for the exports. A device was not attached for the TDS or Geodimeter transfers.

## Bends and a paired comparison

| Directory | Contents | Reopen evidence |
| --- | --- | --- |
| base | `ROAD.ASC` contains #1–5 controls, #6–11 station queries, #12–18 TDS point-list nodes and #19 the RD5 starting point. `ROAD.SEQ` lines 2–3 follow a 100-unit east tangent, left quarter-circle of radius 40, then 100 north. Station origin 0. `ROAD.PVI` has stations 0, 100, 220 and 400, with a 40-unit parabolic curve centred at 100 and elevation break at 220. `ROAD.SUP` varies the right and left slopes independently. `ROAD.PL5` is direct-copy syntax. `ROAD.RD5` contains 220 units of grade records and both sets of cross slopes. `ROAD.RL` embeds four plan vertices. | Dizzy, plots, ROADOUT, GEO menu, GEO local file |
| transfer | `ROAD.PL5` re-exports the same work with **Y** for TDS File Transfer. `ROAD.ASC` is byte-identical to the base coordinate file, including IDs and elevations. Use the base SEQ, PVI and SUP with this folder when opening it in Dizzy. The direct syntax versus transfer syntax is the controlled difference. | Dizzy, plots |
| slope | Same inputs and queries as base except for one cell in `ROAD.SUP`. Right slope at 160 is 0.07 instead of 0.04. `ROAD.ASC` changes only the two expected elevations (#8 and #10). `ROAD.RD5` changes only the right-side transitions. The horizontal and PVI input files make this a self-contained source job. The identical direct PL5 is in base. | Dizzy, plots |

For base and slope, zero offsets were in use when the point list and road were exported. The station queries were run before export.

| ID | Station | Horizontal | Vertical | Base Z | Changed Z |
| ---: | ---: | --- | --- | ---: | ---: |
| 6 | 100 | 0 | 0 | 109.5 | 109.5 |
| 7 | 130 | 0 | 0 | 110 | 110 |
| 8 | 130 | `8+4/2` | `S` | 110.10 | 110.25 |
| 9 | 130 | `-10` | `S` | 109.70 | 109.70 |
| 10 | 130 | `-10` | `S(10)+.5` | 110.60 | 110.75 |
| 11 | 130 | `-10` | `-2%(20)+1` | 110.60 | 110.60 |

## Additional source jobs and exports

| Directory | Contents | Reopen evidence |
| --- | --- | --- |
| corner | `ANGLE.ASC` #1–3 are two 100-unit tangents, east then north. `ANGLE.SEQ` lines 1–2 use the forward path, starting at station 500, and line 4 reverses it. Interval zero with ten left produced #4–7, including two at station 600. IDs #8–10 are the direct `ANGLE.PL5` centreline, #11 starts `ANGLE.RD5`. `ANGLE.RL` contains stations 500, 600 and 700 and no radius. No PVI was used. The protection screenshot is from a separate disposable run. The fixture uses the preserved original controls. | Dizzy on the angle, reverse path, plots, point protection |
| major | `LOOP.ASC` and line 1 of `LOOP.SEQ` describe two 50-unit tangents joined by a 270° left curve of radius 50. The start and end have the same plan coordinates with distinct IDs. #1–5 are controls, #6–15 come from interval 50 plus breaks, #16–19 are `LOOP.PL5` nodes and #20 starts `LOOP.RD5`. `LOOP.RL` splits the long curve into two 135° pieces. No PVI was used. | Dizzy, plots |
| right | `RIGHT.ASC` and line 1 of `RIGHT.SEQ` traverse the base plan backwards with no PVI. #1–5 are the same controls, #6–9 are interval-zero points, #10–13 are `RIGHT.PL5` nodes and #14 starts `RIGHT.RD5`. The curve in `RIGHT.RL` has a positive radius of 40. | Dizzy, plots |
| drop | `DROP.ASC` and line 1 of `DROP.SEQ` describe a straight 100-unit east tangent. `DROP.PVI` runs from station 10 to 90 with a 5-unit drop at station 50. #1–2 are controls. #3–9 query stations 0, 10, 49, 50, 51, 90 and 100. #10–15 are `DROP.PL5` points, including duplicate XY with elevations 54 and 49. #16 starts the horizontal-only `DROP.RD5` produced after its profile warning. | Dizzy, plots, RD5 profile warning |
| ascii-gap | `GAP.ASC` has #7 and #9 as controls on a 100-unit east tangent and #10 generated at station 50. Line 1 of `GAP.SEQ` uses #7 and #9. The long label at #7 was truncated to 20 characters. `DIZZY.MT` is the exact working-file snapshot captured while re-importing the finished ASC, with implicit blank slots and trailing space. The reader reopens this temporary file. Dizzy normally regenerates it from the ASC on startup. | Dizzy, plots |
| field-sequential | `GAP.CR5` is a sequential binary coordinate file updated by TDIZZY. The seed contains #7 and #9, with a vacant slot #8. TDIZZY added #10 at station 75, #11–12 for `GAP.PL5` and #13 to start `GAP.RD5`. Line 1 of `GAP.SEQ` uses #7 and #9, and `GAP.RL` stores the two vertices. No PVI was used. | TDIZZY, plots, GEO local file |
| field-unordered | `DIAG.CR5` is a non-sequential binary coordinate file updated by TDIZZY. Seed records #19 then #7 are physically out of order. Line 1 of `DIAG.SEQ` traverses from #7 to #19 at station 12.5 with azimuth 36°52′11.6315″. `DIAG.PVI` gives a constant 4% rise across the baseline. #20 is station 32.5 at N1066, E1012, Z83. Nodes #21–22 are the direct `DIAG.PL5` and #23 starts `DIAG.RD5`. The road has an empty VR section although the point elevations are valid. `DIAG.RL` records absolute vertices and fractional start and end stations of 12.5 and 62.5. | TDIZZY, plots |

Reopen ASCII jobs with `DIZZY` and the full ASC filename. Reopen binary jobs with `TDIZZY` and the CR5 stem. Use the physical sequence lines and station origins given above. Make a copy first since either executable can modify the coordinates. The standalone reader and documented format checks are in the format notes.
