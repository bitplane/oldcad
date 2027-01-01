# CYCAS test drawings

We drew all of these for this purpose, in CYCAS 2.08, the public version for Linux. There are no names in them, and none of the program's samples, symbols or fonts.

| File | What it is |
|---|---|
| `NAME` | the drawing, as it was saved. CYCAS gives its files no ending |
| `NAME.eps` | the plan as strokes, at 1:100 on paper. One metre is 28.35 points, and the lowest point at the left is at 2,2. The program cuts it off at 576 points, so what's more than 20 m to the right is missing. Drawings with a plan like another's have none |
| `NAME.pov` | the 3D model for POV-Ray. x stays, y is the height, z is the plan's y. For 26 of the drawings with walls and solids |
| `300-workshop.ps` | the plan printed to a file, on A4 |
| `screen/NAME.png` | what the program shows, at 1:100. The pictures of the settings are there only where they look different |

In the pictures, 0,0 is at pixel 531,435, and one metre is 37.5 pixels. Each picture shows about 28 by 22 m.

The title in an EPS is the path of the file in the empty sandbox that the program ran in.

## Units

Metres, x to the right, y up, z for the height. Angles below are in degrees, counter-clockwise. Texts, pens and gaps are in millimetres on paper. Places were typed, so they're exact, unless it says "clicked".

Unless it says otherwise, pen 0 and line type 0, walls 0.30 thick and 2.50 high, material `Wall_white`, pen 2. A door is 1.01 wide and 2.01 high, from 0. A window is 1.01 wide and 1.26 high, from 1.00. Pens and line types are counted from 0, as in the files.

"= NAME" means that it's NAME with only the change that follows. Changed elements move to the end of the file.

## Lines and circles

| Drawing | What's in it |
|---|---|
| `01-empty` | nothing |
| `02-line` | a line 0,0 to 5,3 |
| `02-line-again` | `02-line` loaded and saved again. It's the same file, byte for byte |
| `03-line-pen` | = `02-line`, pen 3 |
| `04-line-style` | = `02-line`, line type 2 |
| `05-pens-styles` | pens 0 to 7 from x -10 to -6, at y 0 to -7. Line types 0 to 7 from x -4, at the same y, 6 to 9.5 long |
| `06-circles` | circles: centre -8,5 radius 2.5. Centre -2,5 radius 1. Through three points, centre 4,3.833. Arcs: centre -8,-3 radius 3 from 0 to 90. Through three points, centre 0.1,-2.1. Ellipses: centre 6,-2 radii 3 and 1. In a frame, centre -7.5,-8.5 radii 2.5 and 1.5. A curve 0,-9 2,-5 6,-11 8,-9 |
| `130-ellipse-arc` | a whole ellipse, centre -6,5, radii 2 and 1 |
| `131-ellipse-arc-turned` | the same, turned by 30 round 0,0 |
| `132-ellipse-arc-mirrored` | the same, mirrored at x 0 |
| `133-circles-turned`, `134-circles-mirrored` | `06-circles` turned by 30 round 0,0, and mirrored at x 0 |
| `135-circles-stretched` | `06-circles` stretched, x by 1.5 and y by 0.75 |
| `136-circle-tools` | = `06`, with a circle of radius 3 round -8,5, and the curve turned into 26 lines |
| `137-circle-cutting` | = `136`, the third circle cut at one point, so that it starts somewhere else. It's missing in the EPS, which has an arc from 166.87 to 166.87 there |
| `160-line-tools-before` | nine lines |
| `161-line-tools` | the same after Join, Join with a line, Join with an arc of 0.6, and a parallel line 0.4 below |
| `162-line-cutting` | more lines after that: parallel, square to another, a frame and one 0.3 round it, Erase, Attach, Extend, Delete part and Cut with |
| `165-n-polygon` | five equal sides, centre -4,2, radius 2.5, as five lines |
| `150-copies` | short lines, moved, copied, copied several times, in a row, and round a centre |
| `151-pen-line-altered` | = `150-copies`, the first line now has pen 4 and line type 3 |
| `152-guide-lines` | = `151`, with a guide line and a guide circle |
| `157-guide-lines-gone` | the same after `-GL`, which deletes them. The same as `151` |

