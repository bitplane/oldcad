# Using SuperCAD (Atari ST, 1987)

[![A beehive box](pictures/supercad.png)](https://youtu.be/oC_jc2DpIug)

SuperCAD is a small German drafting program for the Atari ST. Its info box speaks of October 1987 as
the near future, and the files we have are dated 1989. It draws on A4 or A3 sheets in black and
white, with six layers and libraries of symbols. Its drawings are `.ZNG` files.

These notes are from using it at 640 by 400 with EmuTOS, a free system for the Atari. Things that
were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a beehive box with the right gaps](https://youtu.be/oC_jc2DpIug) in it.

## Getting it

It's on [DiscMaster](https://discmaster.textfiles.com/), in `Atari Forever 2.iso`, as
`serie_p/p_2015/p_2015.zip`. It calls itself public domain and asks for DM 30 as thanks. There's no
manual with it. The info box promises one of about 15 pages to those who pay.

**It can't print or plot a drawing.** The info box announces a driver for
printers and plotters, for DM 49. We don't have it.

## Starting it

Double-click `SUPERCAD.PRG`. `SUPERCAD.RSC` has to be beside it, and so do the folders `ZEICHN`,
`EBENEN` and `SYMBOLE`.

The screen is grey at first, and the buttons don't react. To begin:

1. Choose Auswahl > Bildebene bearbeiten (edit a layer).
2. Click **B1** at the bottom. The sheet turns white.

It always goes like this: **first the command in the menu, then the button at the bottom** that says
which layer or symbol file is meant. Nothing tells you so unless you switch on Arbeitsfeld >
Hilfshinweise anzeigen (show hints), which is worth doing at first.

## Buttons

| Buttons, from the left | For |
|---|---|
| B1 to B6 | the six layers |
| S1 to S3 | three symbol files |
| Line, rectangle, circle, ellipse, fill, text | the tools |
| A patterned and an empty square | draw shapes filled, or hollow |
| Eight buttons | change what's marked: copy, turn left, turn right, mirror left to right, mirror upside down, bigger, smaller, delete |
| Four arrows | move the view |

Click a tool to switch it on, and again to switch it off. **Menus don't open while a tool is on.**
We found no keys for anything.

## Drawing

| Tool | Clicks |
|---|---|
| Line | from point to point, right button to end |
| Rectangle | corner, opposite corner |
| Whole circle or ellipse | middle, size, then the right button |
| Arc or slice | middle, size. Then move sideways for the first angle and click, and sideways again for the length of the arc and click. The angles show in the corner |
| Fill | inside an outline that's closed |
| Text | click, type, right button, then click where it goes |

Filled circles with angles become slices. Filled shapes cover what's under them, even with the white
pattern.

| To set | Einstellungen menu |
|---|---|
| Text | Textaussehen: bold, light, slanted, underlined, outlined, shadow, six heights from 1.5 to 9 mm, four directions. Click the height or direction to get to the next |
| Lines | Linienarten: 6 types, 4 widths from 0.1 to 0.7 mm, and plain, arrow or round ends |
| Patterns | Füllmuster: 36. A click chooses one and closes the box |

Only the thinnest line can be dashed. Wider ones are always solid.

## Positions

The corner at the upper right shows the position in millimeters, or in inches with Zeichenformate >
Maße in Zoll. **There's no grid, no snapping and no typing of positions.** One step of the pointer is
0.32 mm in the normal view. Zoom in once for 0.16 mm, twice for 0.08 mm.

Arbeitsfeld > Maßeinteilung anzeigen puts rulers at the edges, and Fadenkreuzcursor makes the pointer
a cross over the whole screen. Both help to line things up.

There's no scale either. Choose one yourself and work it out, such as 1:4.

The sheets are a little smaller than the paper: 203 by 287 mm for A4 upright, 287 by 203 mm sideways,
and 288 by 406 mm for A3.

## Changing

Switch the tool off first. Then:

| To | Do |
|---|---|
| Mark one thing | click it |
| Mark several | drag a box around them |
| Move | click what's marked, move, click again |
| Copy, delete | the buttons |
| Mark nothing | click an empty place |

**Ordinary shapes can only be moved, copied and deleted.** Turning, mirroring and changing the size
work on symbols only. Nothing can be changed afterwards, not the pattern, not the line, not a word.
There's no undo.

## Symbols

To make one:

1. Draw it, and mark all of it with a box.
2. Auswahl > Symbol speichern (keep a symbol). Type a name and press Return.
3. Change the size of its cell with the bigger and smaller buttons, if you want.
4. Click S1, and click a place on the page of symbols.
5. The right button takes you back.

To use it: click S1, then the symbol. It lands in the drawing with its middle where you
clicked, and it's marked. Click it, move, click again. Then turn or mirror it with the buttons.

Bigger goes from 1 to 1.2 and 1.4, smaller to 0.9 and 0.8. Words in a symbol stay readable when it's
mirrored, and keep their size.

**A copy is a link.** When you delete a symbol with Auswahl > Symbole löschen, all its copies vanish
from the drawing at the next redraw.

## Layers

| To | Auswahl menu |
|---|---|
| Draw on a layer | Bildebene bearbeiten, then its button. The others stay in view |
| Show, hide | Bildebenen anzeigen, Bildebenen verbergen, then one or more buttons |
| Clear one | Bildebenen löschen |
| See how big it is, and which symbols it uses | Bildebenen-Info |

Keep lengths and words on their own layers, and you can hide them.

## Seeing

In Arbeitsfeld: Bild vergrößern (closer, twice as big each time), verkleinern (further away),
Normalbild (back). Vollbild shows the whole sheet, and choosing a place there *(not tried)* should
take you to it.

## Files

| File | Folder | What |
|---|---|---|
| `.ZNG` | `ZEICHN` | the drawing with all its layers and its symbols |
| `.BID` | `EBENEN` | one layer. It has the names of the symbol files, not the symbols |
| `.SMD` | `SYMBOLE` | one file of symbols |

They're all in the Floppy menu. **Type the ending too.** The program goes to the right folder by itself,
though the box shows the top of the disk.

- To open a drawing, the memory has to be empty: Auswahl > Speicher löschen (clear the memory).
  Otherwise Zeichnung laden is grey.
- An opened drawing isn't shown. Choose Bildebenen anzeigen and click its layers.
- A single layer goes to any place that's free, and the others stay.
- Zeichnung löschen, Bildebene löschen and Symboldatei löschen in this menu delete **files on the
  disk**.

## Traps

- **With two or three symbol files loaded, the drawing can't be saved.** Zeichnung speichern is just
  grey. Save each layer and each symbol file by itself, or keep to one symbol file from the start.
- **The fill runs out through a gap.** If the outline isn't quite closed, the whole sheet gets the
  pattern. Zoom in to close corners, and draw outlines as one chain.
- **A dashed outline doesn't hold a fill.** It runs out between the dashes.
- A fill can change when you zoom. It goes by the dots on the screen, so a gap that's too small to see holds in the normal
  view and leaks when you zoom in.
- The fill is only kept as a point. It's done again with every redraw, from what was drawn before it. So
  when you delete a line of the outline, the pattern gets out and fills the sheet.
- A layer opened without its symbol file has no symbols, and no message says so. Load the symbol file with
  the name that's in Bildebenen-Info, into the same place, S1, S2 or S3.
- In the questions before deleting, Return means yes. When you leave the program, it means no. In the info boxes only the mouse works.
- The top edge of the file box stays on the picture. It isn't in the drawing. Hide the layer and show
  it again.
- S1 to S3 don't react while something is marked.
- Auswahl > Symbolliste anzeigen lists the symbols. Its Liste Drucken (print the list) hung the
  program here, under EmuTOS with an emulated printer.
- With EmuTOS on a folder as hard disk, files were only found after we had renamed the three folders
  with a dot at the end, `ZEICHN.` and so on.

- Zoomed in, a drawing with fills in dashed outlines hung the program here.
- The copy button puts the copy seven and a half dots off. In the normal view you can't move it back to exact sizes,
  because a step there is a whole dot. Mark in the normal view, zoom in once, and copy there. The mark stays.

## What it's good at

Small sheets in clean black and white: a part from two sides, a section with hatching, a diagram with
symbols that repeat. The layers are quick to use. It's poor at exact sizes, at changing anything
later, and at getting the drawing onto paper.
