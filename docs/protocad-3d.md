# Using ProtoCAD 3D 2.0 (DOS, 1994)

[![Chess pieces](pictures/protocad-3d.png)](https://youtu.be/i8P2f0zrrNc)

ProtoCAD 3D is a CAD program for DOS, by Trius. It makes wire models of solid things and
shades them. Its drawings are `.PCF` files.

These notes are from using version 2.0, from 1994, unregistered. Things that were only read
about, and not tried, are marked *(not tried)*.

There's a [film of modelling chess pieces](https://youtu.be/i8P2f0zrrNc) in it.

## Getting it

It was shareware, and it's on many CDs of the time. DiscMaster has
[`proto3d2.zip`](https://discmaster.textfiles.com/view/236/CYBER.XPO.95%20(Arsenal%20Computer).ISO/techar2/cad_cam/proto3d2.zip).

- You may try it for up to 30 days. After that it was $59.
- You may pass the shareware version on to friends. The notice at the start allows giving it
  out only in the US and Canada, which its licence file doesn't say.
- The unregistered version did everything that we tried. It has a notice at the start, and
  UNREGISTERED COPY down the side of the drawing.

## Starting it

Run `INSTALL`, with F10 to install. It asks for a name and a number, and tells shareware
users to enter 99723. Then:

```
C:
CD \PROTOCAD
PC3D /EV
```

- `/EV` is 640x480 VGA. Without it, it may choose 640x350.
- If circles look like ovals, set ASPECT to 1 in File > Config > Default, then use
  File > Config > Save Config.

## The screen

Menus are along the top, with a strip of buttons below them. The panel at the right has the
views, a ball that turns the model, and the angles of the view. The top line says what the
program wants next, and the bottom line shows the position.

| Key | What it does |
|---|---|
| F1 | help |
| F3 | calculator |
| F4 | choose objects by window, or by picking |
| F6, F9 | grid, snap |
| F8 | ortho, for level and upright lines |
| F10 | attach to the nearest corner |
| Shift-F1, F2, F3 | front, right, top |
| Alt-F1, F2, F3 | back, left, under |
| Shift-F4, Alt-F4 | iso, perspective |

## Commands

Press the red letters. `D`, then `L`, draws a line. Return or a left click picks, and Esc or
a right click goes back or ends a command. After most commands the menu opens again, so press
Esc before you go to another one.

In a window, a red letter goes to a field. Type the value and press Return. `O` is OK. In
questions like "Confirm", Return means Cancel.

### Positions

X goes right, Y goes up and Z goes away from you in the front view.

| To give | Type or do |
|---|---|
| Any place | click |
| Exact x, y and z | `100,50,0` |
| Distance from the last point | `r10,0,0` |
| Length and angle from the last point | `b50,45` |
| Length and angle from 0,0 | `p100,45` |

A click gives only the two directions that you can see. The third stays as it was in the last
point. You can't draw in perspective.

### Drawing

| To draw | Keys | Give |
|---|---|---|
| Lines | `D L` | points, Esc |
| Joined-up line | `D O` | points, Esc. End on the first point to close it |
| Box | `D B` | two corners |
| Circle | `D C` | centre, edge |
| Arc | `D A` | centre, start, end. It goes clockwise |
| Polygon | `D P` | sides, then centre and corner |
| Curve pulled by a point | `D E` | end, end, the point |
| Smooth curve | `D S` | points, Esc |
| Text | `D T P` | place, words. Set the size and angle with `D T S` |

Closed shapes are faces, and are filled in when you shade. Lines, open shapes, curves and
text don't show in a shaded picture.

### Solids

| To make | Keys | Give |
|---|---|---|
| Sphere, hemisphere | `3 S`, `3 H` | centre, a point on it |
| Cone or cylinder | `3 C` | Taper 0 for a cone, 1 for a cylinder. Centre, edge, far end |
| Prism or tube | `3 P` | sides, and Walled Tube with Thick for a tube. Centre, corner, far end |
| Block | `3 B` | corner, opposite corner |
| Mesh | `3 M` | four corners, then the divisions |
| 4, 8, 20 or 12 faces | `3 O`, then `T`, `O`, `I` or `D` | centre, a point |

For the far end, type the centre again with another Z.

### Surfaces

| To | Keys | How |
|---|---|---|
| Turn an outline round an upright axis | `S R` | choose it, OK, two points on the axis |
| Pull an outline into a solid | `S X` | choose it, OK, from, to |
| Pull it with a twist | `S X` | Division 12 and Total 90, for example |
| Pull it along a path | `S S` | choose the path first, then the outline. Raise Division |
| Stretch a skin over lines | `S K` | pick them in order |
| Cut holes in a face | `S O B` | choose the outline and the shapes inside it |
| Group, or take apart | `S O G`, `S O F` | |
| Join lines into one outline | `S O J` | |

To make a plate with real holes, draw the outline and the holes, bind them, then pull them
out with `S X`.

### Changing

First choose the objects. Give two corners of a window, or press F4 and click on a line. Esc
ends choosing. A window takes everything that has a corner in it, near or far, so Revolve can turn
a piece that stands behind the outline as well. Pick the outline instead.

When you pick, the line must be within two or three pixels of the box. Wait for "Found 1
object(s)" at the top before you press Esc. A big piece takes a second or two.

| To | Keys | Then |
|---|---|---|
| Copy, move | `E C`, `E M` | from, to |
| Move single corners | `E P` | click the corners, Esc, from, to |
| Copy round a centre | `E A`, then `C` | number of new copies, OK, centre, then `r0,0,0` |
| Copy in a row | `E A`, then `L` | number of new copies, OK, start, next place |
| Turn | `E R` | degrees round x, y and z, OK, centre |
| Scale | `E S` | factors, OK, the point that stays |
| Mirror | `E F` | an upright line, then MIRROR for a copy or FLIP |
| Trim | `E T` | pick the cutting line, Esc, touch the part to cut off. Flat lines only |
| Change layer | `E L` | click the layer |
| Delete | `E E` | OK |

There's no undo.

### Layers

There are 32, and objects have the colour of their layer. Click LAYER, click a row, then OK.
Typing the number only scrolls the list, and the list opens at the current layer, so press
Page Up to see the ones above it. `N` names the layer, `V` hides it and `P` protects
it. Click the colour in the button strip to change it.

### Looking at it

| To | Do |
|---|---|
| Show everything | `I A` |
| Zoom in on a box | `I W` |
| Turn the model | drag the ball, or type angles in Y, R and T |
| Make perspective stronger | raise V, the lens angle |
| Clean the screen | `I U` |

### Shading

`R S`, then a mode, then OK. Any key goes back.

| Mode | Picture |
|---|---|
| `A` | 800x600, 256 colours. The best |
| `V` | 320x200, 256 colours |
| `S` | 800x600, 16 colours. Set SVGA to 106 in File > Config > Default first |
| `E` | in the drawing area, 16 colours |

- `R F`, then Uni-Side, gives the best light.
- For a wire picture without the lines at the back, set Facets to Black and Edge to White,
  and shade with `E`. The edges don't show in 256 colours.

### Files

| To | Keys |
|---|---|
| Save, open | `F S`, `F L`, then `F`, the name, Return, OK |
| Start again | `F N` |
| Save as DXF, POV-Ray | `F X D`, `F X O` |
| Save the picture as PCX or TGA | `F X C`, `F X T` |
| Read DXF, plotter files, Wavefront | `F I D`, `F I H`, `F I W` |
| Print | `P G` |

For a plotter file, choose HP7470 in File > Config > Printer, and use Save Config. Then
choose FILE in File > Config > Output, type a name, and use `P G`. A real printer or plotter
was *(not tried)*.

## Traps

- **The keyboard goes dead** after you type a position outside the view. Move the mouse.
- **Save before you shade.** Pulling out a plate with seven round holes makes a group of 290
  faces. Shading it lost the other parts, or stopped the program. Take the group apart with
  `S O F` first. Groups of up to 270 faces were fine.
- A patch, made with `S P`, fills the shaded picture with one colour. Use a skin instead.
- **Exporting a plate with seven round holes stops the program**, as DXF and as POV-Ray, even
  after `S O F`. A plate with two holes was fine.
- **A close view with a wide lens can stop it too.** V 60 with D 1.5 did. V 45 with D 2 was fine.
- `F L` opens a drawing without asking about the changes in the old one.
- `E L` ends as soon as you click the layer, and cuts that layer's name to its first letter. Type
  the name again.
- If you pull out several outlines that touch in one go, they get one colour and share one
  lid. Do the ones on each layer separately, with that layer as the current one.
- An arc needs its end from the mouse. If you type it, you get nothing.
- Edit commands still change objects on a hidden layer. Protect it too.
- A new drawing keeps the hidden and protected layers of the last one.
- `F N` also puts the unit, printer and facets back to the saved ones. To change the unit,
  choose it there, press Cancel, then use Save Config.
- A DXF has no text or curves in it, and its numbers are a tenth of what the program shows.
  A face with holes becomes triangles that have lost their colour, or is left out: the flat
  rings on our chess pieces were. A POV-Ray file had them. Read back in, a DXF lies on its
  side.
- Wavefront files come in ten times too big.
- After an export, the drawing has the export's name. Check it before you save.

## What it's good at

Solid things made from outlines: bottles, wheels, brackets, pipes, lamps, columns and simple
machines. Revolve, pull and sweep are quick, and the shaded pictures are clear and bright.
It's poor at flat drawings. It has no dimensions, hatching or line styles.
