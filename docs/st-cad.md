# Using ST-CAD 1.63 (Atari ST, 2000)

[![An oil lantern](pictures/st-cad.png)](https://youtu.be/vNAE1plgyaU)

ST-CAD is a shareware program for flat technical drawings on the Atari ST, TT and Falcon, made from
the mid-1990s to 2000. It's in German, so the German names are next to the English ones here. Its
drawings are `.dvg` files, its templates `.ptp` and its symbol libraries `.sym`.

These notes are from using version 1.63, from 2000, without a key. We ran it with free
replacements for Atari's system and for the font program NVDI, so a few things look different
there. Things that were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing an oil lantern](https://youtu.be/vNAE1plgyaU) in it.

## Getting it

- Version 1.63 is on a [magazine CD-ROM](https://discmaster.textfiles.com/browse/16864/LCD_01_2001.iso/updates/stcad163)
  from January 2001.
- Version 1.03 is on an [earlier one](https://discmaster.textfiles.com/browse/26802/STC_CD_10_1998.iso/ANWEND/STCAD103)
  from October 1998. We only looked at its files.

It can be tested free for four weeks. After that the author asked for 50 DM for a personal key,
and we don't know if keys can still be had. It can be passed on only without a key and with all
its files. Without a key it has these limits:

- two drawings open at a time, with 200 objects in each, and a limit on text and undo
- no DXF export
- a cross over everything it prints *(not tried)*

It needs 1.5 MB of free memory and a screen of at least 640 x 400. For text and printing it
wants NVDI 3.02 or newer, or SpeedoGDOS 5.

## Starting it

Install it with its GEM-Setup program *(not tried, we unpacked it by hand)*. Then open `ST-CAD.APP`.
It may say that its usual font isn't there. Click OK, and later choose another font as
Ersatzfont, under Optionen > Einstellungen.

Datei > Neu (file, new) starts a drawing. It asks whether to use the template `prototyp.ptp`. OK
takes it, and Andere picks another one.

The dashed red line is the sheet. The grey line at the top shows where the pointer is, the
command in use and, on the right, what the program is waiting for:

| Prompt | Means |
|---|---|
| PT, 1.PT, NEXT PT | give a point |
| IND | click an object |
| CEN, RAD | centre, radius |
| letters in brackets | the values you can type here |

## Commands

The drawing tools are in four toolboxes. Click an empty place in the drawing to open one, or use
the keys:

| Toolbox | Key |
|---|---|
| Zeichnen (draw) | Return |
| Editieren (edit) | Shift+Return |
| Maße (dimensions) | Alt+Return |
| Extras (filled areas) | Control+Return |

1. Pick a tool. Those with a small arrow have a list of ways to do it.
2. Click or type what it asks for. Most tools then start again.
3. Right click to put the tool away. Esc and the Undo key do the same.

With no tool in hand, Undo takes back the last change and Shift+Undo brings it back.

Copying, turning and hatching are in the Bearbeiten (edit) menu, and work on selected objects.
Alt+M opens the list for selecting:

- **Alles** is everything, **Fenster** is a window, and **Objekt** is one click for each object.
  The entries with **zurück** unselect.
- A window takes what is completely inside it. One line of a group brings the whole group.
- Right click when you've selected enough. The objects stay selected, in pink.

## Positions

| To give | Do |
|---|---|
| Any place | click |
| A place on the sheet | X, the number, Return, then Y, the number, Return |
| Length and direction from the last point | the same with L and W. 0 is right and 90 is up |
| Width and height of a rectangle | the same with B and H |
| The end of a line | point near it and press E |
| Where two objects cross | point at it and press S |
| The centre of a circle | point at its edge and press Z |
| The middle of a line | point at it and press M |
| The top, bottom or side of a circle | point near it and press Q |
| Touching a circle | point at it and press T. Only for a line's second point |

These letters need no click, and only work while the program waits for a point. The number box
takes sums, like `47.3/2`.

F7 switches the grid on and off, F8 allows only level and upright lines, and F9 makes the pointer
move in steps. Set the steps in Optionen > Zeichnungshilfen.

## Drawing

These are in the Zeichnen toolbox, except where it says so.

| To | Tool |
|---|---|
| Separate lines, joined-up line | Linie: two points. Linienzug: point after point |
| Rectangle, regular polygon | Rechteck: two corners. n-Eck: number of sides, then centre and size, or one side |
| Circle | centre and radius, two points, three points, or touching two objects. Konzentrisch makes many round one centre |
| Arc | centre, radius, start angle, end angle. Or from its ends. Always anticlockwise |
| Ellipse, or a part of one | centre, angle, two radii, then start and end angle |
| Parallel line or bigger circle | Versetzen: the object, then a distance |
| Line that touches two circles | Tangente: click both |
| Freehand line | Freihandlinie |
| Endless construction line | K-Linie: level, upright or at an angle |
| Text | TEXT: words, size and font in a window, then its place |
| Dimension | Maße toolbox: two points, a place, then OK in a window for decimals, unit and ø sign |
| Radius, diameter or angle | Maße toolbox: click the circle, or the two lines |
| Arrow to a note | Maße toolbox, Führung: points, right click, words, their place |
| Filled area | Extras toolbox: a rectangle, or four corners. Choose the colour and strength first |

The colour and line type are at the bottom of the toolbox. VONLAYER means the ones of the layer.

**Hatching** takes three steps. Select a closed outline, along with any holes in it. Press Alt+K
(Schraffurkontur), which hides everything else. Press Alt+F (Schraffieren), and give the distance
and the angle. Kreuzschraffur crosses the lines.

**Symbols** are parts to use again. To make one, select its objects and press Alt+N. Give a
library, a name and a base point. To use one, press Alt+B, pick it from the list, set its scale and
angle, and click the place. The program comes with libraries of screws and of electrical
symbols.

## Changing

| To | Do |
|---|---|
| Copy, move | select, Alt+C or Alt+V, from, to |
| Turn | select, Alt+W, centre, angle |
| Copies in a row | select, Alt+X, then number, distance and angle |
| Copies round a centre | select, Alt+R, centre, angle, number of extra copies. For a full circle give the angle 0, then the total |
| Flip | select, Alt+S, click a line to flip across, then say whether to delete the original |
| Scale | select, Alt+T, the point that stays, factor |
| Stretch | Alt+Z, from, to, then a window round the corners that move |
| Trim to a corner | Trimmen, beide: click both lines on the parts that stay |
| Trim one line | Trimmen: click it, then the line where it ends |
| Round a corner | Runden: L and the radius, then both lines |
| Cut a corner off | Fasen: L twice, for the two lengths, then both lines |
| Take a piece out | Linienteil or Bogenteil löschen: click the line, then both ends of the piece |
| Change a line's length | Länge ändern: click near the end that moves, then L and the new length |
| Break up a group | Alt+A, then click it |
| Change layer, colour or line type | select, Shift+C |
| Delete | select, then the Delete key. Or a DEL tool in the Editieren toolbox |

## Layers and views

Shift+L opens the list of layers. Each has a name, a colour and a line type, and can be switched
on or off with Ein and Aus. New objects go on the layer that Aktuell was last used on.

| To | Do |
|---|---|
| See the whole sheet | Extras > Zoom Seite |
| Zoom in or out | Extras > Zoom in, Zoom out |
| Zoom to a place | Control+A, two corners |
| Draw the screen again | Space |
| Measure | Shift+?, two points |
| Put an object in front or behind | Extras > Anzeigereihenfolge, then click it |
| Set the sheet | Optionen > Blattformat |
| Set the scale | Optionen > Zeichnungseinstellungen. Always draw in real sizes |
| Set the units | Optionen > Einheiten, millimetres to kilometres, or inches |

## Files

| To | Do |
|---|---|
| Save | Datei > Sichern (Control+S), or Sichern als (Control+M) for a new name |
| Open | Datei > Öffnen (Control+O) |
| Make a template | save a drawing with the ending `.ptp` |
| Read a DXF | Datei > Import > DXF |
| Read a GEM picture | Datei > Import > GEM-Metafile *(not tried)* |
| Write a DXF | Datei > Export. Only with a key *(not tried)* |
| Print | Datei > Ausgabe *(not tried)* |

Saving keeps the version before as `.bak`. A DXF's lines, circles, arcs, texts, points and layers
came in well. Its polylines came in as separate lines.

## Traps

- It crashed twice when a changed drawing was closed without saving and a new one started. Save
  first.
- Every line of a hatching counts as an object, so 200 are soon used up.
- Objects stay selected after a change, and the next command changes them too. Use Alt+M,
  Alles zurück.
- If the colours are missing from the toolbox, the drawing has a line group, as the usual
  template does. Set Liniengruppe to "ohne" in Optionen > Zeichnungseinstellungen.
- The windows for text and dimensions keep the last words and settings.
- Give the program a moment between two typed values, or it misses the second.
- Extras > Objekthelligkeit changes the strength of all the filled areas, not only the selected
  ones.
- A symbol in a drawing is a plain copy. Changing the library later doesn't change it.
- With the free font program fVDI, turned, slanted and wide text shows as plain text, though the
  file has it right. A text can't be clicked then, only caught with a window, and it can get in
  the way of clicking other objects. Put text in last.

## What it's good at

Dimensioned drawings of parts, plans and diagrams. The toolboxes are clear, the prompt always
says what comes next, and there are many ways to make a circle or trim a line. Hatching, symbols
and coloured areas work well. Without a key, 200 objects is enough for one part in two views, but
not for much more. It has no smooth curves and no 3D, and filled areas have four corners at most.
