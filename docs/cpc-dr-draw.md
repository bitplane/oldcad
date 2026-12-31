# Using DR Draw 1.0.1 (Amstrad CPC 6128, CP/M Plus, 1985)

[![A crop rotation chart](pictures/cpc-dr-draw.png)](https://youtu.be/c8gI34LfVTQ)

DR Draw is Digital Research's drawing program for diagrams, plans and charts (copyright 1984; the CPC version 1.0.1 is dated 11 November 1985 inside the program). Menu words, prompts and messages quoted here are the program's own (several are read from its message files `DRMSG40.TXT` and `DRMSG80.TXT`); what Zoom Out, Pan, Layout, Redraw, Plotter and the two screen outputs do is taken from those names.

A picture is made of separate objects (lines, filled shapes, circles, arcs, text, markers, bars) that you can select, move, copy, restyle and delete. It draws through GSX, Digital Research's graphics layer, so it needs driver files as well as the program. Pictures are saved as `.PIX` files.

There's a [film of drawing a crop rotation chart](https://youtu.be/c8gI34LfVTQ) in it.

## What you need

- An Amstrad CPC 6128 with two drives, or an emulator of one.
- The **CP/M Plus system disk, side 1** that came with the 6128 (the one with `C10CPM3.EMS` on it). Without CP/M Plus the program does not run.
- Both sides of DR Draw. Neither side boots: they are data-format disks.
  - Side 1: `DRAW.COM`, `GSX.SYS`, `ASSIGN.SYS`, screen drivers `DDMODE1.PRL` and `DDMODE2.PRL`, `ASSIGN2.CPC`, `KEYS.DRW`, `PIP.COM`, `SUBMIT.COM`, and files for the Amstrad PCW (`*.PCW`, `DDSCREEN.PRL`, `*.8`, `*8256.SUB`) that a CPC does not use.
  - Side 2: `DRAW.001` to `DRAW.009` (parts of the program), `DRMSG40.TXT` and `DRMSG80.TXT` (menu and message texts), `FONTA.BIN`, `FONTB.BIN`, `FONTC.BIN` (lettering) and a sample picture, `SAMPLE1.PIX`.
- Only for printing: a GSX printer driver, for example `DDFXLR7.PRL` (Epson) from side 3 of the CPC 6128 system disks.

## Running it today

In the Caprice32 emulator choose a CPC 6128 and put disk A in drive A and disk B in drive B. The PC's cursor keys, Space, Return and Shift work as the CPC keys. Some versions of Caprice32 keep changes to a disk only in memory: save the disk image from the emulator's menu (F1) before you quit, and check that a saved picture is still there after a restart.

## Setting up the two working disks

Work on copies, never on the originals. You end up with:

- **Disk A**, the boot disk: CP/M Plus side 1 with `DRAW.COM`, `DDMODE1.PRL` and `DDMODE2.PRL` added.
- **Disk B**, the working disk: DR Draw side 2 with `ASSIGN.SYS` and `GSX.SYS` added. Your pictures are saved here.

**Step 1.** Put a copy of CP/M Plus side 1 in drive A and a copy of DR Draw side 1 in drive B. At the BASIC prompt type `|CPM`. When `A>` appears, make room on disk A (answer `Y` when asked):

    ERA *.COM
    ERA BANKMAN.*

Then copy what is needed, using the `PIP` program from the DR Draw disk:

    B:PIP A:=B:DRAW.COM
    B:PIP A:=B:DDMODE1.PRL
    B:PIP A:=B:DDMODE2.PRL
    B:PIP A:=B:ASSIGN.SYS
    B:PIP A:=B:GSX.SYS
    B:PIP A:=B:PIP.COM

**Step 2.** Put a copy of DR Draw side 2 in drive B in place of side 1 and press Control+C, so that CP/M notices the new disk. Then:

    PIP B:=A:ASSIGN.SYS
    PIP B:=A:GSX.SYS

Why this layout: DR Draw looks for `ASSIGN.SYS` and for its own parts on the **current** drive, and `ASSIGN.SYS` as supplied looks for the screen drivers on drive **A:**.

## Starting

1. With disk A in drive A and disk B in drive B, type `|CPM` at the BASIC prompt.
2. Type `B:`
3. Type `A:DRAW`

Loading takes a while. The main menu is two boxes at the top of a black screen, with the words `Cre Rec Edit Save Dir Outp Exit` in the upper one. If `ASSIGN  .SYS not found` appears, or nothing but empty boxes, you are not on the drive that holds `ASSIGN.SYS` and the `DRAW.00n` files.

## Pointer, PICK and DONE

| Key | Does |
|---|---|
| Cursor keys | move the cross pointer in coarse steps |
| Shift + cursor keys | move it in fine steps |
| Space | **PICK**: choose a menu word or place a point |
| Return | **DONE**: finish an operation, or go back one level |

To use a menu, move the pointer onto a word and press PICK. The line under the menu then shows a second menu or a prompt saying what to do next. DONE at the edit menu takes you back to the main menu.

The program is slow by today's standards: after a command, wait until the screen and the prompt have stopped changing before you press the next key. Do not use the cursor keys while a prompt asks you to type a name: they put stray characters into the name.

`KEYS.DRW` (load it with `SETKEYS KEYS.DRW` before starting) makes one joystick fire button send Return. This is read from the file.

## A first drawing

Start the program as above.

1. PICK `Cre`. At `Picture filename?` type `FIRST` and press Return. A grid of dots is drawn and the edit menu appears: `Add Chng Sel Move Copy Undl Del`.
2. PICK `Add`, then `Line`. Move the pointer into the grid and PICK the start of the line, move and PICK the next corner, and so on. Press DONE. The new line is shown **selected**: a dashed box with stars at its corners (the box is not part of the drawing).
3. PICK `Add`, then `Poly`. PICK three corners and press DONE. The shape is closed and filled solid.
4. With the shape still selected, PICK `Chng`, then `Styl`. A strip of fill patterns replaces the second menu. PICK the first, empty box: only the outline remains.
5. PICK `Add`, then `Text`. PICK where the text starts, type it, press Return, then press DONE.
6. Press DONE to go back to the main menu.
7. PICK `Save`. It shows the name you gave followed by `? (or type new name)`: press Return.
8. PICK `Exit` to return to CP/M.

To open it again, start the program (`A:DRAW`), PICK `Rec`, type `FIRST` and press Return. The picture comes back with its first object selected.

## Main menu

| Item | Use |
|---|---|
| `Cre` | **Create** a new picture: asks `Picture filename?` |
| `Rec` | **Recall** (load) a picture from disk: asks `Picture filename?`. Type the name without `.PIX` |
| `Edit` | go back to the picture in memory. After `Save` there is none: it says `No active picture file, press DONE` |
| `Save` | **Save** the picture in memory. Shows `name? (or type new name)`: press Return to keep the name, or type another to save a copy under it |
| `Dir` | **Directory**: asks `On which drive?`. Type a drive letter, for example `B`, and press Return. The picture names are listed in columns, with `DIRECTORY complete, press DONE` |
| `Outp` | **Output**: draw a saved picture on a device (see Printing) |
| `Exit` | leave to CP/M. Save first |

**Saving takes the picture out of memory.** To go on working on it after `Save`, PICK `Rec` and load it again.

If a picture is still in memory when you load or create another, the program asks `Abandon active picture file? (Y/N)`. Type `Y` or `N` **and press Return**.

On the 80-column screen the words are written out: Create, Recall, Edit, Save, Directory, Output, Exit (from `DRMSG80.TXT`).

## Edit menu: Add

`Add` shows `Text Poly Circ Arc Line Mrkr Bar`.

| Item | Prompts and what happens |
|---|---|
| `Text` | `PICK start, type, RETURN; DONE finishes`. The point is the left end of the base line. Press Return at the end of the text, then DONE. Typing also moves the cross, so place it again before the next pick. A text that would run over the edge of the page is not drawn |
| `Poly` | `PICK points, press DONE when finished`. DONE closes the shape back to the first point; it is filled solid. Use `Chng`, `Styl` for an empty or patterned one |
| `Circ` | `PICK circle center`, `PICK circle radius`, then PICK `Open` or `Fill` |
| `Arc` | `PICK arc center`, `PICK arc radius/beginning of arc`, `PICK end of arc`, then PICK `Open` or `Fill`. The arc runs anticlockwise from the start to the end point. `Open` draws the curve alone; `Fill` draws a solid pie slice, closed through the center |
| `Line` | `PICK points, press DONE when finished`. An open line through all the points. Keep to 20: see below |
| `Mrkr` | `PICK location(s), press DONE to finish`. Each PICK places a marker (`*`) |
| `Bar` | `PICK corner of bar`, then `Pick opposite corner of bar`: a rectangle |

A newly added object is left selected.

**No more than 20 points in one `Line`, `Poly` or `Mrkr`.** The program loses the 21st point (and the 42nd) when it stores the object: 25 picks give 24 points, and the gap shows when the picture is loaded again. Split a longer line into several.

In `Text`, the `!` key ends the string just as Return does. After a string you can PICK another start point and type the next one; DONE ends.

## Edit menu: Sel, Move, Copy, Undl, Del

Most commands act on the **selected** object or objects.

- **`Sel`** (Select): `PICK corner of rectangle`, then `PICK opposite corner of rectangle` around what you want. After that the prompt is `PICK moves second corner, DONE finishes`: **press DONE** to make the selection. Until you do, a PICK on a menu word only moves the corner. With two lines inside the rectangle only one was selected, so plan on changing objects one at a time.
- **`Move`**: `PICK reference point` (any point, usually on the object), then `PICK new location, press DONE to finish`. The object moves by the distance between the two.
- **`Copy`**: `PICK reference point`, then `PICK location(s), press DONE to finish`. Each PICK puts another copy that far from the reference point. The copy stays selected. Until the screen is redrawn it may show as a plain white outline; it has the same fill and colour as the original.
- **`Del`** (Delete): removes the selection **at once**, without asking.
- **`Undl`** (Undelete): brings back what was deleted. With nothing to bring back it says `No deleted element, press DONE`. Undelete before you save: deleted objects are not kept in the file.

## Edit menu: Chng (Change)

`Chng` shows `Styl View Scal Lout Colr Grid Rdrw`.

### Styl (Style)

What you get depends on the kind of object selected. PICK one box or word; the object is redrawn and the strip closes.

- **Filled shapes** (polygon, bar, circle): a strip of 14 fill patterns. From the left: empty, solid, vertical lines, horizontal lines, two directions of diagonal lines, square grid, diagonal grid, then six dot patterns of different density.
- **Lines**: five line types: solid, long dashes, dots, dash-and-dot, and a second kind of dashes.
- **Markers**: five shapes: `.` `+` `*` (the one you get) `o` `x`.
- **Text**: four lettering styles, `Mach` (Machine, the screen's own letters), `Simp` (Simplex), `Comp` (Complex) and `Ital` (Italic).

### View

`Z In ZFul ZOut Pan Back`. The last one is called **Put to Back** on the 80-column screen: it sends the selected object behind the others, and is not a "previous view" command (from the program's message file).

- `Z In` (Zoom In): `PICK corner of window`, `PICK opposite corner of window`; further PICKs move the second corner (`PICK moves second corner, DONE finishes`). Press DONE and the rectangle fills the screen.
- `ZFul` (Zoom Full): show the whole page again.
- `ZOut` (Zoom Out): show more of the page around the current view.
- `Pan`: asks `PICK new center of window`.

Zooming changes only what you see, not the drawing. A picture can open zoomed in; PICK `ZFul` to see the whole page.

### Scal (Scale)

`Uni` (Uniform: keeps the proportions) or `Non` (Non-Uniform: stretches width and height separately). Machine lettering cannot be scaled (`Cannot SCALE machine font`), so change text to `Simp`, `Comp` or `Ital` first: with the text selected, `Chng`, `Styl`, `Simp`.

With Simplex text selected, `Scal` asks straight away `PICK corner of new extent` and then `PICK opposite corner of new extent`. After the second corner the prompt is `PICK moves second corner, DONE finishes`: press DONE. The text is resized to fit that rectangle, keeping its proportions, so this is how lettering is made larger or smaller. Keep the rectangle inside the page: text enlarged past the top edge showed only its selection box on the screen, without the letters.

### Lout (Layout)

The shape of the page: `Port` (Portrait, tall), `Land` (Landscape, wide), `Full` (called Screen on the 80-column screen: the shape of the screen). `Full` is what a new picture has; the other two draw the page's frame on the screen, and a landscape page prints turned sideways on the paper.

### Colr (Color)

A strip numbered `0` to `7`; PICK a number to give the selected object that colour. On the 40-column screen 0 is black (invisible on the black background), 1 white, 2 red and 3 to 7 green. A new picture starts in colour 1; after that, new objects take the colour you chose last.

### Grid

`Grid Sz*2 Sz/2 S Of` (on the 80-column screen `Grid`, `Size 2x`, `Size 0.5x`, `Snap Off`/`Snap On`).

- `Grid`: show or hide the dots.
- `Sz*2`, `Sz/2`: make the spacing twice or half as wide. `Grid too dense or too sparse` means you have reached the limit.
- `S Of` / `S On`: switch snapping to the grid off or on.

### Rdrw (Redraw)

Draws the screen again, to clean up after moving and deleting.

## The two screen modes

`ASSIGN.SYS` names the drivers. As supplied, device 01 (the screen you draw on) is `DDMODE1`: 40 columns, 320 x 200 pixels, 4 colours, with shortened menu words. Device 02 is `DDMODE2`: 80 columns, 640 x 200, two colours. Side 1 also holds `ASSIGN2.CPC`, which has the two the other way round; copy it over `ASSIGN.SYS` on disk B to draw in high resolution. According to the program's texts, the menus then use full words.

## Files

- A picture is `NAME.PIX` on the current drive; names follow CP/M rules (up to 8 characters).
- Saving over an existing picture keeps the old version as `NAME.BAK`.
- `SAMPLE1.PIX` on side 2 is the supplied example: PICK `Rec` and type `SAMPLE1`.
- A small picture takes 640 bytes; disk B as set up above has about 28K free.
- While you work on a picture the program keeps a file `NAME.TMP` beside it.
- A picture with nothing in it is not saved: `Save` does nothing.
- Saving a big picture takes a long time (96 lines, 18K: longer than any redraw). Wait for the menu to come back before you reset or change disks, or the file is cut short.
- A picture that saved can still be too big to load on a full disk (`not enough disk space`): give it a disk with more room.

## Printing and plotting

The DR Draw disks contain **screen drivers only**. To print:

1. Copy a GSX printer driver to disk A, for example `DDFXLR7.PRL` (Epson) from side 3 of the CPC 6128 system disks.
2. Make `ASSIGN.SYS` on disk B list it. Printers are device numbers from 21, plotters from 11. Put the largest driver first, because GSX reserves memory for the first one listed:

        21 A:DDFXLR7; Epson printer
        11 A:DDFXLR7; the same, offered as plotter
        01 A:DDMODE1
        02 A:DDMODE2

3. In DR Draw, PICK `Outp`. The choices are `Pntr` (Printer), `Pltr` (Plotter), `Scr1` and `Scr2` (the two screen modes). PICK one, then type the name of a **saved** picture.

If no printer is connected, CP/M stops with `LPT not ready - Retry, Ignore or Cancel?`. In Caprice32 switch the emulated printer on (`printer=1` in the `[system]` part of the configuration file); what would have gone to the printer is then written to the file `printer.dat`, as Epson dot-graphics codes. `PUT PRINTER FILE` in CP/M does not capture this output.

## Messages

| Message | Meaning |
|---|---|
| `ASSIGN  .SYS not found` | start from the drive that holds `ASSIGN.SYS` |
| `No drmsg40.txt. Press any key to exit.` | the files of side 2 are missing from the current drive |
| `No graphics input. Press any key to exit.` | the screen driver gives no pointer input |
| `No active picture file` | nothing is loaded; use `Cre` or `Rec` |
| `File not found`, `No PIX files on disk` | wrong name or drive |
| `No font file on disk` | `FONTA.BIN` to `FONTC.BIN` are missing |
| `not enough disk space` | use an emptier disk |
| `Cannot add any more elements` | the picture is full |
| `Bad (8/16) file format, can't read` | the picture was made by another kind of GSX program version (from the message's wording) |