## Walls

| Drawing | What's in it |
|---|---|
| `10-wall` | a wall by its middle line, 0,0 to 5,0 |
| `11-wall-thin` | = `10-wall`, 0.20 thick |
| `12-wall-high` | = `10-wall`, 2.80 high |
| `13-wall-raised` | = `10-wall`, base 0.50 |
| `14-wall-backwards` | = `10-wall`, drawn from 5,0 to 0,0 |
| `15-wall-corners` | the same wall, by its two opposite corners |
| `16-wall-side` | by its side 0,0 to 5,0, the body above it |
| `17-wall-angle` | = `10-wall`, 5 long at 30 degrees |
| `18-corner-loose` | `10-wall`, and 5,0 to 5,-4. Not joined |
| `19-corner-joined` | the same after Join, mitred |
| `20-corner-connected` | the same after Connect, All. The lines of the mitre are gone from the plan |
| `25-corner-separated` | = `20`, after Separate on both walls. The lines are back |
| `21-tee-loose` | `10-wall`, and one from its lower face at 2,-0.15 to 2,-3 |
| `22-tee-connected` | the same after Connect, All |
| `23-tee-middle` | the second wall starts at 2,0, inside the first |
| `24-cross` | the second wall from 2,2 to 2,-3 |
| `147-wall-tools-before` | six walls and a line at x 2 |
| `148-wall-tools` | the same after Join, Attach, Extend, a gap from -6 to -5 in the wall at y -5, and a cut without a gap at x -3 in the wall at y -7 |

## Doors and windows

| Drawing | What's in it |
|---|---|
| `34-door` | `10-wall` with a door from x 1.00 to 2.01, hinge at 1.00, opening upwards |
| `35-door-window` | and a window from x 3.00 to 4.01 |
| `36-wall-moved` | = `35`, the wall moved up by 2 |
| `37-wall-thinner` | = `35`, the upper corners moved down by 0.10. The door and the window are gone |
| `38-wall-longer`, `42-wall-shorter` | = `35`, the right end moved to 6.50, and to 3.50. The shorter one lost the window |
| `39-door-moved`, `41-window-moved` | = `35`, the door moved left by 0.50, the window right by 0.40 |
| `40-window-removed` | = `35`, Remove |
| `43-window-other` | = `35`, the window has sign 4 |
| `44-door-leaves` | doors with every choice of direction, outer side and hinge |
| `45-stops` | openings, doors and windows with stops 0.10 wide and 0.12 or 0.20 deep |
| `33-symbols` | every sign: openings 0 to 6 in the top wall, doors 0 to 6 in the middle one, windows 0 to 6 in the lowest |
| `140-door-window-mirrored`, `141-door-window-turned` | = `35`, mirrored at x 0, and turned by 30 round 0,0 |
| `142-door-window-stretched` | = `35`, Stretch in height only |
| `143-symbols-dissolved` | = `35`, the signs turned into lines |
| `144-wall-height-altered` | = `35`, wall from 0.50 to 3.50. The door still starts at 0 |
| `145-window-height-altered` | = `35`, another height for the window |
| `146-wall-deleted` | = `35`, the wall deleted. The same as `01-empty` |

## Text, rooms and patterns

