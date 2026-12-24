# Hulls from Hullform 3.28A for DOS

All drawn for these tests, by typing the numbers into the program. oldcad doesn't read them yet.

- `*.HUD`: the hulls, as the program saved them. All of them opened in it again.
- `*.OFF`: the program's own offsets for the builder, as text: points along each section. They show how its curves run.
- `*.PLT`: plots in HPGL. `NAME.PLT` is the plan, side and end view with 3 waterlines and 2 buttock lines.
- `screen/*.png`: the same three views on the program's screen.

Below, heights are upward from the waterline, as on the program's screen. **The files store them downward**, so 0.3 is `-.3000`. "Half width" is measured from the middle. Curves have a side control and a vertical control: 0 and 1 make a straight side with a corner, and 0 with a smaller number makes a curve.

**The first section in every file is the stem, seen from the side.** Its distances run forward from its position, not sideways. The ones with a flat front have a stem of zeros at -0.001.

| File | What is in it |
|---|---|
| `BOX.HUD` | A box, 4 m long, 1 m wide, from 0.3 to -0.2. Three lines: top edge, corner, middle of the bottom. Volume under water 0.8 m³ |
| `BOXFLOAT.HUD` | The same with a typed weight: 500 kg, centre of mass at 1.9 m and 0.05 m up |
| `BOXTONNE.HUD` | The same in metres and tonnes (unit 2) |
| `BOXFTLB.HUD` | A box of 10 x 3 x 2 ft, from 1.5 to -0.5, in feet and pounds (unit 3). 15 cubic feet under water |
| `BOXFTTON.HUD` | The same in feet and tons (unit 4). Its displacement, 0.429 tons, is saved as `.4` |
| `TROUGH.HUD` | Half a drum, 3 m long, radius 0.5 m, open at the top. Four lines, 30 degrees apart. Volume 1.179 m³ |
| `PUNT.HUD` | A flat-bottomed boat of 5 m, with both ends sloping up out of the water. Sections at 0, 1, 2.5, 4 and 5 |
| `DINGHY1.HUD` | A round-bilged boat of 3 m with a curved, leaning stem that reaches 0.3 m forward. Sections at 0, 0.5, 1, 1.75, 2.5 and 3 |
| `DING9.HUD` | `DINGHY1` cut into 9 even sections by the program |
| `DING60.HUD` | `DING9` cut into 60, the most it takes |
| `DINGFT.HUD` | `DINGHY1` converted to feet and pounds by the program. The height of the centre of mass was left in metres, which is the program's fault |
| `DING2X.HUD` | `DINGHY1` with all widths multiplied by 2. That doubles the reach of the stem too |
| `STEP.HUD` | A box with a step in its bottom: 0.1 m deep up to 2 m, 0.2 m deep from 2.001 to 4 m. Volume 0.6 m³ |
| `CAT.HUD` | A catamaran: five lines, and the stem on line 3 instead of the last. Lines 2 and 4 are exactly at height 0, and the program's displacement is wrong because of it |
| `CURVES.HUD` | Six sections with the same points and other controls. Below |
| `TWOLINES.HUD` | Only a top edge and a keel, with one curve between them. The controls are 0.5 and 0 |
| `SIXLINES.HUD` | `TWOLINES` with four lines put in between by the program. Six is the most it takes |
| `SKIFF3.HUD` | A rowing boat of 4.55 m, as three sections: stem, middle and stern |
| `SKIFF.HUD` | The same cut into 11 sections, with a typed weight of 220 kg |
| `CANOE3.HUD`, `CANOE.HUD` | A canoe of 4.85 m, pointed at both ends, as 3 and as 13 sections. Its last section has no width |

`CURVES.HUD` has points at 0.5, 0.3, at 0.4, 0 and at 0, -0.2 in every section after the stem:

| Section at | Side and vertical control, upper curve | Lower curve |
|---|---|---|
| 1 | 0, 1 | 0, 1 |
| 2 | 0, 0.5 | 0, 0.5 |
| 3 | 0.1, 0.5 | 0, 0.5 |
| 4 | -0.1, 0.5 | 0.05, 0 |
| 5 | 0, 0 | 0, 0 |
| 6 | 0, 1.2 | 0, -0.2 |

Other exports:

- `SKIFF-P.PLT`: `SKIFF` in perspective, turned by 35 degrees.
- `D1*.*` are all of `DINGHY1`. `D1ALL.PLT` is the three views with 4 waterlines, 2 buttock lines and 1 diagonal at 45 degrees. `D1PLAN.PLT`, `D1SIDE.PLT` and `D1END.PLT` are the views by themselves, and `D1PERS.PLT` is a perspective.
- `D1.WL`: half widths at three depths, 0, 0.05 and 0.1 m, at 7 places along the boat.
- `D1.TEK` is for a Tektronix 4010 plotter, and `D1.EPS`, `D1.IBM` and `D1.ITO` are for Epson, IBM and C. Itoh printers.

Version 3 has no DXF.
