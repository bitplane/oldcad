# Using IntroCAD 2.0 (Amiga, 1988)

[![The plan of a small bedroom](pictures/introcad.png)](https://youtu.be/hyQY8JpF2dQ)

IntroCAD is a small drawing program for the Amiga, written by Tim Mooney and published by
Progressive Peripherals & Software in Denver. It's meant for beginners: seven menus, one sheet, and
everything by mouse. Its drawings are `.cad` files.

These notes are from using version 2.0, of 1988, on an Amiga 1200 with Kickstart 3.1. Things that
were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing the plan of a small bedroom](https://youtu.be/hyQY8JpF2dQ) in it.

## Getting it

Amiga Format gave away the whole program on cover disk 38, in 1992. The disk is on
[DiscMaster](https://discmaster.textfiles.com/). There's no licence text on it. The title picture
says "Copyright 1986-1988, All Rights Reserved", so treat it as a free gift from the magazine and
not as free software. The [manual](https://archive.org/details/introcad) for the 1987 version is on
archive.org *(not read)*.

It never asks for a code, and saving, printing and plotting all work.

## Starting it

Start the Amiga from the disk, open its icon, and double-click IntroCAD. Click once to put the title
picture away. The disk is full, so keep your drawings on another one.

The screen is 640 by 200. Circles look a little flat on it, but they're round on paper.

## Commands

Hold the right mouse button for the menus. The box at the top left shows the tool in use. It stays
until you choose another.

| Pointer | What to do |
|---|---|
| Red pencil | click a point |
| Arrow with a square | click two corners |
| Arrow with a question mark | click an object, anywhere inside the box that would just hold it |
| Y ? N | **left button for yes, right button for no** |

It offers the object that was drawn first, and after a no the next one. In a plan of a room that starts with the walls, they
come up first at nearly every click, because they reach around everything.

**There's no undo.** The right button gives up an object that isn't finished. It also does that when
you open a menu, and then the menu choice is lost too, so choose it again.

## Positions

Everything is in inches. Zero is at the bottom left, and it can go below zero.

| To | Do |
|---|---|
| See the position | Options > ShowXY. It shows the place, the distance from the first point, the length and the angle |
| Land on the grid | Options > Snap to > Grid |
| Land on the corner of an object | Options > Snap to > Drawing |
| Change the grid | Options > GridMesh > Finer or Coarser |
| Choose another grid | Options > Grid: plain, two slanted ones, isometric 30 and 60, or none |
| See a cross as big as the screen | Options > CrossHair |

Positions can't be typed. For exact sizes, turn on the grid and the snap. Every step is half
of the one before. The finest one depends on the zoom. It's half an inch with the whole page on the
screen, an eighth with 2.5 inches across, and 1/32 with 1.2 inches.

## Drawing

| To | Do |
|---|---|
| Line, or joined-up lines | Draw > Line: click the points, double-click the last one |
| Drawing by hand | Draw > FreeHand: hold the left button. Go slowly, it takes few points |
| Box | Draw > Box: two corners |
| Circle | Draw > Circle: centre, a point on it |
| Arc | Draw > Arc: centre, start, end. It follows the pointer round, either way |
| Text | Draw > Cursor: click where it starts, then type. Return starts a new line |
| Size of the text | Draw > TextSize: drag out a box for one letter, before typing |
| Copy | Draw > Clone: the object, then where it goes |
| A length and an angle | Draw > Measure: two points |

There are 16 colours, 7 line types, and thin or thick lines. They count for what you draw next. The
first colour is invisible and doesn't print. The last one keeps changing on the screen. A colour
printer with an Epson JX-80 ribbon has seven, so colours 9 to 15 print like 1 to 7, and 8 is black.

There's no command for dimensions, hatching, filling, trimming or rounding, and there are no layers.
For a dimension, draw a line with a tick at each end, group them, and type the figure. Edit > Size >
Free stretches the group later. The ticks stay as they are, but arrowheads are squashed or stretched.

## Changing

| To | Edit menu |
|---|---|
| Delete | Erase |
| Stretch | Size > Free, or No Distort to keep the shape: the object, a corner, its new place |
| Move | Move |
| Turn | Rotate > 90 deg., or Variable: the pointer gives the angle |
| Move one corner of a line | Point |
| Change the colour | choose it in Colors, then Color and the object |
| Change the line type or thickness | choose it in LineType, then SetLType and the object |
| Put an object back on the grid | Snap. Naively moves every point, No Distort keeps the shape |

Objects turn about their middle.

**Groups:** Part > Group and two corners round them. They must be wholly inside. Groups that are
already there become part of the new one, and UnGroup takes it all apart.

**Parts** are objects to use again. Group them, then choose Part > Save As, the group, and a name.
Part > Open brings one in, held by its lower right corner. The disk has six for electronics.

## Seeing

| To | Options menu |
|---|---|
| Zoom in | Zoom: two corners |
| See everything | FullPict |
| Move the sheet | Slide: from, to |
| Fill in the gaps that Move and Erase leave | ReDraw > Now. Auto did it after Erase, but not after Move |
| More room | Rulers switches them off |

## Files

| To | Project menu |
|---|---|
| Save | Save As. In the window, click the button of your disk or drive, then type the name, then Save |
| Open | Open. It asks before it drops the drawing that you have |
| Export for Aegis Draw | -->ADraw |
| Print | Print > Drawing, a printer, then the options |
| Plot | Plot > Drawing, `hpgl` for most plotters, then the options |

- Printing and plotting can go to a file. Choose File and type a name with its device, as in
  `RAM:box.prn`.
- 1:1 prints at real size. We measured it.
- Screen instead of Drawing prints or plots only what's in view.
- The Aegis file keeps colours, line types and thickness, but not groups. IntroCAD can't read it.
- An empty drawing can't be saved.

The disk also has `icad_2_txt` and `txt_2_icad`, for use in a shell. They turn a drawing into a list
of positions and back, so that a drawing can be written with a text editor. They lose the thick
lines.

## Traps

- **-->ADraw suggests the name of your drawing.** Change it, or it takes the place of the drawing.
- **Thick lines aren't plotted.** The text on the disk says that they go to pens 17 and up, but
  our files had nothing for them, with one pen or many. Printing them works.
- The rulers cover the left and lower edge, also after FullPict and after opening a drawing. Switch
  them off to see it all.
- Everything is made of lines. A circle has 36 sides, and each letter is an object of its own. Group
  a word before you move it.
- Backspace moves back in the text, but doesn't take the letter away. Use Erase.
- Circles in long dashes look solid on the screen, because the pattern starts again at every corner.
  Short dashes show. On paper the long ones came out dashed too.
- A part doesn't land on the grid, even with the snap on. It was a hundredth of an inch out.
- The isometric grids switch the rulers off, and the view gets a little smaller with every change of
  the grid.
- On Kickstart 3.1, messages such as "Erase current drawing?" are pale grey on beige and hard to
  read. OK is on the left, No on the right. A darker third colour, in Colors > Modify Colors, helps.
- Colours belong to the program and not to the drawing. Save Colors writes them to the program's
  disk.

## What it's good at

Small, plain drawings: a plan of a room, a sheet for a box or a birdhouse, a wiring diagram. The
commands are few and always work in the same way, and Clone, Group and Rotate are quick. It's poor
at anything that needs many sizes written on it, or exact places off the grid.
