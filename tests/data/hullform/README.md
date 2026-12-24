# Hulls from Hullform 3.28A for DOS

All drawn for these tests, by typing the numbers into the program. oldcad doesn't read them yet.

- `*.HUD`: the hulls, as the program saved them. All of them opened in it again.
- `*.OFF`: the program's own offsets for the builder, as text: points along each section. They show how its curves run.
- `*.PLT`: plots in HPGL. `NAME.PLT` is the plan, side and end view with 3 waterlines and 2 buttock lines, or 4 waterlines for the 12 ft boat.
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
| `BOAT3.HUD` | A rowing boat of 12 ft, in feet and pounds, as three sections: stem, middle and transom. Below |
| `BOAT12.HUD` | The same cut into 12 sections by the program, one at every foot |
| `ROWBOAT.HUD` | `BOAT12` with a wider and slightly deeper transom, and the lines smoothed up to it. The boat of the film |

`CURVES.HUD` has points at 0.5, 0.3, at 0.4, 0 and at 0, -0.2 in every section after the stem:

| Section at | Side and vertical control, upper curve | Lower curve |
|---|---|---|
| 1 | 0, 1 | 0, 1 |
| 2 | 0, 0.5 | 0, 0.5 |
| 3 | 0.1, 0.5 | 0, 0.5 |
| 4 | -0.1, 0.5 | 0.05, 0 |
| 5 | 0, 0 | 0, 0 |
| 6 | 0, 1.2 | 0, -0.2 |

## The rowing boat

`BOAT3.HUD` was typed as:

| Section at | Top edge | Low on the side | Keel |
|---|---|---|---|
| 0, the stem, forward and up | 1, 1.9 | 0.6, 0.6, vertical control 0.5 | 0, -0.3, control 0.5 |
| 6 ft, out and up | 2.2, 1.2 | 1.7, 0, control 0.5 | 0, -0.4, control 0.1 |
| 11 ft | 1.6, 1.4 | 1.2, 0.4, control 0.5 | 0, 0, control 0.1 |

All side controls are 0. Heights are from a level line near the bottom of the side, not from the water.

`BOAT12.HUD` is that after Re-section with uniform intervals and 12 sections. For `ROWBOAT.HUD`, the last section then got 1.4, 0.3 low on the side and 0, -0.1 at the keel. That left a kink. Smooth let go of sections 8 to 11 and took the whole new curve, for the distance and the height of line 2 and for the height of line 3. All three files carry a weight of 630 lb, with its middle 5.95 ft back and 1.1 ft up.

What the program says about them, in fresh water (1.0). **The weights are ours:** 150 lb for the boat and 160 lb for each person. So are the middles, from seats at 3, 5.5 and 9.5 ft. The rest is the program's. Pitch is bow up, and lengths are in feet.

| Aboard | Weight | Middle: back, up | Hull | Pitch | Volume, ft³ | Draught | Freeboard | Righting moment | GM | Wetted surface, ft² |
|---|---|---|---|---|---|---|---|---|---|---|
| nobody | 150 | 5.8, 0.4 | BOAT12 | 1.05° | 2.4 | 0.251 | 1.407 | 8.365 lb ft per degree | 3.195 | 18.431 |
| nobody | 150 | 5.8, 0.4 | ROWBOAT | 0.57° | 2.402 | 0.246 | 1.413 | 8.745 lb ft per degree | 3.34 | 19.608 |
| one, at 5.5 | 310 | 5.65, 0.9 | BOAT12 | 0.32° | 4.96 | 0.386 | 1.273 | 10.48 lb ft per degree | 1.937 | 24.79 |
| one, at 5.5 | 310 | 5.65, 0.9 | ROWBOAT | -0.22° | 4.96 | 0.383 | 1.282 | 11.289 lb ft per degree | 2.086 | 26.026 |
| two, at 5.5 and 9.5 | 470 | 6.96, 1.05 | BOAT12 | 3.28° | 7.521 | 0.455 | 1.246 | 12.488 lb ft per degree | 1.522 | 27.617 |
| two, at 5.5 and 9.5 | 470 | 6.96, 1.05 | ROWBOAT | 2.38° | 7.52 | 0.424 | 1.253 | 13.657 lb ft per degree | 1.665 | 28.6 |
| two, at 3.5 and 9.5 | 470 | 6.28, 1.05 | BOAT12 | 1.49° | 7.52 | 0.463 | 1.198 | 12.003 lb ft per degree | 1.463 | 28.744 |
| two, at 3.5 and 9.5 | 470 | 6.28, 1.05 | ROWBOAT | 0.74° | 7.52 | 0.451 | 1.208 | 13.277 lb ft per degree | 1.619 | 29.706 |
| three | 630 | 5.95, 1.1 | BOAT12 | 0.43° | 10.081 | 0.577 | 1.082 | 11.966 lb ft per degree | 1.088 | 31.99 |
| three | 630 | 5.95, 1.1 | ROWBOAT | -0.29° | 10.08 | 0.572 | 1.094 | 13.153 lb ft per degree | 1.196 | 32.873 |
| three, leaning 10° | 630 | 5.95, 1.1 | BOAT12 | 0.32° | 10.08 | 0.615 | 0.72 | 115.955 lb ft | 1.06 | 31.574 |
| three, leaning 10° | 630 | 5.95, 1.1 | ROWBOAT | -0.4° | 10.081 | 0.596 | 0.732 | 123.909 lb ft | 1.133 | 32.153 |

The freeboard is at the middle section, and on the low side when it leans.

- `ROWBOAT.OFF`: section offsets at half a foot. In feet, the program writes them as feet and inches: how far out, how high, and a number for the line the point is on or below.
- `BOAT3.PLT`, `BOAT12.PLT`, `ROWBOAT.PLT`: the three views, with 4 waterlines and 2 buttock lines. The level line is the program's current water: 0.4 ft in the first two, where it put it on opening them, and 0.157 ft in the last, after the leaning boat was floated.
- `ROWBOATP.PLT`: perspective, azimuth 35, viewing position 14 and 22.
- `screen/ROWBOAT-P.png` is the same view. `ROWBOAT-lean.png` is from the front, leaning 10°, with the red waterlines level. `ROWBOAT-kink.png` and `ROWBOAT-fair.png` are line 2 before and after smoothing. `ROWBOAT-figures.png` is a page of floating figures: two people, at 3.5 and 9.5 ft.

## Other exports

- `SKIFF-P.PLT`: `SKIFF` in perspective, turned by 35 degrees.
- `D1*.*` are all of `DINGHY1`. `D1ALL.PLT` is the three views with 4 waterlines, 2 buttock lines and 1 diagonal at 45 degrees. `D1PLAN.PLT`, `D1SIDE.PLT` and `D1END.PLT` are the views by themselves, and `D1PERS.PLT` is a perspective.
- `D1.WL`: half widths at three depths, 0, 0.05 and 0.1 m, at 7 places along the boat.
- `D1.TEK` is for a Tektronix 4010 plotter, and `D1.EPS`, `D1.IBM` and `D1.ITO` are for Epson, IBM and C. Itoh printers.

Version 3 has no DXF.
