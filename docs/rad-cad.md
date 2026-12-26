# Using Rad CAD 1.01 (DOS, 1990)

[![A hand pump](pictures/rad-cad.png)](https://youtu.be/9otGx4am9uo)

Rad CAD is a small drawing program for MS-DOS, from 1990. It was written for a course in computer
graphics. It draws white lines on black, spins an outline into a 3D shape, and can make parts of a
drawing move to and fro. Its drawings are `.CAD` files.

These notes are from using revision 1.01, of April 1990, in DOSBox-X. Things that were only read
about, and not tried, are marked *(not tried)*.

There's a [film of drawing a hand pump that moves](https://youtu.be/9otGx4am9uo) in it.

## Getting it

It's `radcad.zip` on many old shareware discs, such as [this one](https://discmaster.textfiles.com/browse/8185/Night%20Owl's%20Shareware%20NOPV%2005%20-%20Night%20Owl%20Publisher%20(PDSI_005)%20(7082)%20(1990).iso/014a/radcad.zip).
It's free. The author writes: "Copy the program and distribute all you wish." There's no
registration and no limit. He sold only the source code *(not tried)*.

It needs a mouse with a driver, and VGA, EGA or CGA. Use VGA. In the others, circles come out as
ovals.

## Starting it

1. Go to the folder where your drawings are to be, and type the program's path, such as
   `C:\RAD\RADCAD`. The file list only shows the current folder.
2. Press Enter, then V for VGA, then Enter.
3. Click "Go For It Dude".
4. Choose Misc > Mouse Coords > Show Mouse Coords. The place of the pointer then appears at the
   bottom right. It's off at every start. The numbers only follow the pointer while a command is waiting for a place.

## How commands work

Everything goes by mouse, except for angles and file names.

- The left button picks and sets points. The right button ends a command or cancels it.
- The line at the bottom says what the program is waiting for.
- A menu stays open after a command. Click Done, or anywhere outside it. That click only closes
  the menu.
- To pick an object, click inside the box around it. Where several overlap, the smallest is taken.

Positions are screen dots. x goes right and y goes down, from the top left corner. The drawing
area is about 1 to 638 by 17 to 454. There's no grid, snap, zoom or typed position, and no
units.

## Drawing

| To | Command in Create |
|---|---|
| Lines | Line: both ends. Each pair of clicks is a line of its own |
| Joined-up line, outline | Polygon > Open or Closed: the points, then right click. It needs three points or more |
| Circle | Circle: how many sides, the centre, the size, the final place |
| Triangle, pentagon, hexagon, octagon | the same, with 3, 5, 6 or 8 sides |
| Square | Box: the centre, a corner, the final place |
| Rectangle | Rectangle: the same |
| Freehand line | Paint: how many points to keep, a click to start, a click to stop |
| Dots | Points: as single objects or as one group |

**Circles** follow the pointer only if it's a little above or below the centre. Exactly level with
the centre, the ring stops growing.

There are no colours, line types, layers, text, dimensions or fills.

## Changing

| To | Command in Objects |
|---|---|
| Move | Move: the object, then a new place for its middle |
| Copy | Copy: the same. The copy can't be turned or flipped on the way |
| Resize | Scale: the object, then drag the corner |
| Turn | Rotate: the object, an axis, the centre, then type the angle and press Enter |
| Take back the last change | Undo, then the object. A second click puts the change back |
| Clean up the picture | Redraw |

- **Rotate about Z** turns flat on the screen. A positive angle goes anticlockwise. -12.5 works
  too. **X and Y** tip the object into the depth. 180 about Y gives a mirror
  image, and it's the only way to get one.
- **Scale > Uniform** adds the same number of dots to the width and the height. So it keeps the
  shape of a square, but not of anything longer than it's wide. A piece of 80 by 100 became 160 by
  180.
- **Undo** keeps one step for each object. The step that you took back is kept too, so Animate would
  show it. Cleanup > UNDO removes it.