| Drawing | What's in it |
|---|---|
| `50-text` | "Oak door" and "left" as two lines, "Right" set right, "Middle" centred, "wide words" justified to 8 m, "Up" at 90, "Slope 30" at 30, "Big" 11 mm high, "Broad" and "low" twice as wide, "Solid" |
| `60-room` | a room -10,5 to -6,8 |
| `61-room-corner` | an L: 0,0 6,0 6,3 2,3 2,5 0,5, area 22 |
| `62-room-inscribed` | and -10,-5 to -4,-1 with the name Hall, number 12, factor 0.97, showing everything |
| `63-room-added` | = `62`, with -4,-3 to -2,-1 added to the Hall |
| `64-room-subtract` | = `62`, with -6,-4 to -5,-3 taken away |
| `65-room-corner-moved` | = `62`, the corner -4,-1 moved to -2,-1 |
| `66-room-altered` | = `65`, name Barn, factor 0.9, floor 0.20, ceiling 3.20, and the text moved. The program shows a volume of 84.00 |
| `67-room-in-walls` | four walls with middle lines 0,0 6,0 6,4 0,4, and the room found by a click |
| `68-room-wall-moved` | = `67`, all corners at the right moved by 1, the room's too |
| `69-room-switches` | three rooms that show only the name, only the number, only the volume |
| `90-pattern-1-line` | lines at 30 degrees, 0.25 apart, in -10,5 to -6,8 |
| `91-patterns` | and two sets of lines, 0 degrees 0.50 apart and 60 degrees 0.25 apart. Points at 15 degrees, 0.40 apart. A colour, 0.8 0.4 0.1 |
| `92-pattern-holes` | = `91`, with a hole -9,6 to -7,7 |
| `93-pattern-altered` | = `91`, the first with another angle, spacing 0.40, and origin -9.9,5.1 |
| `94-pattern-dissolved` | = `91`, the first turned into lines |

## Dimensions

| Drawing | What's in it |
|---|---|
| `70-dims` | a wall -10,5 to -4,5. A chain with 3.50 and 2.50 above it, and the thickness at the left |
| `71-dim-angle` | and one at 30 degrees, 4.619 long |
| `72-dim-auto` | the wall, with a chain by Auto |
| `73-dims-round` | radius and diameter of a circle at -6,-3 with radius 2. Heights +2.50 and -1.00. An angle of 0 degrees at 5,-3, made by mistake |
| `74-dims-wall-longer` | = `70`, the right end of the wall moved by 1. The chain followed |
| `75-dims-wall-moved` | = `70`, the left end moved by 1. The chain stayed |
| `76-dims-altered` | = `70`, the figure 3.50 replaced by 3.55, a second figure 2.10 below it, and the figure 2.50 moved up by 0.50 |
| `77-dims-points` | = `70`, the middle point taken out |
| `78-dim-unlinked` | = `70` without the thickness, and with "Link to elements" off |
| `79-dim-unlinked-longer` | = `78`, the wall longer by 1. The chain stayed |
| `83-dim-original` | = `76`, after Original on the left figure. The second figure stayed |
| `80-dim-styles` | 3.527 and 5.473 in all twelve ways of writing, from the top at y 10 down. At the right, other end marks and gaps |
| `81-dim-figure-moved` | = `80`, some figures moved |
| `82-dim-angles` | two lines from 2,-3 with their angle, 63.43 degrees, and an angle of 270 at -6,-3 |
| `154-text-dims` | = `70`, and the text "Oak door" at -10,-2 |
| `155-text-dims-stretched` | = `154`, Stretch by 1.5, 2 and 1.2 in height |

## Solids, camera and light

| Drawing | What's in it |
|---|---|
| `101-line-3d` | a line -10,8,0 to -7,8,2 |
| `100-solids` | and a flat triangle at height 1, a prism with four corners 1.20 high, a cuboid 3 x 1.5 x 2, a tube with 8 sides, radius 1 and 3 high |
| `102-gable` | the line, and a gable wall -10,4 to -4,4.3, 2.50 high, ridge at 4.50 |
| `103-units` | and a ceiling 0.20 thick, a beam 0.20 x 0.30, a pillar 0.40 x 0.60, a round pillar of radius 0.25 with 12 sides |
| `104-stair` | a stairway of 6 steps from -10,5 to -6,5, 1.00 wide, steps 0.05 thick, 1.20 high, with its line and arrow, and two loose lines to click on, -10,5 to -6,5 and 0,-3 to 3,0 |
| `105-stairs` | and a second one from 0,-3 to 3,0 |
| `106-window-profile` | `35` with a frame of 0.08 in the window, two uprights, one bar across, and panes |
| `110-camera` | = `100`, camera at -2,-8,1.6 to 0,5,1 with 60 degrees |
| `111-camera-angle` | = `110`, 40 degrees |
| `112-light` | = `110`, a lamp at -6,-2,4 |
| `113-two-cameras`, `114-camera-changed` | = `112`, a second camera at 8,-6,5. In use: the second, then the first |
| `115-spotlight` | = `110`, a spotlight from -6,-2,4 to -3,3,0, colour 0.9 0.5 0.2, 35 degrees, no shadow |
| `116-hidden-stored` | = `110`, the perspective without hidden lines, stored as lines |
| `117-wire-stored` | = `110`, a wire view from a corner, stored as lines |
| `118-material` | a cuboid with a material of ours, `Test_oak`. The file has only the name |
| `119-material-altered` | = `118`, `Plastic_black` |

