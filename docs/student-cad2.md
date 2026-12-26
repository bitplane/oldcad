# Using STudent-CAD2 3.5d (Atari ST, 1990)

[![Tables for a supper in a hall](pictures/student-cad2.png)](https://youtu.be/EX0D-yDQAxI)

STudent-CAD2 is a small German drafting program for the Atari ST, written by Uwe Gohlke and dated
1988 to 1990. It draws plans and diagrams on one A4 sheet from ready-made symbols, which can hold
other symbols. Its drawings are `.ZEI` files.

These notes are from using version 3.5d, in black and white at 640 by 400, with EmuTOS, a free
system for the Atari. Things that were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing tables and chairs for a supper in a hall](https://youtu.be/EX0D-yDQAxI) in it.

## Getting it

It's on [DiscMaster](https://discmaster.textfiles.com/), in `Atari Forever 2.iso`, as
`serie_p/p_2094/p_2094.zip`. It may be copied freely, as long as its text `LIESMICH.DOC` goes with
it unchanged. Selling it, or advertising with it, needs the author's leave. The readme asks for a
gift of money and offers a printed manual in return. The disk itself only has a page of hints.

Nothing in it is locked, and it doesn't ask for a code. But 13 of the 56 commands in its menus stay
grey. See "What isn't there".

## Starting it

Double-click `CAD2.PRG`. It starts with a file box:

- choose a drawing, or type a new name for an empty one. **Type the ending `.ZEI` too.**
- **Count the letters of the name.** On the top level of a disk it needs 2, 4, 6 or 8. See the first
  trap.

Up to four drawings can be open, and their names are at the bottom of the Extra menu.

## Commands

The program is always in one of two modes. The line under the title says which.

| Mode | Pointer | For |
|---|---|---|
| Hand | a hand | choosing, moving and changing |
| Zeichnen | a cross | drawing |

**The space bar changes between them.** Menus and saving only work in Hand.

Double-click an empty place in Hand for the tools, click one, then OK. Holding Alternate and
clicking once does the same. Then press space to draw.

Keys are in the menus: `^` is Control and `@` is Alternate.

## Drawing

Every shape is drawn in the same way:

1. Press the left button, drag, and let go.
2. The shape now hangs on the pointer. With the open cross you move all of it. Click, and with the
   thin cross you change its size. Every click changes over.
3. **Double-click to put it down.** Until then it isn't in the drawing.

If the size was right at once, double-click without moving.

| Tool | From where to where |
|---|---|
| Line | one end, the other end |
| Rectangle, with sharp or round corners | corner, opposite corner |
| Circle | centre, radius to the side. Up and down doesn't count |
| Ellipse | centre, corner of the box around a quarter of it |
| Arc of a circle or ellipse | like the whole one. Set the angles first |
| Slice of a circle or ellipse, for filling | the same |
| Text | press space, type up to 35 letters, OK, then place it like a shape |

The top row of the tools has the shapes that can be filled, and the bottom row the same ones empty.

Settings are in the Stellen menu. They count for what you draw next, and for everything that's
marked.

| To set | Stellen menu |
|---|---|
| Start and end of arcs | Winkel, in whole degrees. 0 is at the right, and it goes anticlockwise |
| Line | Linie: 6 types, 5 widths, and arrow, round or flat for each end. "Umrandungen an" draws the outline of filled shapes |
| Text | Text: bold, light, slanted, underlined, outlined (called Breit), shadow. 6 sizes, 4 directions |
| Filling | Muster: 24 patterns, 12 hatchings, one picture, or none |
| Marks at the centres of circles | Mittelpunkt |

## Positions

The line under the title shows the position (X, Y), and below it the same in screen dots. At the
right it has the size of the last shape (Dl for its length, Dx, Dy) and the distance from there to
the pointer (dl, dx, dy).

- **Stellen > Raster** snaps to a grid. Type the step, in the unit that's shown, and switch it on. There's no typing of
  positions, so this is the only way to exact sizes. It has to be set again for each drawing.
- **Stellen > Hilfslinie** shows dotted guide lines.
- **Stellen > Maßstab** has 1/1, 1/10 and 1/100, and **Einheit** has mm, cm, m and km. They only
  change the numbers that are shown and the step of the raster. The drawing stays as it is, and it
  doesn't remember them.
- The unit is only a name behind the number: the same line is 1.0 cm, 1.0 mm or 1.0 m. The sheet is
  about 31 cm wide when cm is set at 1/1. That isn't the size on paper, which comes from the zoom.
  See "Files and paper".

## Marking and changing

In Hand:

| To | Do |
|---|---|
| Mark a shape | click anywhere in the box around it. See the second trap |
| Mark more, or unmark one | hold Shift and click, or Macro > Alle for all |
| Mark nothing | click an empty place |
| Move | press on a marked shape, drag, let go |
| Copy | Edit > Kopieren. The copy lies a little lower to the right, and both are marked |
| Turn a quarter to the left | Edit > Drehen links |
| Mirror | Edit > Spiegeln hor. turns it upside down, Spiegeln ver. swaps left and right |
| Bigger or smaller | Edit > groß/klein, 0.2 to 4 times |
| Change a text | Edit > Text edit |
| Delete | Edit > Löschen |
| Copy to another drawing | Edit > in Ablage, then in the other drawing Edit > aus Ablage |

It asks before most of these. Extra > Sicherheit switches the questions off. There's no undo.

## Macros

A macro is a group with a name. Make a symbol once, then copy it.

| To | Macro menu |
|---|---|
| Make one | mark the shapes, Erstellen, type a name of up to 11 letters |
| Go inside it | mark it, Zeigen <. The name shows after "Mac", and only what's inside can be marked |
| Come out one level | Zeigen > |
| Come out completely | Zeigen >> |
| Take it apart | go inside it first, then Auflösen |
| Hide it, show it | Unsichtbar, Sichtbar |
| Save what's marked as a file | Sichern |
| Bring in such a file, or a library | Laden |

Macros can be put into macros: mark two and choose Erstellen again.

**A copy is a copy.** If you change the first lamp, the others stay as they are. In return, a
drawing never needs a library beside it.

The disk has libraries after German standards: air ducts (DIN 1946), pipes (DIN 2429), wiring (DIN
40717) and a small one for bathrooms. They're ordinary
drawings in the folder `PDBIBNEU`, so symbols should come over by way of the Ablage *(not tried with
these)*.

## Seeing

| To | Zoom menu |
|---|---|
| See the whole width of the sheet | Seite. A new drawing opens like this |
| Choose how close you are | Faktor, 0.2 to 3. **The smaller the number, the closer**. With cm at 1/100, the window is 2.5 m wide at 0.4, 6.2 m at 1, and 18.5 m at 3 |
| Go close to one place | Faktor first, then Seite, then Teil, and click where the upper left corner should be. Teil only works from Seite, and goes to the last factor |
| Go back | letzten |

After a change, Faktor stays at the same upper left corner. To get back to the corner of the sheet, choose Seite and Teil and click there.

The screen isn't always cleaned up after a change. Seite draws it again.

## Files and paper

| To | Do |
|---|---|
| Save | Datei > Sichern. The version before is kept as `.BAK` |
| Save under another name | Macro > Alle, then Macro > Sichern. Datei > Sichern als follows the rule for names too, and you go on in the old drawing afterwards |
| Print | Extra > Photo, Drucker |
| Save a picture | Extra > Photo, Diskette: Doodle, DEGAS or NEOchrome |

Photo takes what's in the window, so what you see is what's printed, marks included. It fills a
sheet, sideways, whatever the zoom. The printer has to understand the codes under Stellen > Drucker,
which are for a Taxan KP-810 and can be changed.

Drawings from before version 3.0 have to be changed by `WANDEL3.PRG` first *(not tried)*.

## Traps

- **"Fehler beim Schreiben! Diskette voll?" doesn't mean that the disk is full. It's the length of
  the name.** The drive, folders, name and ending together, as in the title of the window, must have
  an odd number of characters. `C:\ABCD.ZEI` has 11 and was saved; `C:\ABC.ZEI` has 10 and left an
  empty file. In a folder it can be the other way round: `C:\WANDEL\ABC.ZEI` worked, and `ABCD`
  there didn't. The drawing is still open after the message, so mark all and use Macro > Sichern.
  That worked with every name we gave it. After loading a macro, Sichern worked with both kinds of
  name. We only used EmuTOS. Atari's own system may behave better.
- **A click marks the oldest shape whose box is under the pointer**, not the nearest line. The box
  of an arc is that of the whole circle. A small shape inside an older big one can't be picked by
  clicking, and clicking again doesn't help. So draw the small things first, make them macros, and
  draw walls, frames and doors last.
- A macro is only picked over one of its parts, not in the gaps between them.
- Clicking in a box can also mark something in the drawing behind it. Look before you change a
  setting.
- **Don't use a fine grid zoomed out.** When a step of the grid is only one dot on the screen, the
  corner you start from creeps away for as long as you hold the button. At Faktor 3 with 3 cm it
  went 12 cm after a moment, and 39 cm after two seconds. With 15 cm, five dots, it was exact.
- Hidden macros still catch clicks, and nothing on the screen shows it. Delete what's in the way.
- With nothing marked, Erstellen makes an empty macro, without a word. Look at the marks first.
- **Opening a fifth drawing crashes the program**, and what wasn't saved is lost.
- Settings change what's marked. The last shape stays marked, so click an empty place before you set
  something for the next one.
- After Kopieren both are marked. Click an empty place and then the copy, or you'll move both.
- Making something bigger also moves it away from the upper left corner of the sheet, and smaller
  brings it nearer. Shapes can end up off the sheet.
- Texts keep their size when a macro is made bigger, and stay where they are when it's mirrored.
- Text sizes and round corners belong to the screen. Zoomed out, a text stays as big as before and
  runs into its neighbours. Look at the drawing at the size at which you'll print it.
- In Text, the row with a free size can't be filled in. It gives a size of 30 points. Shadow and
  plain letters looked the same.
- In the box before printing, Return means no.

## What isn't there

These are in the menus and always grey: Drucken, Zeichnung, Formular, Editieren, Zuordnen, Anlegen,
**Stücklisten** (parts lists), Macro Info, and all five in Befehl. By their names, those were to
record commands and undo them. Grey too are paper sizes above A4, the scale 1/1000, the zoom factor
4 and the tool for joined-up lines.

There are no dimensions, layers, colours or curves. Draw a dimension as a line with two arrows and a
text.

## What it's good at

Diagrams and small plans made of symbols: wiring, pipes, air ducts, a room with its furniture.
Macros inside macros, hatchings and clear line widths make tidy black and white sheets. It's poor at
anything that needs exact sizes off the grid, turning by less than a quarter, or more than one
sheet.
