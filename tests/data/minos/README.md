# Drawings from MINOS for Windows 2.2

All made for these tests, by hand and by scripts that click and type, in version 2.2 of 1998. oldcad doesn't read them yet. They were all opened in the program again after a restart.

- `*.ids`: drawings
- `*.clb`: libraries
- `*.igs`, `*.wrl`: IGES and VRML, written by the program from the drawing of the same name. See the end.
- `screen/*.png`: the program's screen after the file was opened again, without the menus

One step is 1 mm, unless it says otherwise. X, Y, Z. In the top view X runs down the picture and Y to the right. In the front view Y runs to the right and Z up. The computer's clock was set to 1 June 1999, so the dates in the files are not real.

What goes into a solid stays in the drawing as an object of its own, in front of the solid. It's named here only by the words "from" and "of". Lines are black, circles blue and curves green when they have no colour of their own.

"L shape" means 0,0 20,0 20,8 6,8 6,20 0,20 at height 0. "Bracket" is the L shape, pulled up by 12.

## Lines

| File | What is in it |
|---|---|
| `empty` | Nothing |
| `lines` | An open line 0,0,0 30,0,0 30,20,10. A closed shape 0,30,5 20,30,5 20,45,5 5,40,5. A circle round -20,15,20, radius 12. A curve with the control points -40,-40,0 -40,-20,0 -20,-20,0 -20,-30,10. A curve through 0,-40,0 10,-30,0 20,-40,5 30,-20,5. An arc from 40,-40,0 through 45,-30,0 to 40,-20,0. A point at -45,45,5. An endless line through -50,0,0 and -45,10,5 |
| `circle-top`, `circle-front` | A circle round 5,20,10, radius 10, lying flat and standing in the plane X = 5 |
| `arcs` | A circle through 0,-40,0 20,-40,0 and 10,-20,5. A circle round 0,10,0, radius 20. An arc from -40,20,0 through -30,30,0 to -20,20,0 |
| `curves-degree` | Curves with 3 and 6 control points: -40,-40,0 -20,-60,0 0,-40,0, and -40,0,0 -30,20,0 -20,-20,0 -10,20,0 0,-20,0 10,0,10. A curve through -40,30,0 -20,40,0 0,30,5 20,40,0 30,30,0 |
| `rectangle-hole` | A rectangle from -40,-40 to -10,-20. A face of 40 x 30 at 0,0, with the hole 10,10 20,10 20,20 |
| `line-string` | A line from 0,0 to 30,0, half a circle round 30,10, and a curve with the control points 30,20 20,30 10,10 0,20, made into one |
| `relative-points` | A shape typed as 10,10, then 20 in X, then 15 in Y |
| `colours` | Lines from Y = -40 to 20, at X = -44, -38 and so on to 34: magenta, cyan, red, black, orange, brown, teal, green, yellow, blue, grey, purple, sand, white |
| `pen-styles` | Red lines in the same places. From X = -44 to -8: dashed, dash and dot, solid, and so on in turn. Then dashed with width 1 to 6. The last one has no settings. From width 2 on, the screen shows solid lines |
| `names` | A box named TRAY, and a line named EDGE_1 from -40,-20 to -30,-20 |

## Solids

| File | What is in it |
|---|---|
| `solid-box` | From -10,0,5 to 30,15,25 |
| `unit-cm` | From 0,0,0 to 30,20,10, one step is 1 cm |
| `solid-extrude` | -30,-20 10,-20 10,10 -20,20, pulled by 5,0,25 |
| `solid-extrude-hole` | The face of `rectangle-hole`, pulled up by 12. Volume 13800 |
| `solid-round-bar` | From -20,5,0 to 20,5,10, radius 8 |
| `solid-cone` | From 0,10,-10, radius 15, to 0,10,20, radius 6 |
| `solid-turned` | The line 10,0,-20 25,0,-20 25,0,0 15,0,20 10,0,20, turned round the line between its ends |
| `solid-turned-angle` | The shape 10,0,-20 25,0,-20 25,0,0 15,0,20, turned by 120 degrees round the Z axis |
| `solid-pipe` | The shape 0,-3,-3 0,3,-3 0,3,3 0,-3,6 along 0,0,0 20,0,0 30,20,0 30,20,20 |
| `solid-swept-volume` | EVVO: the rectangle from -20,-30 to 20,30 and the wall line 0,30,0 0,40,0 0,40,20 0,35,25 |
| `solid-ruled` | Between the lines -40,-40,0 0,-40,0 0,-20,0 and -40,-30,20 -5,-30,20 -5,-20,20. Two faces, not closed |
| `solid-joined`, `solid-common` | From -20,-20,0 10,10,10 and -5,0,-5 25,20,20. Volumes 22500 and 1500 |
| `solid-box-minus-box` | A box from -20,-20,0 to 20,20,20 without a box from 5,5,15 to 30,30,30. Volume 30875 |
| `solid-cut` | The same, and also without a round bar from 0,-30,10 to 0,30,10, radius 6. Two tools in one cut. Volume 26378.903 |
| `cut-in-cut` | `solid-box-minus-box`, cut once more by a third box. Volume 29825 |
| `solid-coloured` | `solid-box-minus-box`, but the first box was blue and the second red |
| `colour-in-steps` | A red shape 0,0 30,0 0,20, pulled up by 10. A set of two boxes, the first one blue |
| `corner-angles` | A shape of 8 corners, pulled up by 12. It turns by 20, 25, 30, 35 degrees and so on. The upright edge at 25 degrees isn't drawn on the screen, the one at 30 is |
| `solid-meshed` | A box from 0,0,0 to 30,20,10, and the same as 12 triangles |

