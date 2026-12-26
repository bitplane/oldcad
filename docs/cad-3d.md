# Using CAD-3D 1.0 (Atari ST, 1986)

[![A knob for a pan lid, from four sides](pictures/cad-3d.png)](https://youtu.be/bAkKkO0KwIE)

CAD-3D is a program for solid shapes on the Atari ST, from 1986. You draw an outline, spin it or
stretch it into a solid, and then join solids or cut one out of another. It shows them with shading
and lights. Its drawings are `.3d` files.

These notes are from using version 1.0. We ran it with the free EmuTOS in place of Atari's own
system. Things that were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a wooden knob for a pan lid](https://youtu.be/bAkKkO0KwIE) in it.

## Getting it

It's on the disk of the magazine START of March 1990, volume 4, number 8. An archive has an
[image of that disk](https://archive.org/details/start_magazine_heidi_cover_disks). The program is
in `CAD_3D.ARC` there, and its player for animations in `ANIM_3D.ARC`. The magazine's
[article](https://www.atarimagazines.com/startv4n8/cad_3d.html) explains all the menus, and is
the only manual we found.

The program says "Copyright 1986" and "Produced for Exclusive Distribution". The magazine
gave it to its readers, and we found no terms about passing it on. It has no key and no copy
protection. Version 2 was sold, and has another file format.

It runs on any ST, says the article. A colour screen has to be in medium resolution.

## Starting it

Keep `CAD3D.PRG` and `CAD3D.RSC` in one folder and open `CAD3D.PRG`. There are four windows:

| Window | Shows | Key |
|---|---|---|
| Camera | the view with perspective | 1 |
| Top | Top or Bottom | 2 |
| Right | Right or Left | 3 |
| Front | Front or Back | 4 |

At first only the Camera window follows your changes. Turn the others on in Views > Updates.

## Commands

Everything is in the menus. Many have a key too. These are the ones for drawing:

| To | Do | Key |
|---|---|---|
| Spin an outline | Generate > Spin | Alt+P |
| Stretch an outline | Generate > Extrude | Alt+X |
| Get a ready-made solid | Generate > Sphere 1 to 3, Torus, Cube, Wedge | |
| Join or cut | Join > Do Join | |
| Choose which objects to change | Objects > Select | Alt+E |

Backspace makes the window in front fill the screen, and makes it small again.

## Positions

You draw by mouse. There's no way to type a number.

- In the two outline tools, Grid (Alt+G) shows dots 0.8 units apart, and Snap (Alt+S) keeps to
  them. Each tool has its own.
- On a colour screen the rows of dots are 0.88 units apart and the columns 0.8. For sizes, draw on
  the black and white screen.
- 10 screen dots there are 1 unit. The program never names a unit.
- The space goes from -45 to 45 each way. Turning or scaling past that is refused, with a notice.
- File > Printout lists the exact position of every point on a printer.

## Drawing

**Stretch.** Click the corners clockwise. Alt+D makes the solid. It then asks for a shade, one of
two colours and a name of up to 8 letters. It takes 50 points at most. The solid is always 12
units thick, so scale or cut it afterwards for something else.

**Spin.** Draw the right half of the shape, clockwise. The thick line is the axis, and the other
half appears by itself. Connect (Alt+C) closes the outline from the last point to the first. Leave it
on for solids. It takes 32 points at most.

**Segments.** The slider at the bottom sets how many pieces a round shape has, or how many slices a
stretched one gets.

**Correcting.** The Undo key takes out the current point. The slider on the right goes back to earlier
points. Alt+R starts afresh, and Alt+A leaves without a solid.

**Join.** Click the names of two objects, choose how, and type a name for the result:

| | Gives |
|---|---|
| Add | both as one |
| Subtract | the first, with the second cut out |
| And | only what both have in common |
| Stamp | the first, with the second's colour where they meet |

The two objects are gone afterwards, and there's no undo. Save first. The cut faces take the
colour of the object that cut them, which is a good way to make holes stand out.

## Changing

| To | Do |
|---|---|
| Move one object | drag it in the Top, Right or Front window |
| Move all selected ones | Objects > Drag all, then drag |
| Move only sideways or only up | Objects > Horizontal or Vertical |
| Move to the middle | Objects > Home |
| Turn | pick the window that looks along the axis, then Objects > Rotate |
| Make bigger or smaller | Objects > Scale, 50 to 200 percent |
| Change the shade or colour | Objects > Reshade. Next goes to the next object. The name can't be changed |
| Delete | Objects > Delete, click the names, OK. In the warning, click OK again |

Universe and Group in the same menu say what turning and scaling go round: the middle of the
space, or the middle of the selected objects.

## Views

In the Camera window the sliders set zoom and perspective. Press Esc, and they walk the camera
round and up. The arrow keys move them by 1, and with Shift by 10. Click in the window to draw the new
view.

| To | Do |
|---|---|
| See lines, hidden lines, shaded faces, or faces with lines | Modes > Wireframe, Hidden, Solid, Outlined |
| Leave out the lines inside flat faces | Modes > Edges only |
| Fill the screen with the camera's picture | Views > Super view. A click goes back |
| Choose the two colours | Modes > Set colors. Only with a colour screen |
| Set a light's strength and place | Light > Light A, B or C |
| Switch a light on or off | hold Shift and pick it |
| Light everything evenly | Light > Ambient |

The full screen has 16 colours at 320 x 200, or patterns of dots at 640 x 400 in black and
white.

## Files

| To | Do |
|---|---|
| Save | File > Save all, or Save group for the selected objects |
| Open, or add to the drawing | File > Load, File > Merge |
| Keep a picture | Views > Super view first, then File > Save pic, as DEGAS, NEOchrome or C.O.L.R. |
| Make an animation | File > Start ANI and a name. Then change the view and pick Record, again and again. Then Stop ANI |
| Play it | `ANIMATE.PRG` |

A drawing has the objects with their shades and names, and the lights A, B and C. The camera, the
ambient light and the two colours aren't saved.

## Traps

- Points have to go clockwise, and lines mustn't cross. Otherwise it refuses the outline.
- Type the ending `.3D` yourself when you save. With EmuTOS it wasn't added.
- Return means Cancel in the warnings of New, Load and Delete. Click OK.
- Solids that cut into each other look wrong in Solid and Outlined until they're joined.
- When you cut, let the cutting solid stick out on both sides. If both end in the same plane, a very
  thin skin stays there.
- Joining is slow. At the ST's own speed, a bolt hole in a flange of 300 faces took more than a
  minute, and longer with each hole. Use few segments.
- "This join is too complex" came up when the cut ran exactly through corners of the other solid, such as
  straight through the middle of a spun one. Move the cutter a little.
- A cut face can miss a thin sliver, which shows as a dark line. Moving the cutter helps there too.
- A solid inside a hole can be painted over by the back of the hole when you look from above. Look at it
  level.
- The boxes for turning and scaling remember their last number, even after New.
- Loading puts the camera back to its first place.
- Shift must be held until the light's tick changes.
- Drag can push an object past the edge of the space. The program saves and opens it all the same.
- It takes 20 objects. After that the Generate menu is grey, apart from Wedge. Don't pick it: the
  program crashed.

## What it's good at

Parts from a lathe, and blocks with holes. Spin and Extrude take only a few clicks, and Subtract
makes things that would be hard to draw any other way. The shaded pictures look good for 1986,
most of all in colour. It's no good for exact work, as it has no typed sizes, no dimensions and no
undo. Curves are made of flat faces, and big joins need patience.
