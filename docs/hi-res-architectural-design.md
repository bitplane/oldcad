# Using Hi Res Architectural Design (Apple II, 1982)

[![A pool table in a back room](pictures/hi-res-architectural-design.png)](https://youtu.be/rzDG3121qFg)

Hi Res Architectural Design, by Don Fudge and published by Avant-Garde Creations (Eugene, Oregon), draws house floor plans on the Apple II hi-res screen. You move a cursor with the two game paddles, draw walls with single keys, stamp doors, baths, stairs and other ready-made shapes, add lettering and save the screen to disk. The screen shows lengths in feet (or inches, or metres) as you draw. It is written in Applesoft BASIC and runs under DOS 3.3.

It is a picture editor, not an object editor: once something is drawn it is only dots on the 280 by 192 screen. Nothing can be selected or moved, and there is no undo. You correct a mistake by drawing black over it.

There's a [film of drawing a pool table in a back room](https://youtu.be/rzDG3121qFg) in it.

## What you need

- An Apple II with Applesoft BASIC (for example a IIe), a 5.25-inch drive and DOS 3.3 (the program disk boots by itself).
- **Paddles** 0 and 1: paddle 0 moves the cursor left and right, paddle 1 up and down. A joystick works as the same two controls, but one that springs back to the middle takes the cursor with it: switch the self-centring off if you can. There is no keyboard control of the cursor. In an emulator, choose paddles or an analog joystick.
- Button 0 (the paddle button; Open-Apple on a IIe) stamps a shape. The space bar does the same.
- **Caps Lock down.** The commands are capital letters.
- **A second DOS 3.3 disk for your pictures.**

## Disks: read this first

The program says on its save screen: **"DO NOT TRY TO SAVE PICTURES ON THE PROGRAM DISK."** Keep the program disk unchanged and save to a disk of your own.

To make a picture disk, boot DOS 3.3 (or leave this program with `0`, then `2`), put a blank disk in the drive and type `NEW`, then `INIT HELLO`. **INIT erases the disk.** A picture takes 34 sectors, so one disk holds about 14.

With two drives: type the name **in quotes** with the drive, `"PLAN,D2"`. DOS then keeps using drive 2 until you load or save with `,D1`, so do that before menu `0` (see Traps).

With one drive: start the program from its own disk, then swap your picture disk in before the first save, load, delete or catalog. The program is all in memory by then. **Put the program disk back before you press `0`** (see Traps).

## Starting

1. Boot the program disk. A title screen appears; press any key.
2. `(1) HI-RES ARCHITECTURAL DESIGN  (2) QUIT`: type `1`.
3. After the program has loaded its two shape files you see **MENU FOR ARCHITECURAL DESIGN** (so spelled).

## The menu

Type one character at `(0-B):`; no RETURN.

| Key | Menu line | What it does |
|---|---|---|
| `0` | GO TO MAIN MENU | Back to the two-line first menu. Needs the program disk in the drive. |
| `1` | DRAW FLOOR PLAN | Drawing mode (below). RETURN comes back. |
| `2` | DELETE FLOOR PLAN | Asks `FILE NAME TO DELETE:` and deletes that file **without asking again**. RETURN alone aborts. It can delete any unlocked file on the disk. |
| `3` | PRINT OUT FLOOR PLAN | See Printing. |
| `4` | SEE DISK CATALOG | Lists the disk; any key returns. |
| `5` | INSERT EXTRA LABELS | Lettering on the drawing. |
| `6` | SAVE PICTURE TO DISK | Saves the screen. |
| `7` | GET STORED PICTURE FROM DISK | Loads a saved screen. |
| `8` | ERASE SCREEN | `SURE YOU WANT TO ERASE? (Y/N)`: type `Y` and RETURN. RETURN alone or anything else keeps the drawing. Afterwards you see the empty screen; press a key. |
| `9` | VIEW SCREEN | Shows the drawing; any key returns. |
| `A` | GIVE NEW SCREEN SCALE | How many feet the width of the screen stands for, 1 to 800 (100 at the start). |
| `B` | GIVE NEW SHAPE SCALE | Size of shapes and lettering, 0 to 255 (1 at the start). From 2 up shapes are drawn with gaps: an open door comes out dashed. The solid square `M` stays recognizable at 1; use lines for anything big. |

## Drawing

Press `1`. A small blinking cursor follows the paddles. The bottom four lines show, measured **from the last point you drew** (at the start: from the top left corner of the screen):

- `UP/DOWN` and `SIDEWAYS`: the vertical and horizontal distances (no sign: they do not say which direction);
- `ANGLE` and `90-ANGLE`: the slope of the line to the cursor, from the horizontal, and its complement;
- `DIAGONAL`: the straight distance;
- `SCALE`: the screen scale in feet.

The last point is where the last dot, line or shape was put. These four lines cover the bottom 32 rows of the picture; `*` shows the whole screen, and `*` again brings the figures back.

### Drawing keys

| Key | Action |
|---|---|
| `.` | Dot at the cursor. This is how you begin a line somewhere new. |
| `-` | Thin line from the last point to the cursor. |
| `,` | Thick line (5 dots) from the last point. Corners have a small notch. |
| `<` | Thick line with good corners: walls. The line is shifted 2 dots back towards its start, so lines drawn one after another close up. |
| `;` | Dotted line (a dot every third position). |
| `/` | Colour: `LINE COLOR? (0-7):`, type one digit. |
| `*` | Full screen / figures at the bottom. |
| `+` | Figures in feet and inches / in decimal feet. |
| `=` | Shows the figures, and the scale, in metres until you press a key. |
| `:` | Switches shapes between DRAW and XDRAW; a message says which; press a key. |
| `ESC` | Choose a shape by number. |
| `A`–`Z` | Choose a shape by letter. |
| `SPACE` or button 0 | Stamp the chosen shape. |
| `RETURN` | Back to the menu. |

Each line starts at the last point and ends at the cursor, which becomes the new last point, so walls are drawn corner to corner. Nothing stretches on screen before you press the key: judge by the cursor and the figures.

A thick line is not drawn at all if `<` is used with an end within 2 dots of the screen edge along the line.

### Shapes

Press a letter, or `ESC`, type a number (1–76) and RETURN. The shape blinks and follows the paddles. Then:

- `SPACE` or button 0 stamps it;
- `ESC` drops it without drawing;
- **any other key turns it a quarter turn clockwise.** Four turns bring it back.

The figures at the bottom do not change while a shape blinks: if you need them, move the cursor into place first, then press the shape's key and stamp without touching the paddles.

One key press stamps one copy; press the letter again for the next. **The turn is remembered**: the next shape comes up turned the same way, until you turn it back (turn until it looks right).

At the number question, RETURN with nothing typed shows five pages of help (commands, letters, numbers) and then asks again. There is no other way out of the question: type any number, then `ESC`.

Shapes are always white, whatever the line colour. In XDRAW mode (`:`), stamping a shape on top of the same shape in the same place removes it; this is the nearest thing to undo, but only for shapes.

**Erasing.** `E`, `X`, `Y` and `Z` stamp black squares of 3, 4, 5 and 16 dots. To rub out a length of wall or line, draw over it in colour 0: `/` `0`, `.` at one end, `,` or `-` to the other, then `/` `3`.

### Letter keys

| Key | Shape | No. | Key | Shape | No. |
|---|---|---|---|---|---|
| `A` | arc, 1/8 circle | 35 | `N` | solid square, huge | 67 |
| `B` | bathtub | 53 | `O` | open door | 70 |
| `C` | curved stairs | 73 | `P` | pillar | 55 |
| `D` | door | 69 | `Q` | square | 9 |
| `E` | erase, small | 64 | `R` | rectangle | 13 |
| `F` | arc, 1/4 circle | 19 | `S` | scale marker | 68 |
| `G` | arc, 1/4, dotted | 27 | `T` | toilet | 49 |
| `H` | arc, 1/8, dotted | 43 | `U` | big circle | 8 |
| `I` | circle | 5 | `V` | big rectangle | 16 |
| `J` | steps/stairs | 75 | `W` | washbowl | 51 |
| `K` | solid square, small | 64 | `X` | erase, medium | 65 |
| `L` | solid square, medium | 65 | `Y` | erase, large | 66 |
| `M` | solid square, large | 66 | `Z` | erase, huge | 67 |

### All shapes by number

Size is width × height in screen dots at shape scale 1, as first shown (not turned). At the starting screen scale of 100 feet, 14 dots are 5 feet. The "cursor at" column says which part of the shape sits on the cursor.

| No. | Shape | Size | Cursor at |
|---|---|---|---|
| 1 | feet mark | 1×3 | left of it |
| 2 | inches mark | 3×3 | left of it |
| 3 | degree sign | 3×3 | left of it |
| 4 | "m" (metres) | 5×5 | top left |
| 5, 6, 7, 8 | circles: small, medium, larger, big | 5, 7, 10, 17 across | bottom middle |
| 9, 10, 11, 12 | squares: small, medium, larger, big | 5, 9, 13, 21 | bottom middle |
| 13, 14, 15, 16 | rectangles: small to big | 4×6, 6×8, 7×11, 11×17 | bottom middle |
| 17–24 | quarter-circle arcs, small to large | 4×4, 7×7, 10×10, 15×15, 20×20, 24×25, 29×30, 33×34 | lower left end |
| 25–32 | quarter arcs, dotted | 4×4, 7×7, 10×10, 16×15, 20×20, 29×27, 26×28, 33×34 | lower left end |
| 33–40 | eighth-circle arcs, small to large | 2×3, 3×5, 3×6, 5×10, 6×13, 8×18, 9×20, 11×24 | lower end |
| 41–48 | eighth arcs, dotted | 2×3, 4×5, 3×7, 6×11, 6×13, 8×17, 10×21, 11×23 | lower end |
| 49 | toilet | 8×7 | near the bottom middle |
| 50 | toilet, diagonal | 8×8 | inside |
| 51 | washbowl | 8×6 | near the bottom middle |
| 52 | washbowl, diagonal | 10×10 | inside |
| 53 | bathtub | 8×16 | bottom middle |
| 54 | bathtub, diagonal | 16×16 | lower part |
| 55, 56, 57, 58 | pillars (filled circles): small to big | 4, 7, 11, 13 | near the bottom middle |
| 59 | outlet, 110 V | 7×11 | inside |
| 60 | outlet, 220 V | 9×9 | bottom middle |
| 61 | wire jump | 3×9 | bottom |
| 62 | light fixture | 7×7 | inside |
| 63 | "user definable" (a filled round symbol as supplied) | 11×11 | inside |
| 64, 65, 66, 67 | solid squares: small to huge | 3, 4, 5, 16 | inside, near the bottom |
| 68 | scale marker (ruled bar) | 33×4 | middle of the bar |
| 69 | door | 3×9 | bottom |
| 70 | open door (diagonal) | 9×9 | lower end |
| 71 | solid door | 3×11 | bottom |
| 72 | open solid door | 11×11 | lower end |
| 73 | curved stairway | 16×16 | bottom left |
| 74 | curved stairway, diagonal | 15×19 | left point |
| 75 | steps/stairs | 15×7 | bottom left |
| 76 | stairs, diagonal | 16×16 | left point |

Turns are made about the cursor point, so a turned shape lies on a different side of the cursor. A door (69) as first shown stands up from the cursor; after one turn it lies to the right of it, after two it hangs below, after three it lies to the left.

## A first floor plan, key by key

A 60 by 40 foot house with two main rooms and a bathroom. Start with the program freshly loaded (so no shape is turned and the scales are 100 and 1). Press `1`.

For each step, turn the paddles until `SIDEWAYS` and `UP/DOWN` read the figures given (within about a quarter of a foot), in the direction given, **from the previous step's point**, and only then press the key (for a shape: press its key and `SPACE` without touching the paddles, because the figures stand still while a shape blinks). In step 1 they are measured from the top left corner of the screen. A dash means no movement in that direction.

| Step | Sideways | Up/down | Then press |
|---|---|---|---|
| 1 | 15 right | 10 down | `.` |
| 2 | 60 right | — | `<` |
| 3 | — | 40 down | `<` |
| 4 | 60 left | — | `<` |
| 5 | — | 40 up | `<` |
| 6 | 30 right | — | `.` |
| 7 | — | 40 down | `,` |
| 8 | 17.5 right | 40 up | `.` |
| 9 | — | 17.5 down | `,` |
| 10 | 12.5 right | — | `,` |
| 11 | | | `/` then `0` (black: the next lines cut openings) |
| 12 | 52.5 left | 17.5 up | `.` |
| 13 | 10 right | — | `,` |
| 14 | 20 right | 40 down | `.` |
| 15 | 10 right | — | `,` |
| 16 | 17.5 left | 12.5 up | `.` |
| 17 | — | 5 down | `,` |
| 18 | 17.5 right | 25 up | `.` |
| 19 | — | 5 down | `,` |
| 20 | 47.5 left | 2.5 down | `.` |
| 21 | — | 10 down | `,` |
| 22 | | | `/` then `3` (white again) |
| 23 | 7.5 right | 25 up | `.` |
| 24 | 10 right | — | `-` |
| 25 | 17.5 left | 15 down | `.` |
| 26 | — | 10 down | `-` |
| 27 | 37.5 right | 15 down | `O` then `SPACE` |
| 28 | 7.5 left | 7.5 up | `D` then `SPACE` |
| 29 | 27.5 right | 25 up | `B` then `SPACE` |
| 30 | 7.5 left | 2.5 up | `T` then `SPACE` |
| 31 | 2.5 right | 10 down | `W` then `SPACE` |
| 32 | 40 left | 12.5 down | `ESC`, `8`, `RETURN`, then `SPACE` |
| 33 | 5 left | 1.8 up | `ESC`, `5`, `RETURN`, then `SPACE` |
| 34 | 10 right | — | `ESC`, `5`, `RETURN`, then `SPACE` |
| 35 | 20 right | 18.2 up | `R` then `SPACE` |
| 36 | 5 left | 7.5 down | `J` then `SPACE` |
| 37 | 15 right | 2.5 up | `D`, then `R` once (turns the door), then `SPACE` |

Press RETURN for the menu. Now the lettering. For each word: `5`, `H`, type the word, RETURN, press a key, turn the paddles until the word is where you want it, press a key to print it, and press a key again to return to the menu.

- `LIVING` in the middle of the large left room
- `KITCHEN` in the middle of the right room
- `BATH` in the small room top right, under the toilet
- `60' X 40'` under the house

Save it: put your picture disk in the drive, `6`, type `PLAN`, RETURN. Look at it with `9`. To bring it back another day: start the program, insert the picture disk, `7`, `PLAN`, RETURN.

## Lettering (menu 5)

1. `HORIZONTAL OR VERTICAL LABEL? (H/V):` RETURN here goes back to the menu. A vertical label is turned a quarter turn clockwise and reads from top to bottom.
2. `LABEL:` type the text and press RETURN. The left arrow takes back one character. **If it would leave nothing** (arrow with only one character typed), or if you press RETURN on an empty label, you are thrown back to the menu.
3. `USE PADDLES TO POSITION LABEL; HIT P TO PRINT LABEL`: press a key to see the drawing.
4. The text blinks and follows paddle 0 and 1 (its top left corner is at the cursor; long labels blink slowly). **Any key prints it**, not only P. There is no way to cancel here; the button does nothing.
5. The printed label stays on view; press a key for the menu.

Letters are 6 dots wide and 7 high, one every 7 dots, so a line holds 39. Only capitals exist. Besides `A`–`Z`, `0`–`9` and space you can type `.,:; ! ? - + / = ( ) $ %`, and four signs for dimensions: `'` feet, `"` inches, `@` degrees, `]` metres. Other characters (such as `# & < > [ ^ *`) print nothing and leave a gap; some beep.

Lettering is drawn by inverting the dots (XDRAW): over a white wall it shows black, and **printing the same label again in exactly the same place removes it**.

**A label that begins with a space is an eraser**: each space in it blanks one character cell, while the other characters print as usual.

Keep the shape scale at 1 for lettering: at 2 or more the letters grow but their spacing does not, and they pile on each other.

## Scales

**Screen scale (A)** changes only the figures on screen, never the drawing. The starting value, 100 feet across 280 dots, suits the shapes: a door comes out about 3 feet and a bathtub 6 feet long. Both directions use the same figure per dot; an Apple II's dots are not quite square, so circles and lengths may look a little different across and down on a real screen.

**Shape scale (B)** enlarges shapes (and lettering) by whole numbers. 0 counts as 256.

Both questions say `HIT RETURN TO LEAVE SCALE AS IT IS`, but **RETURN only asks again** (and forgets the old value): type a number.

## Colours

| Number | Colour |
|---|---|
| 0 | black (erases) |
| 1 | green |
| 2 | violet |
| 3 | white (the start) |
| 4 | black |
| 5 | orange |
| 6 | blue |
| 7 | white |

The colour applies to dots and lines. **Anything that is not a digit, including RETURN, gives black.** These are Apple II hi-res colours: a coloured dot can only sit on every other column, so thin vertical or steep lines in colour may vanish (the program draws them two dots wide for that reason), colours disturb each other when close, and even white single vertical lines show a coloured tinge on a colour screen. For plans, use white, and a monochrome screen if you have one.

## Saving, loading and deleting

A save or a load takes more than ten seconds. Wait until the drive stops before you change disks or switch off, or the file is cut short.

- **Another drive:** at any name question type the name with the drive, in quotes: `"PLAN,D2"`. Without quotes everything after the comma is dropped.
- **Save** (`6`): shows `CURRENT FILE NAME:` (the last name used) and asks `PICTURE NAME:`. RETURN alone aborts. An existing file of the same name is **overwritten without asking**.
- The file is an ordinary DOS 3.3 binary file, the whole hi-res screen (`A$2000, L$2000`, 8192 bytes, 34 sectors). From BASIC, `BLOAD PLAN,A$2000` after `HGR` shows it.
- **Load** (`7`): the picture replaces the whole screen (pictures cannot be merged). It is shown until you press a key. You can then go on drawing on it.
- **Delete** (`2`): no confirmation.
- Errors are mostly silent. A wrong name shows `FILE NOT FOUND! TRY AGAIN...` briefly and returns to the menu. A full or write-protected disk returns to the menu without saying anything, so check with `4` after saving.

## Printing (menu 3)

The program does not know your printer. It asks you to type the control characters that make your printer interface card print hi-res page 1 as graphics, ending with RETURN, then sends them to the card in slot 1 (`PR#1`) and switches back. Turn the printer on first. What to type is in your card's manual; many graphics cards use `CTRL-I` followed by a letter. A card without a screen-dump command cannot print the plan. Without a printer card in slot 1 the program stops dead after you press RETURN and you have to start again: save your drawing first. You can also print a saved picture with any other hi-res printing utility.

## Elevations and other views

The menu offers floor plans only. There are no elevation, perspective or landscape modes; you can of course draw such a view yourself with the line keys.

## Sample pictures on the program disk

Load them with `7`: `HOUSE` (a ground floor), `HOUSE2` (upstairs), `DECK HOUSE`, and `OO` (a blank screen). They show what the shapes and lettering are meant for.

## Traps

- **Menu `0` can delete your last picture.** `0` looks for the program on the current disk. If your picture disk is in the drive it fails, says `FILE NOT FOUND!`, and then **deletes the file you last saved or loaded**. The same happens with two drives while drive 2 is the current one. Put the program disk back (and get back to drive 1) before pressing `0`. (Switching off is just as good a way to stop.)
- Save to your own disk, never to the program disk.
- **Caps Lock.** A small letter in drawing mode does not choose its own shape: it brings up the last shape chosen, always in white, even if that was an eraser.
- `RETURN` while a shape is blinking turns it; it does not go to the menu.
- A shape stays turned for the next one.
- RETURN at the colour question means black.
- RETURN does not leave the scale questions.
- When a line is exactly vertical, `ANGLE` and `90-ANGLE` keep their earlier values instead of showing 90 and 0.
- The blinking cursor moves 1.09 dots for each paddle step, so about one column in twelve cannot be reached.
- Menu 8 and menu 7 replace the whole screen: save first.
- Ctrl-C or an error drops you at the menu; the drawing stays, and the colour and shape turn settings may be reset.
