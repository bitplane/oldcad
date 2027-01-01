# Using freeCAD 1 (Windows, 2000)

[![A garage door that has to clear a car](pictures/freecad-1.png)](https://youtu.be/O8s4tiRQOk0)

freeCAD 1 is a Windows program from September 2000, by Aik-Siong Koh. **It isn't [today's
FreeCAD](https://www.freecad.org)**, which came later, is by other people, and has other files. This
one makes simple solid parts, joins them with hinges, slides and springs, and works out how the
whole thing moves. Its files are `.asm`.

These notes are from using the version of 11 September 2000. Things that were only read
about, and not tried, are marked *(not tried)*.

There's a [film of drawing a garage door that has to clear a car](https://youtu.be/O8s4tiRQOk0) in it.

## Getting it

It's `freecad1.zip`, 4 MB, in the folder `disc4/cad` of
[a CICA disc from January 2001](https://discmaster.textfiles.com/browse/10268). It's
free, with no time limit and nothing to register. It was meant to be paid for by
sponsors, so "Sponsor Message" stands in every window.

There are later versions. The maker's site still has
[version 9, also free](http://ar-cad.com/freecad/download.html) *(not tried)*.

## Starting it

Unpack it into a folder and run `freeCAD1.exe freeCAD1.im`. The second file is the
program itself, so it has to be named.

Two windows open. The one called freeCAD is for drawing. The one called Transcript shows
what the program is working out.

## How it works

- **Menus:** press on a word, slide to the choice with the button held, and let go. After
  a click, the menus further in don't open.
- **The middle mouse button** opens a menu for the thing under the pointer. The help
  calls it "right click". With a mouse of two buttons it may be the right one
  *(not tried)*. If you get a menu with "relabel" and "collapse", it's the wrong button.
  Don't pick "close" there: it stopped the program.
- **Numbers end in `d`**, as in `1.25d` or `-90.0d`. Without it you're asked again.
- Tab goes to the next field, and typing replaces what's there. Return is OK.
- Sizes are in metres, angles in degrees, masses in kg, forces in newtons. There are no
  other units. At the first zoom, a metre is 80 dots.
- The line at the bottom says what's selected. "Please make a selection first" means
  nothing is.

## Making a part

1. File > New > Assembly, Return. This drops the assembly that was open, **without
   asking**.
2. Select > Assembly > Assembly1.
3. Select > Plane > X right Y up.
4. Insert > Part > New, Return. Then Insert > Sketch, Return.
5. Draw > Rectangle, Circle or Ellipse, and drag. Drag from the lower left to the upper right.
6. For exact sizes, middle button inside the shape, Position/Angle.
7. Insert > Feature > Extrusion. Type the heights where it starts and ends.

For the next part, start again from step 2.

That's every shape there is: a straight block, cylinder or oval, standing on one of three
planes. A part is one shape. There are no holes, no roundings and no joining of shapes.

- To draw on another plane, choose the same one under View first. Otherwise the plane is
  seen on its edge, and nothing can be drawn.
- **Give a sketch its height before you save.** After opening the file again, extruding
  it only gave a System Error. Two shapes in one sketch end the same way.
- Drawing in a finished sketch again takes the solid away.

**To move a part**, use the middle button on it, Position > Angle, and type where its
origin goes and how it's turned about x, y and z. Position > Direction asks instead for the origin,
the direction of the part's z axis, and any vector in its x-z plane.

- A negative width, or an end height below the start, is accepted and makes the solid on the other
  side. Its volume is then negative, and with a density so is its mass. Keep the end above the start
  and the sizes positive.
- Equal start and end heights give a System Error ("Inappropriate to normalize zero vector").
- A rectangle of 1000 by 500 m gave a System Error ("a primitive has failed") when it was drawn at
  the first zoom. 300 by 150 was fine.
- Names are typed in the box that appears when a thing is made. Western European letters and € are
  kept. Greek or Russian letters came out as other letters or `?`.

## Weight

Dynamic > Mass > the part, and type a density in kg/m³. Steel is about 7850, wood 400 to
800. The mass and the moments are worked out. Or click User Specify and type them. A new
part weighs nothing. The list under Dynamic > Mass is in the order of the alphabet, not the order in
which the parts were made.

A circle is really a shape with 16 sides. It weighs 2.6% less than a true cylinder.

## Markers and joints

Parts are joined at markers, small red, green and blue axes. Red is x, green is y and
blue is z. A joint turns about blue.

1. Click a face of a part, away from its other markers, then Insert > Marker, Return. It
   sits on a corner of the face, or in the middle of a round one.
2. Middle button on the marker, Position > Angle, and type its place, measured along the
   face.
3. For something fixed to the ground, choose Select > Assembly and a plane first, then
   Insert > Marker.
4. Choose a joint under Kinematic > Joint, press on the first marker, drag to the second,
   let go, Return.

| Joint | Lets the part |
|---|---|
| RevoluteZ | turn about z, like a hinge |
| CylindricalZ | turn about z and slide along it |
| TranslationalZ | slide along z |
| Spherical | turn every way |
| UniversalZ | turn about two axes |
| PlanarXY | slide on a plane and turn on it |
| Fixed | do nothing |

The parts needn't touch yet. **Draw them apart, so that the markers are easy to hit.** The
simulation puts them together.

## Motors, springs and forces

| To | Do |
|---|---|
| Turn or push at a set speed | Kinematic > Motion > RotationalZ or TranslationalZ, click the line of the joint, Return. constant is where it starts, slope is how much each second. 360 is one turn a second |
| Add a spring | Dynamic > Force > SpringDamper, drag from marker to marker |
| Add a push or a twist | Dynamic > Force or Torque > General. Constant and slope again |
| Set the gravity | Dynamic > Gravity. It's -9.81 along y unless you change it |
| Give a part a starting speed | middle button on it, Velocity |

A motor needs a joint on the same markers, and a motor that turns needs one that can turn.

Kinematic > Motion > General only gave a System Error. **There are no contacts.** Parts go
through each other, so a ball doesn't bounce and a hammer doesn't hit.

## Making it move

1. Simulation > Dynamic. Choose the state to start from, "initial assembled state" for
   the first time.
2. Type the end, and Output, the time from one picture to the next. 0.02 is smooth.
3. Wait until the Transcript is done. Small things take a few seconds.
4. Simulation > Animation. Play shows it round and round, until Stop. Step goes on by one
   picture, and Direction turns it back.

Simulation > QuasiStatic finds where things come to rest instead.

The first click in a newly opened Animation window may only wake it up. Click again.

**To see it in depth**, choose View > Tilt Rotate World. A bar with two black squares
appears. The left one tips the view, the right one turns it. This works while it's moving
too. Zoom In wants a box dragged round the place. Zoom Out halves the size.

Simulation > Plot draws curves: places, speeds, and the forces in every joint. Pick a marker in the
submenu, then in the plot window Plot > Select. A click in the list adds a curve, a second click takes
it out. `rOfO1`, `rOfO2` and `rOfO3` are X, Y and Z of the marker in the world. The first click in that
window may be lost. Plot > Export writes the curves as a text table with tabs.

In the Animation window you can type the first and last picture to play (Start, End) and the speed,
and Direction offers Forward and Backward. These are saved with the drawing.

## Files

| To | Do |
|---|---|
| Save | File > Save As, and a name with `.asm` |
| Open | File > Open > Assembly |

- **Save writes over an old file without asking**, and Exit leaves without asking.
- **Saving clears the selection.** Choose the sketch or part again before going on.
  Drawing with nothing selected gave a System Error.
- The motion is saved with the drawing, and plays again without a new simulation. Each
  part adds about half a kilobyte for each picture.
- There's no other format, no picture file and no printing. Take a screenshot.

## What goes wrong

| What you see | Why |
|---|---|
| System Error, with Write Report and Terminate | mostly something was chosen in the wrong order. Choose Terminate and start the program again. Going on left broken parts behind |
| "It is not possible to locate a point in a plane viewing it on edge" | the view doesn't match the plane |
| A sketch is gone after opening | it's there. Choose it under Select > Sketch |
| Insert > Marker gives no marker | another marker was hit instead of the face, or nothing was ("Please make a selection first") |
| System Error on Insert > Marker | the click hit one of the long axes of the world. Click the face away from them |
| The menus don't answer | the Transcript or a dialog is in front. Click the title of the main window |

Edit > Undo brought back a part that had been cut.

## What it's good at

Finding out how a thing moves before you build it: whether a crank goes all the way
round, how far a pedal drops, how hard a hinge is pulled. A treadle with a wheel, a rod and
a board took six minutes at a normal pace, from the empty window to seeing it run.

It's poor at anything that has to look like the real thing. Everything is a thin wire
outline, with the back lines showing, and there are no sizes, texts or colours.