To delete, use Erase > Erase Objects: click the object, then click again to confirm. Objects >
Unerase goes through what was erased, left click to bring back, right click to skip. Erase ALL can
be unerased. Erase ALL & Cleanup can't, and it's right below it in the menu.

## Spinning an outline into a 3D shape

1. Draw half of the shape's outline with Create > Polygon > Open.
2. Choose Objects > 3-D and click the outline.
3. Click both ends of the line to spin it round. It can lie at any angle.
4. Choose the step. 18 degrees gives 20 sides, which looks round enough.

The steps are 10, 18, 20, 24, 30, 36, 72 and 90 degrees. You see a wire net from the side, with
its back lines too. Turn it by 15 degrees or so about X to look into it. There's no perspective
and nothing is hidden.

Closed outlines, circles and lines can be spun too. A circle becomes a ring. Spinning a finished
shape again starts from its first outline. Leave enough room: what falls outside the drawing area
is cut off on the screen, but stays in the file. A shape can have at most 32K of points, and the
program says when it's too much. 72 points with 36 sides was too many.

## Making things move

Objects > Animate shows every object as it was before its last change, then as it is now, and so
on. So a movement has two positions and no steps between.

1. Draw everything, with the moving parts in their first position.
2. Choose Objects > Cleanup > UNDO. Without this, everything that you changed while drawing moves
   as well, and spun shapes flip back to their outline.
3. Change each moving part once, with Move, Rotate or Scale. A second change to the same part
   replaces the first.
4. Choose Objects > Animate.
5. To stop, click once and wait two or three seconds. The menu comes back when it has stopped. If the
   parts are still moving by then, click again. Often one click was enough, but not always.

The speed can't be set. It depends on the computer and on how much moves. On a fast emulator it's
only a flicker. In DOSBox-X, F12 and - make the PC slower while it runs, F12 and = faster. About
500 to 1000 cycles gave one or two movements a second.

Move simple parts only. Each part is wiped and drawn again line by line. A handle of eight lines
looks fine, but a spun shape with 260 points flickered, or was half missing most of the time.

**To make something vanish** in one of the positions, turn it 90 degrees about X or Y. Then you see it
from its edge, and only a line is left. Turned about X at the mouth of a spout, a stream of water
shrinks to a short line on the spout.

**To keep two parts together**, such as a lever and the rod on its end, let the end swing as far above
the level of the pin as below it. Then it moves straight up and down, and the rod needs only a Move by
the same amount.

Movement is saved with the drawing. To save a still picture, use Cleanup > UNDO first.

## Files

| To | Do |
|---|---|
| Save | File > Save, "enter new name", the name without `.CAD`, Enter |
| Save over a file | click its name in the list. **It doesn't ask** |
| Open | File > Load, click the name |
| Add a drawing to this one | File > Load > Merge |

- **Load > Overwrite clears the drawing before you've picked a file.** Save first. If you cancel or
  mistype the name, the old drawing is gone.
- An empty drawing can't be saved.
- Names are cut to eight letters. A path such as `\RAD\NAME` works.
- A drawing from another screen is stretched to fit when it's opened.
- `.CAD` is the only format. There's no export, no picture file and no printing. Take a
  screenshot.

## What goes wrong

| What you see | Why |
|---|---|
| A two-point polygon vanishes | It wasn't kept. Use Line |
| The first click on a menu does nothing | It only closed the menu that was open |
| Bits of boxes stay on the screen | Use Redraw. Marks below the drawing area stay until you leave the program |
| Dots don't show | They're one screen dot each |
| Nothing moves in Animate | No object has a change to take back |

Exit > Exit NOW leaves without asking about unsaved work.

## What it's good at

Turned things, such as legs, bottles, wheels and buckets. And showing somebody how one simple part
moves against another, such as a handle or a latch. It has 27 commands, and each asks for what it
needs.

It's poor at anything that needs sizes, words or exact places.
