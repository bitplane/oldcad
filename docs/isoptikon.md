# Using Isoptikon 2.0 (Windows, 1999)

[![A curved slot in the guard of a treadle machine](pictures/isoptikon.png)](https://youtu.be/KuJp9fuO8kI)

**Isoptikon's `.iso` files aren't CD images.** They're drawings of plane geometry. If a disc burner
complains about one, this may be why.

Isoptikon is a Windows program from the University of Crete, from August 1999. It draws
points, lines, circles and curves by the rules of geometry: a circle through three points,
one that touches three lines, the tangents of two circles.

These notes are from using version 2.0. Things that were only read about, and not tried,
are marked *(not tried)*.

There's a [film of drawing a curved slot in a treadle guard](https://youtu.be/KuJp9fuO8kI) in it.

## Getting it

It's `isoptik2.zip`, 850 KB, in the folder `disc4/cad` of
[a CICA disc from October 1999](https://discmaster.textfiles.com/browse/10270). It's free
and may be passed on, but not used commercially without the authors' permission. There's
no key and no time limit.

Unpack it and run `Isoptikon.exe`. Nothing has to be installed. Samples and tutorials come
with it, as `.iso` files to open.

## What it does and doesn't do

**Shapes don't stay linked.** A tangent is worked out once, then it's a plain line. When you
drag the circle away, the tangent stays. If something is wrong, delete it and draw it again.

It has no layers, no dimensions, no groups, no hatching and no DXF.

## Positions

- The unit is called cm. On the screen it's 50 dots at first. The sheet is 15.2 wide and 20
  high, with 0, 0 in the middle.
- The place of the pointer is shown at the bottom right. Places can't be typed in. Watch the
  numbers while you drag.
- New points jump to old ones that are within 0.3. A circle dragged shorter than that gets a
  radius of 0. Settings > Drawing Parameters, "Identify points at distance", changes the
  distance. Settings > Match points switches this off *(not tried)*.
- Settings > Drawing Sheet changes the size, the units, the origin, and whether the axes and
  their numbers show. The width has to be 440 dots or more, and a unit 10 to 16000 dots.
  What you set here stays after File > New, until you close the program.

## Drawing

Most tools want a drag, not two clicks.

| To draw | Do |
|---|---|
| Segment, line | drag |
| Circle | drag from the middle to the edge |
| Arc | drag as for a circle, then drag to the end |
| Angle, triangle, parallelogram | drag the first side, then drag to the last corner |
| Regular polygon | drag from the middle to a corner. Settings > Drawing Parameters has the number of sides |
| Point | click. With Shift it goes onto the nearest shape, with Ctrl to the nearest crossing |
| Text | drag a box and type. Long lines are wrapped |

A text box that you type nothing into isn't empty: it holds the words `<Enter text here.>`.
Under Drawing > Circular Arcs, Arc-H-Line and Arc-H-Segment draw the straight lines of the
hyperbolic half-plane: half circles standing on the x axis.

The arrow tool selects. Shift adds another shape. Double click shows an object's data: places,
lengths, radius, area.

**Click an empty place with the arrow before you choose a colour, a width or a text style.**
Otherwise the shape you drew last changes too. What you choose stays for all that follows.

Dashed lines only work at a width of 1. Arcs and angles are never filled.

## Letting it work things out

| You want | Command |
|---|---|
| The circle through three points | Circles, last command. Drag from the first to the second, then drag so that you end on the third |
| A circle that touches three things | in Circles. Click each. All that fit are drawn, up to eight. Delete the wrong ones |
| Lines that touch two circles | in Segments. Click both. You get four |
| Lines from a point that touch a circle | in Segments. Click the circle, then drag |
| Something at right angles, or parallel | in Segments or Lines. Click the first, then drag |
| Equal parts | Settings > Drawing Parameters for the number, then the last command in Segments, and click a segment or a circle. On a circle the points start where you clicked |
| Where two things cross | select both, then Edit > Intersection |
| A turned or scaled copy | select, then Edit > Rotate or Homothety. The angle and the scale are in Drawing Parameters |
| A mirrored copy | Edit > Reflexion, click the mirror line, then the shape |
| A shape inverted in a circle | Edit > Inversion, click the circle, then the shape |

A message that begins "Pardon me" means that the two don't cross. If you ask for a tangent
from a point inside a circle, nothing happens at all.

**Example: a wheel from a piece of its rim.** Draw the circle through three points of the rim.
Draw the hub from its middle. Set 12 parts, and divide both circles, clicking each at the
same side. Then draw segments from point to point. Settings > Delete All Point-marks tidies
up.

## Curves

Drawing > Graphs/Curves > Define Curve. Type the formula like this:

    Real a = 3, b = 1.5; Point Oval(Real t) = (a*cos(t), b*sin(t));

Below it go the first and last value of t, here 0 and `2*pi`, and the number of steps. If the
curve stays open at the end, try another number of steps. For a graph, choose Define Graph:

    Real a = 2; Real Wave(Real x) = a*sin(x) + 1;

**A curve can change before your eyes.** Double click it, choose the row `a =`, set STEP to 0.05
and click the arrows. Click fast: holding the button down did little when we tried it.

There's no tool for ellipses. The oval above is one.

## The path of a moving point

Settings > Show Script. A script is a construction written out line by line, with one point
that runs along a shape. This one is the middle of a line from a wheel to a fixed point:

    L10 Circle Center (-3,0) (-1,0) ;
    L20 Point Variable L10 ;
    L30 Line Endpoint L20 (4,2) P0 ;
    L40 Point Center L30 ;

- **Set 20 locus-pts** marks 20 places of the last point.
- **PLAY** draws the whole thing once, with the running point somewhere at random.
- Start and Stop record what you draw by hand. Recorded lines with `Endpoint` lack the `P0` at
  the end, and won't play until you add it.
- `Point Intersection L60 L70 the other` takes the second of two crossings.

The script isn't saved with the drawing. Copy it into a text box to keep it.

## Files

| File | |
|---|---|
| `.iso` | the drawing. The only format it opens as a drawing |
| `.emf`, `.bmp` | pictures, to export and to put on a sheet |

To export, choose Drawing > Restricted pict (emf) and drag a frame round the drawing. The
frame becomes a picture. With it still selected, choose Export Picture, and type the name with
`.emf`. A frame made with the bmp command can only be saved as `.bmp`.

**An `.emf` holds the whole drawing, also what's outside the frame.** It's only hidden. Use `.bmp`
if somebody shouldn't see the rest.

## What it's good at

Finding a circle from what's left of it, touching circles, dividing rounds, and showing the
path of a point. It isn't made for plans or for anything with sizes written on it.