## Symbols and groups

| Drawing | What's in it |
|---|---|
| `own-sign` | a symbol file of ours: a box 2 x 1 with a diagonal, a short line and the text "Top" |
| `120-symbol` | it placed at -8,5 |
| `121-symbol-turned` | and again at 0,5, turned by 30 |
| `122-ungrouped` | = `121`, one line taken out of the group |
| `123-symbol-mirrored` | = `120`, mirrored. The text stays readable and is set right |
| `124-symbol-stretched` | = `120`, x by 2, y by 1.5. The text is twice as big |
| `153-clip-pasted` | `35` with a copy pasted 6 to the left and 3 up |

## Settings

All of these are `02-line` with one setting changed, except 192 and 193.

| Drawing | What was changed |
|---|---|
| `170-scale-50` | scale 1:50 |
| `171-pen-changed` | pen 2: name "Thick", width and colour |
| `172-line-type` | line type 2: name "Three", three sections |
| `173-view-1` to `177-view-5` | the five switches of the View page, from the top |
| `178-dim-move-figures` | "Move figures" off |
| `179-input-figure`, `180-input-angle` | typing in millimetres, and in radians |
| `181-room-units` | area in "sq", volume in "cube", both with their units changed |
| `182-print-landscape`, `183-print-paper`, `186-print-bw` | sideways. Paper 18 x 24 cm at 1:50 with other margins. Black and white |
| `184-background`, `185-active-colour` | two colours of the screen |
| `187-snap-size`, `188-snap-points` | snap size 12. Crossings and circle centres off |
| `189-filter` | the filter for choosing: pen and line type, both 2 |
| `190-layer-name`, `191-layer-back` | the layer is called "Ground", and is a background layer |
| `192-saved-in-side-view`, `193-saved-in-corner-view` | `110-camera`, saved while the view from the south, and from the north-east, was on the screen |
| `200-render-save` to `207-render-ambient` | the ray tracer: keep the picture, format, size, quality, antialiasing, sky, clouds, ambient light |

## A whole building

**`300-workshop`.** A garden workshop, 8.30 x 5.30 outside, as a practice piece.

- Long walls 0.30, middle lines at y -2.50 and 2.50 from x -3.85 to 3.85, 2.40 high
- Gable walls 0.30 at x 4 and -4, 2.40 high, and 1.60 more at the ridge. Material `Wood_dark`
- Inner wall 0.12 at x 1, with a door. All walls connected
- Front door from x -2.80 to -1.79. Windows from 1.90 to 2.91 in front, and -2.50 to -1.49 at the back
- Rooms Workshop, 22.51 QM, and Store, 13.11 QM
- A chain of five dimensions and 8.30 in front, 5.30 at the left
- Two halves of a roof, 0.15 thick, from height 2.16 at y -3.05 and 3.05 to 4.00 at y 0
- A camera at 9,-9,2.2 to 0,0,1.6 with 75 degrees, and a spotlight at 3,-10,9 to 0,0,1

**`301-workshop-hidden`.** The same, with the perspective without hidden lines stored as lines over the plan.

## A roof over a side door

Four stages of one drawing. Each has what the one before it has, with one part changed or added. It's a practice piece, not a building plan.

| Drawing | What's in it |
|---|---|
| `porch-roof-flat` | the house and the porch, the roof lying flat |
| `porch-roof-slate` | = `porch-roof-flat`, the roof's four corners at the wall moved up by 0.80. That's 4 in 12, and it runs into the sill of the upper window |
| `porch-roof-metal` | = `porch-roof-flat`, seven ribs on the roof, the corners at the wall and the ribs' too moved up by 0.60, 3 in 12, and then a strip on the wall |
| `porch-roof` | = `porch-roof-metal`, the side view without hidden lines stored beside the plan, six dimensions and a camera |

