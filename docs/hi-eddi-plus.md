# Using Hi-Eddi Plus (Commodore 64, 1985), a German hi-res drawing program

[![A garden windmill](pictures/hi-eddi-plus.png)](https://youtu.be/sP5XrWcpBWo)

Hi-Eddi Plus (title screen: **HI-EDDI+ 1985 BY HANS HABERL**) is a hi-res drawing, simple CAD and sprite program for the
Commodore 64. The disk is headed `bestell-nr.90136` `m & t` (order number 90136, M&T: Markt & Technik, the publisher of the
German magazine 64'er). Its texts are German; the menu tablet's labels are mostly English.

There is no menu bar. You move a crosshair, **press a letter to choose a tool**, and **fire** (RETURN or joystick button) to use
it. SPACE shows a picture with all commands as fields you can fire on (the *menu tablet*).

There's a [film of drawing a garden windmill](https://youtu.be/sP5XrWcpBWo) in it.

## Contents
Starting · Controls · A first drawing · The menu tablet (every field) · Drawing tools · Blocks, stamps and sprites · Zoom ·
Text and fonts · Colour · Picture memories · Steps and stored positions · Animation · Disk and files · Printing · Other programs
on the disk · File formats · Traps · German words

## Starting
Load the program from its disk and run it:

    LOAD"HI-EDDI+",8
    RUN

In the emulator VICE (`x64sc`), attaching the disk image and autostarting `hi-eddi+` does the same. Keep true drive emulation
on. A joystick goes in **port 2**.

The title appears, then three questions. Answer with **J** (ja, yes) or **N** (nein, no):

| question | meaning | J | N |
|---|---|---|---|
| `FARBE (J/N)?` | colour? | colour pictures, 6 picture memories | black and white mode (7 picture memories) |
| `MENUE (J/N)?` | load the menu? | loads the menu tablet (file `menue`, about 25 seconds) | starts at once; SPACE then opens Zoom |
| `LOESCHEN (J/N)?` | erase? | clears the picture memories | keeps what is still in memory |

For normal work answer **J, J, J**. Keep the program disk in the drive until the tablet has loaded.

## Controls
| on the C64 | in VICE (default keyboard) | does |
|---|---|---|
| RETURN, or joystick button | Enter | **fire**: set a point, use the tool |
| cursor keys (with SHIFT: up / left) | arrow keys | move the crosshair by the current step |
| joystick in port 2 | your joystick or keyset | move pixel by pixel, getting faster |
| HOME | Home | crosshair to the top left corner |
| C= | Tab | the Commodore key |
| CTRL | left Ctrl | used in the text tool |
| RUN/STOP | Esc | stops painting and animation |

* **The step at start is 8 pixels.** `C=+F1` sets 1-pixel steps, `C=+F3` 8-pixel steps (see *Steps*). A cursor key held too
  long repeats.
* A proportional mouse or paddles in the port are read too.
* **SHIFT, C= or CTRL held while firing erases** with the drawing tools.
* SHIFT and C= are looked at when the program gets to the key. While it is painting or using the disk, wait: a key typed ahead
  can arrive without its SHIFT or C=, and then does something else (C=+F1 becomes F1, "jump to stored position").

## A first drawing
A rectangle, a circle and a line, saved and loaded again. Have a second, formatted disk ready for your pictures: the program
disk has only 8 blocks free. Coordinates: x 0 to 319 from the left, y 0 to 199 from the top.

1. Start the program and answer **J**, **J**, **J**. Wait for the tablet, then press **D** (the freehand tool): the tablet goes
   away and you are on the drawing picture, picture 2.
2. Press **C=+HOME**: the picture is cleared. The step is 8 pixels.
3. Rectangle: press **R**. Press **HOME**, then cursor right **5 times** and down **5 times** (that is point 40,40). Press
   **RETURN**. Press cursor right **12 times** and down **8 times** (136,104). Press **RETURN**. The rectangle appears.
4. Circle: press **C**. Press **HOME**, cursor right **25 times**, down **12 times** (200,96). Press **RETURN** (the centre).
   Press cursor right **6 times** (248,96). Press **RETURN** (a point on the circle).
5. Line: press **L**. Press **HOME**, cursor right **5 times**, down **20 times** (40,160). Press **RETURN**. Press cursor right
   **30 times** (280,160). Press **RETURN**.
6. Put your data disk in the drive. Press **C=+S**. A list appears; type **G** (hi-res picture). At `FILENAME:` type `FIRST` and
   press RETURN. Wait until the drive has stopped and the picture is back (about half a minute).
7. Switch off or reset (**C=+Q**). Put the program disk back and start the program again, answering **J**, **J**, **J**. Wait
   for the tablet.
8. Put the data disk in, press **C=+L**, type **G**, then `FIRST` and RETURN. Your drawing is back.

In VICE, leave the emulator properly or detach the disk after saving, so that the disk image is written and the file closed.

## The menu tablet
**SPACE** shows the tablet. **A second SPACE does not take you back: choose something.** Either press a command's key (a tool
letter such as D, a picture number, HOME), which leaves the tablet and runs it, or move the crosshair to a field with the
cursor keys or joystick and fire: that does what the field's key does. In the text tool, fire (RETURN) opens the tablet.

The tablet is **picture memory 1**: with `MENUE J`, don't draw over it unless you mean to. You work on pictures 2 to 6.

The fields, top left to bottom right:

| field | key | does |
|---|---|---|
| Draw (thin scribble) | D | freehand, 1 pixel |
| Draw (thick fish) | SHIFT+D | freehand with a thick pen |
| Line | L | straight line |
| Rec | R | rectangle |
| Circle | C | circle |
| Paint | P | fill an area |
| Spray | J | spray can |
| Move (two figures) | M | copy a block |
| Recall | ↑ | place the last block again |
| X · O · U | X, O, U then 2-6 | combine a picture with this one |
| figure → mirrored figure | SHIFT+M | mirror the picture left-right |
| figure → turned figure | SHIFT+T | turn the picture by 180° |
| Append | A | put the buffer down, keeping what is there |
| Stamp | S | put the buffer down, replacing |
| Get | G | pick up a 24×21 piece |
| Erase | E | erase a 24×21 piece |
| Zoom | SHIFT+SPACE | enlarged editor |
| Text (book) | T | type text |
| Text (turned, arrow) | Z | turn the writing direction |
| Zcopy | SHIFT+Z | copy the character set into the picture |
| C= sign | C=+Z | back to the built-in character set |
| Inv | I | invert the picture |
| Clear | SHIFT+HOME | despite its label, only puts the crosshair to the top left; to clear use **C=+HOME** |
| + · − | +, − | crosshair faster / slower |
| lamp | * | crosshair blinking on / off |
| 2 3 4 5 6 | 2-6 | show that picture |
| Copy | C=+2…6 | copy that picture into the current one |
| Exor | X, 2…6 | exclusive-or it in |
| Or | O, 2…6 | or it in |
| And | U, 2…6 | and it in |
| Walk | W | play the animation |
| Seq | SHIFT+W | set the animation sequence |
| Brush Foreground (16 colours) | F | pick that drawing colour and brush it |
| Brush Background (16 colours) | B | pick that paper colour and brush it |
| Total Foreground (16 colours) | SHIFT+F | the whole picture's drawing colour |
| Total Background (16 colours) | SHIFT+B | the whole picture's paper colour |
| Step 1 · 2 · 3 · 4 | C=+F1, F3, F5, F7 | choose the step set |
| Hor | H | set the horizontal step |
| Vert | V | set the vertical step |
| Dir | C=+D | disk directory |
| Load | C=+L | load |
| Save | C=+S | save |
| Disk | C=+C | disk command |
| Print | C=+P | print |

## Drawing tools
A tool stays chosen until you choose another. There is **no undo**: before something risky, copy the picture to a spare one
(show the spare with its number, then `C=+n` with the number of your picture).

* **D freehand** - hold fire and move. Fire once for a single dot. **SHIFT+D** uses a pen 3 pixels wide.
* **L line** - fire at the start, fire at the end.
* **R rectangle** - fire at one corner, fire at the opposite one.
* **C circle** - fire at the centre (a mark stays there), then at a point on the circle. The program widens it correctly for the TV screen, so it
  looks round (on the pixel grid it is not square). A circle may run off the screen; only the part on it is drawn.
* **P paint** - put the crosshair inside a closed outline and fire. **SHIFT+fire** paints a 50 % chequer pattern (a grey).
  It takes several seconds; wait. RUN/STOP stops it. With the crosshair outside the shape, everything outside is
  painted. In irregular shapes parts above or below a bulge can be left out: paint them with a second fire.
* **J spray** - hold fire: random dots in a square about 32 pixels across. With SHIFT it erases dots.
* **I** inverts the whole picture.
* **C=+HOME** clears the picture at once, without asking.

## Blocks, stamps and sprites
**M, copy a block:** fire at one corner, fire at the opposite corner. The block snaps to the 8×8 character grid and is shaded.
Then fire where its top left corner should go. The original stays. Each marked block gives **one copy**: the next fire starts marking a new block. For another copy of the same block, press **↑** and fire again: **↑** takes up the last block
again (it goes back to the picture the block came from). After a block has been defined, SHIFT+M and SHIFT+T work on that block
instead of the whole picture.

**The 24×21 buffer** is exactly one C64 sprite:
* **G get** - a 24×21 frame appears around the crosshair; fire copies what is inside into the buffer.
* **S stamp** - fire puts the buffer into the frame's place, replacing what is there.
* **A append** - like stamp, but keeps what is there (the two are OR-ed).
* **E erase** - fire erases the 24×21 area.

With G or S chosen, HOME puts the frame into the top left corner. The buffer is saved and loaded as a **sprite** (letter S).
To make a sprite file: draw it, press G, frame it, fire, then `C=+S`, `S`, a name. To see a loaded sprite: `C=+L`, `S`, name,
then press S and fire.

**SHIFT+M** mirrors and **SHIFT+T** turns by 180° **the whole picture**, not just the buffer (to mirror a buffer, use Zoom).

## Zoom (sprite editor)
**SHIFT+SPACE** shows the 24×21 area enlarged, with a life-size view beside it. From a drawing tool it edits the picture under
the crosshair; from G, S, A or E it edits the buffer. Fire sets a pixel; SHIFT+fire clears it.

| key | does |
|---|---|
| G | grid on/off |
| M | mirror left-right |
| R | rotate 90° clockwise |
| T | turn 180° |
| I | invert |
| SHIFT+HOME | clear the area |
| cursor keys | shift the content |
| O, U, X | OR, AND, exclusive-or with the second buffer |
| C | swap with the second buffer |
| B | border colour |
| * | blinking cursor |
| SPACE | leave |

## Text and fonts
First choose **8-pixel steps (C=+F3)**: after each character the crosshair advances by the horizontal step, so with 1-pixel steps
the letters are printed over each other. Put the crosshair where the text starts, press **T** and type.

While the text tool is chosen, plain and SHIFTed keys, and also C= keys, **are typed, not obeyed**. Commands need **CTRL**:
`CTRL+L` leaves for the line tool, `CTRL+D` for drawing, `CTRL+5` shows picture 5, and so on. Always do this before saving.

| key in the text tool | does |
|---|---|
| any character | type it |
| DEL | delete the character before the crosshair |
| CTRL+9 / CTRL+0 | reverse letters on / off |
| C= + SHIFT | switch upper case/graphics ↔ lower/upper case |
| CTRL+Z | turn the writing direction by 90° (four positions) |
| HOME, C=+HOME, cursor keys, F keys | as usual |
| RETURN | the menu tablet |

Outside the text tool, **Z** turns the writing direction.

**Your own font:** **SHIFT+Z** writes the character set into the current picture, 40 characters to a row, and from then on uses
*that picture* as the font. Edit the letter shapes right there (Zoom is handy). Save it with `C=+S`, `Z`, a name, and load it
with `C=+L`, `Z`. **C=+Z** goes back to the built-in font. The disk brings fonts named `*.zs`
(`griechisch.zs` Greek, `pica.zs`, `pica/gr.zs`); load them with Z.

## Colour
(After `FARBE J`.) Each 8×8 cell of a picture has one drawing colour (foreground) and one paper colour (background): two
colours per cell is the limit of C64 hi-res.

* **B** / **F** - each press steps to the next colour (the border shows it) and chooses the colour brush for the background /
  foreground: fire recolours the cell under the crosshair. With SHIFT held, the brush gives a cell its old colour back.
* **SHIFT+B** / **SHIFT+F** - the whole picture's background / foreground takes the border colour.
* On the tablet, each of the four long colour rows is 16 fields, one per colour, chosen directly. Left to right they are C64
  colour numbers 1, 15, 7, 13, 3, 14, 4, 10, 8, 5, 12, 6, 2, 9, 11, 0, that is from white to black.

Without colour mode B and F only change the border.

## Picture memories
* **2 … 6** show pictures 2 to 6 (you start on 2); nothing is lost when you switch. Picture 1 holds the menu tablet if it was loaded.
  In black and white mode there is also a picture 7; in colour mode its memory holds the colours.
* **C=+n** copies picture n into the current one.
* **X n** exclusive-ors, **O n** ORs, **U n** ("und") ANDs picture n into the current one.

## Steps and stored positions
There are four step sets for the cursor keys:

| key | set | pixels across × down |
|---|---|---|
| C=+F1 | 1 | 1 × 1 |
| C=+F3 | 2 | 8 × 8 (at start) |
| C=+F5 | 3 | 24 × 21 (sprite size) |
| C=+F7 | 4 | 160 × 96 |

**H** and **V** change the horizontal and vertical step of the current set: the program asks `SCHRITTWEITE F1 :` (step width,
with the F key of the current set); type a number and RETURN. This gives you a drawing grid of any pitch.

**SHIFT+F1/F3/F5/F7** remember the crosshair position, **F1/F3/F5/F7** jump back to it.

## Animation
* **SHIFT+W** asks `SEQUENZ:` (sequence). Type the frames and RETURN.
* **W** plays it in a window that shows other pictures in turn.

 The window has the size and place of the last M block, so define one first. In the sequence a digit 1-7 shows that
whole picture; a letter A-X shows a quarter of pictures 1-6 (A-D are the quarters of picture 1, E-H of picture 2, and so on);
`@` pauses. The default is `ABCDEFGHIJKLMNOPQRSTUVWX`. While it plays, **+** is faster, **−** slower, SHIFT steps or runs
backwards, **RUN/STOP** ends. Playing uses picture 7 (in colour mode 6) as work space, so keep nothing there.

## Disk and files
The program uses drive 8.

| key | does |
|---|---|
| C=+S | save |
| C=+L | load |
| C=+D | directory; any key goes back |
| C=+C | `COMMAND:` - send a DOS command, then RETURN; press RETURN again to go back |

Save and load first show

    G=GRAFIKBILD     hi-res picture (33 blocks)
    F=FARBBILD       colour picture (37 blocks; only in colour mode)
    S=SPRITE         the 24x21 buffer (1 block)
    Z=ZEICHENSATZ    character set (9 blocks)

Type the letter, then the name at `FILENAME:` and RETURN. A **G** file has no colour: it loads with the colours the picture has
now. An **F** file brings its colours. Loading replaces the current picture. To replace a file, scratch it first:
`C=+C`, `S0:NAME` (several at once: `S0:ONE,TWO`). To format a new disk: `N0:PICTURES,01`; initialise: `I0`.
After a failed load the program shows the drive's message (such as `62, FILE NOT FOUND,00,00`); press a key.

 A file loaded with G whose first bytes are `CBM80` is a **program extension** and is started.

A directory holds: 664 blocks on an empty disk, so 20 hi-res or 17 colour pictures.

## Printing
**C=+P** loads the printer driver, the file `over2`, **from the program disk**, so put that disk back first. Save your picture
before printing.

The disk's driver is for the **Commodore VC1525 / MPS801** (also MPS803). For another printer, leave Hi-Eddi, keep the program
disk in the drive and do `LOAD"DRUCKER",8` and `RUN` ("Druckeranpassung", printer adaptation). It replaces `over2` on the disk,
so work on a copy. Its choices:

| number | printer |
|---|---|
| 0 | Commodore VC1526 / MPS802 |
| 1 | Commodore VC1525 / MPS801 / MPS803, Star NL-10 with Commodore interface |
| 2 | Epson RX-80 |
| 3 | Epson FX-80, BMC BX-100, Star SG-10, SD-10, SR-10 (IBM mode) |
| 4 | Shinwa CP-80, Mannesmann MT-80, BMC BX-80, Speedy |
| 5 | other Epson-compatible printers |

For 2-5 it asks for the device address (`Geraeteadresse`, 4-7), the secondary address (`Sekundaeradresse`; the examples given
are 1 for Data Becker and Wiesemann interfaces, 12 for Görlitz) and whether a line feed must follow each carriage return. A
printer on the user port is found by itself: just press RETURN at both address questions. For 5 you also type the printer's
control sequences (`ESC`, characters in quotes, or decimal numbers).

With the VC1525 driver the questions are:

1. `BILDNUMMER:` - the picture's number, RETURN (with the tablet loaded you start on picture 2).
2. `DRUCKEN (J/N)?` - print? Type J.
3. `BILDUNTERSCHRIFT:` - a caption under the print; type it and press RETURN.
4. `NOCHMAL (J/N)?` - again? N goes back to the picture.
 The MPS802 and Epson drivers ask `NUMMER 1.BILD:` and `NUMMER 2.BILD (0 = NUR 1 BILD):` to print two pictures
side by side; the Epson driver also offers `DOUBLE STRIKE` and `PLOT-MODE`.

In VICE, give device 4 a printer with the `raw` driver and text output to a file to collect what the program sends.

## Other programs on the disk
**MENUEMAKER** - makes your own menu tablet.
1. Draw the tablet in Hi-Eddi as a picture of 20 × 12 fields of 16 × 16 pixels and save it (G) as `MENUE.PIC`.
2. Leave Hi-Eddi, `LOAD"MENUEMAKER",8`, `RUN`, insert the disk with `MENUE.PIC` and press a key.
3. A cursor steps through the 240 fields. On each, type the command it stands for, e.g. `D` for Draw or C= and `D` for the
   directory. **RETURN** gives a field that does nothing; DEL goes back. For picture commands it asks `Bildnummer` (picture
   number, RETURN for none), for colour commands `Farbnummer` (C64 colour 0-15).
4. At `Die Menuetafel ist fertig!` (the menu tablet is ready) insert the target disk. The old `MENUE` is renamed `MENUE.ALT`
   and the new one saved as `MENUE`. `Noch eine Kopie (j/n)` asks whether to save another copy; `n` ends the program.

**DRUCKER** - printer adaptation, above.

**EXT** - "extended disk-system": loads pictures made with other programs. It is an extension of Hi-Eddi, not a BASIC program.
Save your picture first. In Hi-Eddi press `C=+L`, `G`, and type `EXT` (with the program disk in the drive). The picture comes back
empty; from then on **C=+L shows the extended menu**:

| key | file type |
|---|---|
| G | `GRAFIKBILD (SW)` black and white picture |
| B | `BITMAP-COMPANDER` |
| F | `FARBBILD` colour picture |
| A | `ADVENTURE-GRAFIK-SYSTEM` |
| K | `KOALA PAINTER` |
| L | `BLAZING PADDLES` |
| P | `PAINT MAGIC` |
| D | `DOODLE` |
| Z | `ZEICHENSATZ` character set |
| S | `SPRITE` |
| M | `MACRO` |

followed by `FILENAME:`.

**PIC-LOADER** and **GET PICTURE** - BASIC programs that show how to display a saved picture from your own programs
(`SYS 900,"NAME"`).

Also on the disk: character sets `*.zs`; pictures of fonts `*.cs` (`analog`, `digital`, `antic`, `modern`, `bocklin`,
`fraktur`, `rahmen` = frames) and sample pictures `*.pic` (load them with G); and `3d-clips`, `netzgrafik`, `bmc-$9e00`, `ags`.

## File formats
All are PRG files: a two-byte load address, then a plain memory dump. No header, no compression.

| save letter | load address | bytes after it | content |
|---|---|---|---|
| G | $2000 | 8192 | hi-res bitmap (8000 bytes) + 192 spare bytes |
| F | $2000 | 9216 | the same, then 1024 bytes of colour |
| S | $0380 | 63 | sprite, 3 bytes a line, bit 7 left |
| Z | $2000 | 2048 | 256 characters of 8 bytes |

* **Bitmap:** 40 × 25 cells of 8 bytes, left to right, top to bottom; byte n of a cell is its line n; bit 7 is the left pixel;
  1 = ink. Pixel (x, y) is in byte `(y//8)*320 + (x//8)*8 + y%8`, mask `0x80 >> (x%8)`.
* **Colour (F):** one byte per cell at offset 0x2000 + row×40 + column; high nibble ink, low nibble paper, C64 colour numbers.
* **The menu tablet** (`menue`) is a G picture. In its last bitmap rows, at offset 0x1E00, are 240 pairs (flags, key), one per
  field, and at 0x1FE0 the mark `CBM80`. Flags: 1 SHIFT, 2 C=, 4 CTRL, 64 = field does nothing, 128 + 4×colour + SHIFT for a
  colour field; `key` is the C64 keyboard matrix code. For the X, O and U fields the flags byte is the matrix code of the
  picture's digit.
* The program does not check what it loads; only address and length tell the types apart.

## Traps
* **C=+Q resets the computer at once, without asking.** Everything not saved is lost.
* **C=+HOME clears the picture at once.** No undo anywhere.
* SHIFT+HOME and the tablet's "Clear" do not clear the picture; C=+HOME does.
* SPACE opens the tablet but does not close it.
* **C** alone is Circle, **C=+C** the disk command; **P** is Paint, **C=+P** Print.
* In the text tool, commands need CTRL, or they are typed into the picture.
* The program disk has only 8 blocks free: save to a data disk, and put the program disk back before printing.
* SHIFT+M and SHIFT+T change the whole picture.
* Wait for painting and disk access to finish before typing.
* Don't keep anything in picture 1 (menu tablet) or in the last picture if you use animation.

## German words
| on screen | meaning |
|---|---|
| FARBE (J/N)? | colour (yes/no)? |
| MENUE (J/N)? | menu (yes/no)? |
| LOESCHEN (J/N)? | erase (yes/no)? |
| G=GRAFIKBILD | hi-res picture |
| F=FARBBILD | colour picture |
| S=SPRITE | sprite |
| Z=ZEICHENSATZ | character set |
| FILENAME: / COMMAND: | name / disk command |
| SEQUENZ: | sequence |
| SCHRITTWEITE F1: | step width |
| BILDNUMMER: | picture number |
| DRUCKEN / NOCHMAL | print / again |
| BILDUNTERSCHRIFT: | caption |
