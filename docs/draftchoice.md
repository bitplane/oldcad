# Using DraftChoice 2.15 (DOS, 1994)

[![A covered wagon](pictures/draftchoice.png)](https://youtu.be/uxTnX42DiwM)

DraftChoice, or DRAFT Choice as it writes itself, is a 2D CAD program for DOS by Trius. Version 2.15
is from December 1994. Its drawings are `.dch` files and its symbol libraries are `.sym` files.

These notes are from using the unregistered copy of 2.15. Things that were only read about,
and not tried, are marked *(not tried)*.

There's a [film of drawing a covered wagon](https://youtu.be/uxTnX42DiwM) in it.

## Getting it

It's `GRAPHIC/DC215.ZIP` on the shareware disc
[CDA no. 3](https://archive.org/details/cda-no3), inside the disc image `CDA3.bin`.

It's shareware. The licence lets you try it for up to 30 days, and after that you should
buy it or stop using it. You can keep copies and pass them on, but only in the US and
Canada, by its own terms. Taking the program apart isn't allowed.

The unregistered copy has everything, as far as I found. It shows a reminder each time
that it starts. The documentation says that prints get an "Unregistered" watermark. Plotter
and PostScript files didn't have one.

## Starting it

Put the unpacked files on drive A: and run `INSTALL`. It asks for a name and a number, and
shows the number that shareware users should give. Then:

```
cd \dc215
dc
```

- It needs a VGA screen and a mouse. `dc /ES=NN` gives 800x600 on some cards *(not
  tried)*.
- Press C at the reminder, for Continue. Enter opens the order form instead.
- The first time, the File menu keeps opening until you use File, New.

Some settings are worth changing once. File, Config, Save keeps them:

- **Aspect:** set it to 1 in File, Config, Default. It starts at 1.10, which squashes
  circles on a modern screen.
- **Units:** choosing SI in File, New sets Paper to 10. Set it to 1 for a full size sheet.
- **Decimals:** FIX in the Units window. At 0, other windows show rounded numbers.

## Giving commands

There are nine menus. Press the red letter of a menu, then the red letter of the command:
`D` `L` is Draw, Line. In the tables below that's written `D L`. You can use the mouse for
all of it, and the buttons down the right side draw the commonest shapes.

- The left button or Enter takes a point or says yes.
- The right button or Esc finishes, or goes back a step.
- The line at the top says what it wants next.

| Key | Does |
|---|---|
| F1 | help |
| F3 | calculator |
| F4 | picks objects one by one, or with a window |
| F5 | adds to what's picked, or takes away from it |
| F6, F9 | grid, snap |
| F7, F8 | isometric, straight lines only |
| F10 | attach to corners |
| Shift-F1 | undo, several steps |

Commands that change things ask for objects. Click each one on its line, or press F4 and
give two corners. **Then press Esc**, which means that you've finished picking.

## Positions

| To give | Type or do |
|---|---|
| Any place | click |
| A place, from the bottom left | `20,20` |
| Distance from the last point | `r50,0` |
| Polar, bearing or traverse | `p`, `b` or `t` first |
| Back to the start of the shape | `c` |

For a scale drawing, put it in File, New: 20 drawing units on 1 of paper is 1:20. Then give
everything its real size, and dimensions come out right. Text needs a real size too, so
100 mm letters are 5 mm high on paper.

## Drawing

| To draw | Keys | Then |
|---|---|---|
| Line | `D L` | points, Esc |
| Box | `D B` | two corners |
| Circle | `D C P` | centre, edge. `D C S` has diameter, 3 points and ellipse |
| Arc | `D A C` | centre, start, end, going clockwise |
| Polygon | `D P P` | centre, corner. `D P S` sets the sides |
| Curve | `D E` | start, end, then the point that bends it |
| Joined-up line, spline, freehand, tape | `D O S` to choose, `D O P` to draw | points, then `c` or Esc |
| Curve from formulas | `D R` | X and Y as formulas of `t`, then a place |
| Text | `D T P` | place, words, Enter, Esc. `D T S` sets the size, angle and font |
| Dimension | `M D P` | two points. `M D S` sets the ends |
| Dimensions round a shape | `M B` | a window round it |
| Radius, diameter | `M R`, `M I` | points |
| Leader | `L L`, `L F` and others | tip, end |

Tape is a line with a width, which is good for walls. It asks for the width first.

## Changing

| To | Keys |
|---|---|
| Copy, move | `E C`, `E M`: objects, from, to |
| Rotate, scale | `E R`, `E S`: objects, amount, centre |
| Mirror | `E I` |
| Repeat in a line, a circle or along a curve | `E A` |
| Turn an outline into a wire vase | `E A`, then Volume |
| Trim, extend, break, offset | `E T`, `E X`, `E B`, `E O` |
| Erase | `E E`: objects, Esc, Y |
| Round or cut a corner | `A C` |
| Bend a shape | `A W`: a window, then drag the corners |
| Stretch | `A R`: a window, then drag. Break up boxes first, with `A E` |
| Change the fill or hatch | `A F`, `A H`: the pattern, then the objects |
| Change the line style or layer | `A S`, `A L`: the objects, then the choice |
| Change the units of a dimension | `A U` |

## Looks, layers and symbols

| To | Keys |
|---|---|
| Fill or hatch new shapes | `O F`, `O H`. There are about 45 fills and 13 hatches |
| Set the line style and thickness | `O S` |
| Choose, name, colour, hide or protect a layer | the LAYER button |
| Hide the small crosses | `O T`, then Mark |
| Zoom | `I W` for a window, `I A` for everything, `I L` for the last view |
| Redraw | `I U` |
| Make a symbol | `S M`: objects, name, reference point |
| Place a symbol | `S U`: choose it, with a scale and an angle |
| Record a macro | `O M`. Alt-A to Alt-E play them |
| See all about an object | `M Q O` |

There are 256 layers with 16 colours. A symbol takes the layer that you place it on. Symbols
are saved inside the drawing.

Deleting or clearing symbols, Symbol Font, and attaching to middles, tangents and reference
points weren't tried.

## Files

| To | Keys |
|---|---|
| Save, load | `F S`, `F L` |
| Export | `F X`: DCH (a part), PIC, WPG, PCX, BSAVE, SYMBOLS, VALUE, FONT *(not tried)* |
| Import | `F I`: DCH, PIC, WPG, HPGL, PCX, SPCX, SYMBOL, VALUE, ASCII, FONTS |
| Plot to a file | `F P`: Device, then Output Port |

- It has no DXF. Choose HP7470 for HPGL, or Postscript, and click the name before you type
  over it.
- HPGL has one pen for everything. PIC and WPG keep text as text.
- VALUE only writes lines and corners, as numbers in metres.
- PCX export saved the wrong part of the screen here, with noise in it. This was in an emulator.
- SPCX turns a two-colour PCX into an object. PCX is only shown behind the drawing until
  the next redraw.
- WPG comes back in without its circles, and tiny on a metric sheet, at the bottom left.

## Traps

These can lose work:

- **Load and New throw away your drawing without asking.** Quit asks if you want to leave,
  but doesn't say that it isn't saved.
- **Measure, Angle leaves a broken line behind** that reaches far off the sheet. After Image,
  All, the screen looks empty. Zoom to a window with typed corners, such as `0,0` and
  `270,190`, to get back. To be rid of the line, erase it with a window that's typed too, such
  as `1E20,-900` to `1E35,900`. It isn't always in the same place.
- **Thick and Fat outlines can hang the PIC and HPGL exports**, and PostScript. It happens with
  boxes, and with Fat circles and complex lines. Lines are safe. A box with no outline hung
  PostScript too. Only a restart helps, so save first.
- **Balloons aren't saved.** They're on the screen, but not in the file.

The rest are only confusing:

- Text in the second font is missing when you open a drawing after a fresh start, and comes out
  as scribble after File, New. Bring the font back with File, Import, FONTS, Secondary. The one
  that comes with it is `NFONT.FOT`.
- Colours mix where things overlap. Solid dark grey on white stays white. A dotted fill does show.
- Esc doesn't always cancel. In the window of Mirror, it still flips the object. At the last
  question of a path array, it still makes the copies.
- Esc while it redraws leaves objects off the screen. Image, Update brings them back.
- If typed positions do nothing, move the mouse off the buttons and into the drawing.
- In the Fill window, S picks a solid fill and closes it. Use the mouse for See-Thru.
- Lift the pen with Enter before you leave a freehand line, or it gets a long tail.
- Undo doesn't take back an import.
- Printing a metric sheet to an Epson file gave a page with only a few dots.
- New keeps the names of the layers, but not their colours.

## What it's good at

Plans, front views, signs and diagrams, with real sizes, hatching and lots of colour. It's
quick, the menus are easy to follow, and repeats and symbols save a lot of work. It's poor
for passing drawings on to other programs, as there's no DXF and some exports hang. The
volume array looks 3D, but it only makes flat lines.
