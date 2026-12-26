# Using PD CADD 2.1A (DOS, 1992)

PD CADD is a 2D drafting program for DOS. This guide covers the 2.1A demo by Sundtec Software Systems. It can draw and reopen its own drawings and save blocks. The demo reports that Plot, DXF Out, Read DXF and Save TXT have been removed.

The tested copy is `pdc21a.zip` in `programs/cad_gen` on the Software Engineering and Science disc. Extract it to one directory and run `PDC21A` there. Keep the menu, configuration and font files beside the executable. The maker's instructions specify DOS 3 or later, VGA and a Microsoft-compatible mouse. [Source disc](https://discmaster.textfiles.com/browse/10958)

Its drawings are `.DWG` files, which have nothing to do with AutoCAD. oldcad doesn't read them yet.

## Draw a part

1. Click in the drawing area to start a line. Click again to place its end and start the next leg, or type an X and Y distance separated by a comma and press Enter. Positive Y goes up. Escape ends the chain.
2. To make a rectangle, type `RE`, click its first corner, type `18,11` and press Enter. The rectangle is 18 units wide and 11 units high. To draw a circle, type `CI`, pick its centre and set the radius. `ZA` fits the drawing to the screen.
3. Type `DS`, enter a short name such as `PLATE` and press Enter. The program appends `.DWG`. To open the file later, type `DL`, then type the name and press Enter. These are PD CADD drawing files. Keep the program with the files so they can be reopened.
4. Type `QU` to quit. Save before quitting or erasing the drawing.

Commands take two characters and usually start as soon as you type the second. They are also arranged under File, Snaps, Text, Dimension, Window, Zoom, Edits and Draw. Read the prompt after each action. Escape leaves most commands. The right button snaps to a nearby point. Check what was selected before placing a dimension.

## Positions and settings

- `DU` sets the unit label and the way values are entered and shown. The default `FIF` shows feet, inches and fractions. Bare distances in that mode are inches. A label such as `mm` leaves existing drawing coordinates as they are, so change it before drawing when the scale matters.
- `LS` sets the numbered layer. `LH` toggles a layer's visibility. Change to another layer before hiding the active one. Use `LH` with `500` to show all layers.
- `LT` selects solid (`0`) or dashed (`1`) lines. `LC` opens the colour list. There is also a palette above the drawing.
- `ZO` asks for the centre of the wider view. `ZA` is useful when a drawing is out of sight. `ED` erases the drawing after confirmation.

## Curves, lettering and blocks

- `AR` asks for the centre, start direction, end direction and radius, in that order. It goes counter-clockwise. `C3` takes the start and end first, then a shape point. `C4` takes start, two controls and end. The saved drawing keeps these shapes as short lines.
- `TH` takes two offsets. Set them before turning on Double Draw with `DD`. Use the normal line controls and press Escape when finished.
- `TZ` sets text size and `TA` sets its angle. `TP` places lettering. `DX` takes two reference points and the position of a horizontal dimension. The saved file keeps the strokes of lettering and the finished dimension graphics.
- `BC` creates a named block. Window the part, pick its reference point and give it a name. `BS` saves it as `.BLK`. Keep a copy of the block in the program’s `BLK` subdirectory to load it with `BL`. Use `BP` to pick and place it. `BA` sets the placement angle. Use line geometry for a reusable block. A circle-only selection gave a bad block file in this demo.

## Working from known coordinates

`DI` takes a text file of drawing instructions. Type its full name including `.DI` and press Enter. The program reads the commands and creates the shapes. For example, the following starts at a fixed origin, adds an uneven line in model coordinates and fits it to the display.

```text
OR;0,0
LI;17.25,23.5,93.75,51.25
ZA;
```

Save with `DS` after reading the file. Empty and circle-only drawings produced error 83 on save. Keep an ordinary line when setting up small test drawings.