The first three were built and saved in one run, and `porch-roof` in another, all with the same steps. `porch-roof-metal` goes on from `porch-roof-flat` after loading it again. The scale is 1:100 in all of them.

The plans of the first two look the same, so `screen/NAME-side.png` shows each drawing from the right, after opening it again. In the first three, one metre is 156.6 pixels there, and the wall's foot is at pixel 570,808. `porch-roof-side.png` is smaller, because the camera is in it.

Walls, 0.30 thick, given by two opposite corners:

- Front, downstairs: -3.2,1.5 to 1.9,1.8, from 0, 2.70 high
- Front, upstairs: -3.2,1.5 to 2.2,1.8, from 2.70, 2.20 high
- Side, upstairs: 1.9,1.8 to 2.2,3.9, from 2.70, 2.20 high
- Side, downstairs: 1.9,1.5 to 2.2,3.9, from 0, 2.70 high

Openings, all with the outer side towards smaller y:

- Kitchen window, downstairs: x -2.70 to -1.70, from 1.00, 1.00 high
- Stair window, upstairs: x -0.45 to 0.45, 1.20 high. Its base is 0.45, counted from the foot of its wall, so it starts at 3.15
- Door, downstairs: x -0.45 to 0.45, from 0.17, 2.05 high, hinge at -0.45, opening inwards
- Both windows have a frame, one upright, one bar across, and panes, made by Profile

Cuboids, by two opposite corners x,y,z, in this order:

| What | From | To |
|---|---|---|
| Yard | -3.2,-1.4,-0.15 | 2.6,3.9,0 |
| Upper sill | -0.55,1.42,3.1 | 0.55,1.5,3.15 |
| Kitchen sill | -2.8,1.42,0.95 | -1.6,1.5,1 |
| Door leaf | -0.45,1.7,0.17 | 0.45,1.74,2.22 |
| Step | -0.7,0.5,0 | 0.7,1.5,0.17 |
| Post | -1.05,-0.68,0 | -0.91,-0.54,2.1 |
| Second post, a copy 1.96 to the right | 0.91,-0.68,0 | 1.05,-0.54,2.1 |
| Beam | -1.05,-0.68,2.1 | 1.05,-0.54,2.24 |
| Roof, before it was lifted | -1.2,-0.9,2.15 | 1.2,1.5,2.35 |
| First rib, before it was lifted. Seven in a row, 0.30 apart | -0.91,-0.9,2.35 | -0.89,1.5,2.37 |
| Strip | -1.2,1.48,2.95 | 1.2,1.5,3.07 |

In `porch-roof` there are also:

- The side view from the right, 56 lines in one group, moved by 5.1 to the right and 1.2 down. The foot of the wall is at 6.6,-1.2
- Level dimensions: 2.40 at y -2, from 4.2,-1.2 to 6.6,-1.2, and 2.40 at y -2, from -1.2,-0.9 to 1.2,-0.9
- Upright dimensions: 2.10 at x 3.85, from 3.85,-1.2 to 4.56,0.9. 0.60, written as 60, at x 3.85, from 4.2,1.15 to 6.6,1.75. 2.95 at x 7.6, from 6.6,-1.2 to 6.6,1.75. 3.10 at x 8.4, from 6.6,-1.2 to 6.6,1.9
- A camera at 4.5,-4.8,1.65 to -0.2,0.9,1.85 with 60 degrees

## Written by oldcad

The drawings in `written/` are from oldcad. CYCAS opened each one and saved it again, as `-kept`. It keeps every value, and only some leftover bytes after names differ.

- `KINDS`: lines, curves, texts, areas, hatches and dimensions of every kind.
- `HOUSE`: walls with doors and windows, a room, a roof, and solids.
- `DOORS`: 36 doors in six walls at three angles, each drawn in both directions. Every wall has a door for each side with its hinge at each end, and a double one for each side.
- `ADDED`: `300-workshop` with the inside wall half a metre further left, and a text and a dashed circle. On the screen the circle has no dashes, but it does in an EPS.