## Curved surfaces

| File | What is in it |
|---|---|
| `patch` | From four curves along X, from X = -40 to 20, at Y = -40, -20, 0 and 20 |
| `patch-row-order` | From three lines of two points: degree 2 by 1 |
| `patch-made-flat` | `patch`, and the same as 128 triangles |
| `surface-extrude`, `surface-revolve` | As `solid-extrude` and `solid-turned`, but made of patches |
| `surface-meshed` | `surface-revolve`, and the same as 192 triangles |
| `surface-ruled` | One patch between two curves |
| `surface-ruled-three` | Two patches between three lines |

## Copies, sets and libraries

| File | What is in it |
|---|---|
| `bracket` | The bracket |
| `bracket-moved` | The bracket, moved by -30,10,5. No copy |
| `bracket-moved-copy` | The bracket and a copy, moved by -30,10,5 |
| `bracket-turned-copy` | A copy, turned by 90 degrees round 0,-10 |
| `bracket-mirrored-copy` | A copy, mirrored in the plane Y = -20 |
| `bracket-scaled-copy` | A copy, scaled by half round 30,30,0 |
| `bracket-three-copies` | Three copies, each -20 in X from the last |
| `bracket-copies-as-set` | The same, but the copies are one set |
| `assembly` | A set of two boxes, from -40,-40,0 to -20,-20,10 and from 0,0,0 to 20,30,10 |
| `parts.clb` | A library with the cells BRACKET and WEDGE. The second is just the triangle -40,-40 -20,-40 -20,-20 |
| `parts-locked.clb` | The same, locked |
| `cell-copy` | A copy of BRACKET from the library |
| `link` | BRACKET, linked |
| `link-moved`, `link-turned`, `link-mirrored`, `link-scaled` | The link, changed like the copies above |
| `link-named` | The link was made with the library's name, not as "the current one" |
| `link-broken` | The link, made into a copy |

**The program doesn't show the links after opening the file again.** The pictures of `link...` are empty for that reason. Only `link-broken` shows the bracket.

## Words, hatching, views

| File | What is in it |
|---|---|
| `text` | PLATE, 10 high, 10 from letter to letter, centred at -20,0 |
| `text-turned` | The same at 30 degrees |
| `text-fonts` | PLATE in font 2, centred at -20,0, and in font 3 at 10,0 |
| `hatch`, `hatch-plastic` | The L shape, lines at 30 degrees, 2 apart. Patterns IRON and PLASTIC, which look the same |
| `flat-drawing` | A cut solid, and a flat drawing made from its corner view |
| `plane` | A plane through 0,30,0 20,30,0 and 0,40,10 |
| `lights` | A lamp at 30,30,30, a direct light from 0,0,40 to 10,10,0, and light from all sides |
| `views` | Nothing but nine views, one of each kind |
| `hidden` | The boxes of `assembly`, without the set. The first was hidden before saving. The file doesn't say so, and it's there again after opening |

## Drawings with a purpose

| File | What is in it |
|---|---|
| `post-foot` | In cm. A post of 10 x 10, 90 long, with a new foot. A lap joint 20 long, two bolt holes of radius 0.6 |
| `post-foot-apart` | The same. The post is moved aside by 25, and the foot is orange |
| `sun-sail` | In 10 cm. A sail between four posts over a floor of 44 x 54. A patch from four curves |

## From other files

| File | What is in it |
|---|---|
| `iges-in-lines` | `lines.igs`, opened in the program |
| `iges-in-box`, `iges-in-cut` | `solid-box.igs` and `solid-cut.igs`. The faces are a set, and no longer a solid |

## IGES and VRML files

| File | What is in it |
|---|---|
| `lines.igs` | From `lines`: the open line, the shape, the circle, the curve through points and the arc |
| `solid-box.igs` | The box, as six faces in a group |
| `unit-cm.igs` | The box in cm. **The file says millimetres**, with the same numbers |
| `solid-round-bar.igs`, `solid-turned.igs`, `solid-cut.igs` | Only the finished solid, made into flat faces first with the command POLD. Without that the program writes an empty file |
| `solid-turned.wrl`, `solid-cut.wrl`, `solid-extrude-hole.wrl`, `surface-revolve.wrl`, `patch.wrl` | Only the finished solid or patch, as triangles |
| `bracket-mirrored-copy.wrl` | Only the mirrored copy |
| `sun-sail.wrl` | The sail, the posts and the floor, without the curves |

The program can't write texts, and as IGES no patches. The other drawings have no IGES or VRML file, because they would show nothing new.
