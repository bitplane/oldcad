# Using CAD project 1.3 (Atari ST, D. Schwarzstein Software, 1987), demo version

[![A stone marker for a ferry landing](pictures/cad-professional-atari.png)](https://youtu.be/dMOMII_FPAM)

CAD project is a two-dimensional drawing and drafting program for the Atari ST in high resolution (monochrome, 640×400). It was written by
Dieter Schwarzstein and Arne Schween (programming) with Claus Seyfarth (design and user interface) and published by
D. Schwarzstein Software, Munich. It is written in GFA BASIC 2.02. The copy this guide describes is the **demo**
(`CAD project DEMO`, dated 1.7.1988 in its `README.DOC`). The program speaks German; every German word below is spelled as the screen
shows it, with the English meaning after it.

Everything
else is what the program does.

There's a [film of drawing a ferry landing marker](https://youtu.be/dMOMII_FPAM) in it.

## What the demo can and cannot do
* It draws, edits, saves and reloads `.CAD` drawings.
* It **cannot print or plot**. Choosing output ends in `Angewählte Funktion ist nicht in der DEMO implementiert.`
  ("The chosen function is not in the demo"), button `Schade` ("pity").
* At most **1500 objects** per drawing session.
* Some special functions were left off the demo disk for space. The help says these are only in the full version:
  automatic dimensioning, slots and pockets (`TASCHE / NUT`), `TRANSFORMIEREN`, `calc` and the plotter driver.
* There is no export to other formats.

## Running it today
The disk needs `PROJECT.PRG` with its data files (`PROJECT.HLP`, `PROJECT.PAR`, `PROJECT.PAT`, the `FONTS` folder, `LIB1.LIB`).
In the emulator **Hatari** (2.6) use a monochrome ST with 4 MB, make the program's folder a GEMDOS hard disk (drive `C:`) and start
`PROJECT.PRG`.

With the free replacement system **EmuTOS** (1.3 or 1.4) two things are needed:

1. Do not boot with `REPLAY.ACC` (the player of the self-running demonstration) on the boot drive: EmuTOS stops with a
   "Line F" panic.
2. Without a small fix the program stops at once with `Panic: Bus Error`. It hangs its own fonts onto the system's 8×8 font by
   writing into that font's header, which EmuTOS keeps in ROM. The fix copies the header into RAM, stays resident and points the
   system's font table at the copy. Assemble the source below (68000) to a raw binary; put in front of it the 28-byte program header
   (word `$601A`, long = length of the code padded to even, then 22 zero bytes) and after it a zero long; name it `FONTFIX.PRG` and put
   it in the folder `AUTO` of the boot drive. The program was written for Atari's own TOS.

```
| FONTFIX.PRG (AUTO folder). EmuTOS keeps the 8x8 system font header in ROM; CADproject writes its next_font
| field to hang its own fonts on the chain. This copies the header to resident RAM and points Line-A's table at it.
| Build: m68k assembler to a raw binary, then put the 28-byte GEMDOS header in front (see the text below).
start:  .word 0xA000 | Line-A init: a1 = table of three font headers
        movea.l 4(%a1),%a0 | the 8x8 header
        lea copy(%pc),%a2
        movea.l %a2,%a3
        moveq #21,%d0 | 22 longs = 88 bytes
1:      move.l (%a0)+,(%a3)+
        dbra %d0,1b
        move.l %a2,4(%a1)
        clr.w -(%sp)
        move.l #(256+end-start),-(%sp)
        move.w #0x31,-(%sp) | Ptermres
        trap #1
        .even
copy:   .space 88
end:
```

The self-running demonstration is meant for a real ST: reset, then insert the disk in drive A; it repeats after about 25 minutes.

## A first drawing
1. Start `PROJECT.PRG`. The box `CAD project INFO` appears. Press **Return** (the `OK` button).
2. In `ZEICHENFORMAT` (sheet format) leave what is preset, `DIN A 4`, `Hoch` (portrait), `m m`, scale 1.0: 1.0, and press **Return**
   (`O.K.`).
3. The file manager (`FILEMANAGER`) opens with `Dialogzeile: BITTE DATEI LADEN!` ("please load a file"). Click the drive button `C`.
   Then **click into the name field** `________.CAD` (it is to the right of the buttons `ÖFFNEN:`, `SICHERN ALS:`, `ENTFERNEN:`), and type
   `FIRST`. Click `ÖFFNEN:` (open). The box `Sie legen ein neues File an mit Namen: FIRST.CAD` ("you are creating a new file") appears:
   press **Return** (`OK`). Click `O.K. ENDE` (done).
4. In the bottom row click the **8th icon** from the left (`N 1`, normal view). The screen now shows the top left part of your sheet.
5. Move to the **rectangle** icon (a diamond, top row, 14th) and click it with the **right** mouse button. The window `RECHTECK` opens.
   Type the start point `40` and `40` and the end point `160` and `100`. Use **Esc** to empty a field, type the number, and press the
   **cursor-down key** to go to the next field. Press **Return** (`O.K.`).
6. Right-click the **circle** icon (top row, 9th). In `KREIS-BOGEN-SEKTOR` enter `Zentrum` (centre) X `100`, Y `70`, `Durchmesser`
   (diameter) `40`; leave `Startwinkel` 0 and `Endwinkel` 360. Press **Return**.
7. Write a label: click the `TEXT` icon (right column, 5th), click below the rectangle, type `PLATE`, and click the `TEXT` icon again
   to leave text mode.
8. The shapes may have disappeared from the screen, leaving only the word. They are still there: click **`REDRAW`** (right column, top).
9. Save: click `SAVE` (left column, 13th). At `Dateien wirklich sichern?` ("really save the files?") click `JA` (yes).
10. Leave: click `Quit` (bottom row, 1st). At `Wollen Sie das Programm verlassen?` click `Ja`. (Here Return would mean `Nein`.)
11. To open it again: start the program and press Return in both start boxes. In the file manager click `C`, click the name field, type
    `FIRST`, click `ÖFFNEN:` and then `O.K. ENDE`; then the 8th bottom icon again. Double-clicking a `.CAD` name in the list also opens
    a drawing.

The sheet chosen at start must suit the file. Otherwise the program refuses it, for example with `Format nicht passend! Datei benötigt
DIN A4 hoch.` ("format does not fit, the file needs A4 portrait"). Choose that sheet with the `DIN A` icon or at the next start.

## How the program is worked
There is no menu bar: every function is an icon in the four borders of the screen. Below, icons are counted from the left in the top
and bottom rows and from the top in the left and right columns.

* **Left button (LMT, "linke Maustaste")**: use the function, usually by then working with the mouse in the drawing.
* **Right button (RMT)**: where the function has one, open its window for exact numbers or settings.
* **HELP key**: with the pointer on an icon, shows that icon's help text (German).
* **Windows**: **Return** presses the outlined button (usually `O.K.`, `OK` or `JA`; in the quit box it is `Nein`). **Esc** empties an input field. Cursor keys move between fields.
  Windows that describe a shape are filled in beforehand with the values of the last or selected object.
* **Angles** count counter-clockwise, with 0° to the right of the centre.
* **Coordinates** are in the chosen unit from the **top left corner of the sheet**, X to the right and **Y downwards**, unless you have
  set your own zero point.
* **A function that waits for clicks stays on** (its icon stays black and a small `+` follows the mouse). To get out of one, choose
  another drawing tool; if clicks on icons do nothing, open the file manager (left column, 14th) and close it again with `CANCEL`.
* Selected objects show a frame with small black handles. Most editing works on the selection: select first, then click the icon.
* The icon borders often turn blank after a window has closed (seen under EmuTOS). The icons still work, and opening and closing the
  file manager draws them again.

## Top row: shapes, selecting, views, groups
"RMT window" means: click the icon with the right button and type the numbers.

| No. | Name | What it does |
|---|---|---|
| 1 | `Rel 1.3` | Version label. |
| 2 | `INFO` (icon reads `Desktop ACC's`) | Box with the authors, `selektierte Elemente:` (selected elements), `Gruppen:` (groups), `Speicherbedarf:` (memory used). Desk accessories are reached from here, as from every window. |
| 3 | `MARKER` | Left click sets helper marks (small rings) for construction. They are never printed or saved, vanish at the next redraw and show again when the icon is chosen; a second marker on top of one removes it. |
| 4 | `PUNKT` (point) | Left click sets points. RMT window `PUNKT / MARKER`: `Setzen an X:` `Y:`. If a circle was selected, its centre is filled in, which makes a centre cross. A point is a small cross. |
| 5 | `GERADE` (line) | Press the left button at one end, release at the other. RMT window `GERADE`: `Startpunkt X/Y`, then either `Eingabe:Endpunkt` (`Endpunkt X/Y`) or `Eingabe:Länge,Winkel` (length and angle). |
| 6 | `POLYGONZUG` (polyline) | Left click for each corner, **right click for the last one**. |
| 7 | `AUTO-FREIHANDLINIE` | Left click the points the curve must pass, right click the last; a smooth curve is drawn through them. |
| 8 | `FREIHANDLINIE` (freehand) | Draw with the left button held. RMT sets the smoothing: smaller values smooth more but shorten the longest possible line. |
| 9 | `KREIS/BOGEN/SEKTOR` (circle, arc, sector) | Press at the centre with the left button, hold until the radius is right. RMT window `KREIS-BOGEN-SEKTOR`: `Zentrum X/Y`, `Durchmesser:`, `Startwinkel:`, `Endwinkel: … Grad (abs.)`, `Radiusstrahlen:` (radius lines) `JA`/off. 0 to 360 is a full circle, 0 to 90 a quarter arc. |
| 10 | `KREISBOGEN DURCH 3 PUNKTE` (through 3 points) | Click three points (holding on the third shows the curve moving). RMT window: "Es folgen die Übergaben der 3 bestimmenden Koordinatenpaare"; the cursor keys go through **all three X first, then the three Y**. Points on one line give `Kreisbestimmung nicht Sinnvoll` (no sensible circle). With numbers it gave a full circle. |
| 11 | `TASCHE / NUT` (pocket / slot) | Full version only. RMT opens `TASCHE NUT`: `1.Zentrum X/Y`, `Radius R`, and either `NUT` (preset; `2.Zentrum X/Y`) or `TASCHE` (`LÄNGE X`, `LÄNGE Y`), chosen by clicking the word. In the demo `O.K.` crashes the program (under EmuTOS `Panic: Address Error`), and opening the window has also raised `Fehler: 16`. **Do not use it; unsaved work is lost.** |
| 12 | `N-ECK` (regular polygon) | Left button drags it like a circle. RMT window `N-ECK regelmässig`: `Eckenzahl:` (corners, 6 preset, up to 99), `Zentrum X/Y`, `Durchmesser Hüllkreis:` (diameter of the circle through the corners), `Startecke liegt auf: … Grad` (angle of the first corner). The result is a group with a centre cross. |
| 13 | `ABGERUNDETES RECHTECK` (rounded rectangle) | Drag with the left button; RMT takes length and width. The corner radius cannot be chosen, and it cannot be dimensioned automatically. |
| 14 | `RECHTECK` (rectangle) | Drag, or RMT window: `Startpunkt X/Y` with `Eingabe:Endpunkt` or `Eingabe:Länge,Breite` (length, width). |
| 15 | `VERRUNDEN / FACETTIEREN` (round or chamfer corners) | RMT opens `FASE-RUNDUNG`: `FACETTIEREN` (chamfer: `Größere Fasenbreite:` width, `abs.Winkellage:` angle) or `VERRUNDEN` (`Rund.Radius:`); `Konturpunkt mit nächstem MAUSCLICK bestimmen` means the next click picks the corner. Work on a selected rectangle or polygon, clicking near each corner to change. A corner cannot be rounded twice, so copy first if you may want the original. |
| 16 | `KOPIEREN` (copy) | Each left click makes one more copy of the selected objects, groups or texts. The copy lies exactly on the original; move it with the pointer. Save first: copying straight after moving something in pointer mode has frozen the program. |
| 17 | `ALLES SELEKTIEREN` (select all) | Selects everything that reaches into the present screen. |
| 18 | `ALLES SELEKTIEREN AUSSER` (all except) | Selects everything on screen except what was selected before. |
| 19 | enlarge the view | Left click: one step larger around the screen's middle. Right click: the whole work area with a hand pointer; drag a frame round the part you want. |
| 20 | reduce the view | Left click: one step smaller. Right click as for 19. |
| 21 | `LAST` (stored screen position) | Right click: `Soll diese Schirmposition gespeichert werden ?` (store this view?) `JA`/`NEIN`. Left click: jump back to it. The place is stored, not a picture. |
| 22 | `ELEMENTZOOM` | **Resizes the selected objects**, not the view. RMT window: factor (two decimals) and larger or smaller; left click applies it. Text in a group keeps its size. |
| 23 | `LÖSCHEN` (delete) | Deletes the selection **at once, without asking**. |
| 24 | `UNDELETE` | Brings back what was just deleted, only if clicked immediately afterwards. |
| 25 | to the front | Selected objects go in front. |
| 26 | to the back | Selected objects go behind. |
| 27 | `GROUP` | Makes one object of the selection: one frame round all of it. |
| 28 | `UNGROUP` | Breaks selected groups into the parts they were last made from; groups inside stay. |
| 29 | `POINTER` (finger) | The editing mode: click the outline of an object to select it, and drag to move it. Drag one of its handles with the **right** button to resize it evenly about its centre. With text selected, click `Fett`, `Kurs.`, `Out`, `under-line`, `Draft` or the rotate icon to change it. The help says mirroring and distorting are done with the mouse too, without saying how. RMT: a window that shows which objects use the present line width, a check before plotting. |

## Left column: constructions, files, libraries
Most of these work on selected objects.

- **1.** **`ROTATION`**: turns the selection by the preset angle (45°), each object round the middle of its frame (a selected rectangle then stands on its corner). RMT: angle, and a centre
   given in numbers or by the next click. No copy is kept.
- **2.** **`TANGENTENKONSTRUKTION`** (tangents): select two circles (or a point and a circle) and click: the two outer tangents appear at once.
   RMT: inner or outer tangents, or give centres and radii in numbers.
- **3.** **`BEMASSUNG`** (dimensioning): see "Dimensions".
- **4.** **`LOT FÄLLEN`** (perpendicular): select a line first. Right click opens `LOT AUF STRECKE`: the perpendicular goes through the
   `Fixpunkt:` (type X and Y) or through the next `Mausclick`; `O.K.`. Example: with a line along Y=100 and the fixed point 60/60, a line
   from 60/60 to 60/100 is added. With the left button, click the point; a click on the line raises a perpendicular there.
- **5.** **`WINKELHALBIERENDE`** (bisector): with two lines selected, draws the bisectors; with two parallels, the middle parallel. Lengthen
   them by stretching with the right button.
- **6.** **`INTERPOLATIONSKURVEN`** (curves): RMT chooses one of three curve types; then left clicks set the points.
- **7.** **`RADIUS ANFÜGEN`** (append an arc): RMT takes arc length and radius; the next click says on which side and in which direction. The
   arc comes as a group with its centre; ungroup it before appending another arc to it.
- **8.** **`STRECKE TEILEN`** (divide a line): marks divisions with short cross strokes (the line itself is not cut). RMT: number of parts,
   `LINEAR`, `LOGARITHMISCH` (up to 10 decades) or golden section.
- **9.** **`TRANSFORMIEREN`**: full version only: copies the selected object or group to a place given in Cartesian or polar
   coordinates from a reference point, repeated on each further click. In the demo `O.K.` gave no message and the selected shape
   disappeared from view, so save first.
- **10.** **`GERADE VERKÜRZEN`** (shorten): as 11, but the selected line is split into two.
- **11.** **`GERADE VERLÄNGERN`** (lengthen): a dotted guide follows the mouse parallel to the X or Y axis; click where the line should end.
    RMT: choose the axis, type a value, or `BIS ZUM...OBJEKT` (up to an object, which you then pick).
- **12.** **`screen FILE`** (save the visible part): see "Saving part of a drawing".
- **13.** **`SAVE`**: `Dateien wirklich sichern?` `JA` writes every loaded drawing under the name **first** loaded into its area.
    For another name use `SICHERN ALS:` in the file manager.
- **14.** **`FILEMANAGER`**: see "Files".
- **15.** **`PROGRAMMPARAMETER`**: how line widths are shown, which pattern file is loaded, automatic backup copies, and text spacing
    (`ENG`, as in the font, or `NORMAL`, fitted to the screen width). `OK` keeps the changes until you quit; `OK+SAVE` writes them to
    `PROJECT.PAR` at the end of the program.
- **16–20.** **`LIB 1` to `LIB 5`**: symbol libraries, see "Symbol libraries".

## Right column: screen, filling, finding, text, output
- **1.** **`REDRAW`**: draws the screen afresh. Right click also brings the overview picture up to date.
- **2.** **`calc`**: full version only. Opens `CALCULATIONS` for one simple selected object: `Umfang` (perimeter), `Fläche` (area),
   volume of revolution about an axis parallel to X at `Y =`, `Dichte von:` (density), `Masse` (mass), `Massenträgheitsmoment`
   (moment of inertia); buttons `CALC`, `EXIT`.
- **3.** **`FILL AREA`**: fills a closed outline of any shape with the present pattern. You first mark it with helper lines (a click for each
   end); the marks must run unbroken from the area's smallest to largest extent along both axes. If the fill leaks, `REDRAW`.
- **4.** **`FIND`** (catch points): a catch square finds points. RMT: `SCHNITTPUNKTE` (intersections only) or `ALLES` (also end points,
   corners; needed for markers). The full version can copy the coordinates to function keys F1 to F3.
- **5.** **`TEXT`**: text mode on and off, see "Text".
- **6.** **format text**: frame a piece of text, then drag the right end of the frame to stretch it to a length. Editing undoes it.
- **7.** **font and size** (`bB`): left click changes which four sizes the next buttons offer; right click chooses and loads fonts.
- **8–11.** **`6`, `8`, `10`, `12`**: text size for what you type next.
- **12.** **rotate text**: turns selected words by 90° counter-clockwise per click; not text inside groups.
- **13–18.** **`Norm`, `Fett` (bold), `Kurs.` (italic), `Out` (outline), `under-line`, `Draft`**: change the style of **selected** text;
    styles can be combined; not every printer can print Draft.
- **19.** **`Print`**: see "Printing".
- **20.** **`PRINT JOB`**: unattended printing and plot calculation of several jobs in a row.

## Bottom row: sheet, grid, views, look of the lines
- **1.** **`Quit`**: `Ja` leaves the program. Drawings are not saved for you: use `SAVE` first.
- **2.** **`DIN A`**: the sheet window `ZEICHENFORMAT` (also shown at start): `Das Grösstformat beträgt DIN A 0` (largest is A0), sheet
   `DIN A 0` to `A 5`, `Hoch` (portrait) or `Quer` (landscape), unit `m m`, `M` or `Inch`, `Gewünschter Masstab` (scale). The sheet
   size can be changed later; depending on it, up to four drawings can be worked on.
- **3.** **zero point**: left click, then click the new origin. RMT: type it; 0/0 removes it. Without one, measuring starts at the top left
   corner of the sheet. One per drawing.
- **4.** **`VISUELLER SNAP`**: new horizontal or vertical lines that coincide on screen with old ones get exactly their numbers.
- **5.** **`NUM.SNAP`**: lines can begin and end only on grid points.
- **6.** **grid**: on and off; RMT: grid spacing (used by the snap) and lines or dots.
- **7.** **`GESAMTÜBERSICHT`** (overview): the whole work area with all sheets.
- **8.** **`NORMALANSICHT`** (normal view, spelled `NORMALQNSICHT` in the help): a close view starting at the sheet's top left corner. With
   several drawings open you are first asked which one.
- **9–12.** **arrows**: move the view left, right, up, down by the step chosen with the next three. RMT on an arrow: the overview, where
   you drag a frame to the new place.
- **13–15.** **`1/1`, `1/n`, `Pix`**: step of a whole screen, a fraction of it (RMT sets it), or pixel scrolling: hold an arrow while a
    guide line runs to where the new edge should be.
- **16.** **`TRANSPARENT`**: patterns become see-through; text can also stand on a blank background.
- **17.** **patterns**: left click gives the selection the preset pattern. RMT: the pattern box; choose one and `OK` (applies to the selection
    at once and stays preset), or `Edit` to redraw patterns. Keep a copy of `PROJECT.PAT` first; each pattern can have a hatching for
    plotters.
- **18.** **`No Patt.`**: no fill, see-through.
- **19.** **line and text colour**: switches between black and white.
- **20.** **`No Line`**: no outline. An unfilled or white shape then becomes invisible but is still there.
- **21–22.** **arrow heads**: put an arrow on one end or the other of lines. The screen's arrows keep their size when you zoom.
- **23–26.** **line types**: solid, dashed, dotted and dash-dot. More types come from the line editor.
- **27.** **`LINIENBREITE`** (width): RMT: pens `Nr.1` to `Nr.8` = 0.18, 0.25, 0.35, 0.50, 0.70, 1.00, 1.40, 2.00 mm, or
    `Alternativ Breite in Pixeln`. Widths show on screen only when "Linienstärke anzeigen" is on. On a plotter the numbers are pens.
- **28.** **`LINIENEDITOR`**: RMT: define your own line type.
- **29.** **`CLIC`**: a click here deselects everything without hunting for an empty spot.

Line type, width, pattern, colour and fill icons **change the selected objects and also stay preset for what you draw next**.

## Views
The program starts in the overview. For careful work go to the normal view (bottom row, 8th): there one screen dot is 0.375 mm of the
sheet, so about 240 × 150 mm fit on screen. **Always type text in the normal view** (see "Text").

## Text
1. Click `TEXT`, click in the drawing where the text shall stand, type; **Return** starts the next line. Click `TEXT` again to finish.
2. Choose the size (`6` `8` `10` `12`) before typing. The standard fonts exist in 6, 8 and 10; the demo's `FONTS` folder also
   holds a 12.
3. To edit, switch text mode on and click the text with the **right** button (a word or the whole line, as set in the parameters). Styles and rotation work on selected text; `ALLES SELEKTIEREN` followed by `Fett` did not make a text bold.
4. After leaving text mode the screen may show only the text: click `REDRAW`.

**Trap: text moves.** In the overview or any other magnification the letters appear where you click while you type, but they are stored
as if the screen showed the normal view, and at the next redraw they are somewhere else. In the normal view they stay put.

While text mode is on, other functions (such as select all and delete) do not reliably act on shapes: leave it first.

## Dimensions
Automatic dimensioning (dimension and extension lines made for you) is in the full version only. The basic version expects you
to draw those lines yourself and only writes the number: select the object, click `BEMASSUNG` and place the number with the right
button.

A right click on `BEMASSUNG` opens `AUSGABEPARAMETER-NACHKOMMA-MASSE`: `Automatisch` (preset) or `Halbautomatisch` (semi-automatic),
`Keine Rundung` (no rounding) or round to multiples of 1.000, 0.500, 0.250, 0.100 (preset), 0.050, 0.025, 0.010 or 0.005 mm. Texts such
as tolerances are added with function keys, assigned with F10.

In the demo, after choosing `Halbautomatisch` and clicking the icon with a line selected, a small cross follows the mouse, but neither
mouse button produced a number. Write dimensions as text instead.

## Several drawings at once
The file manager has four squares (`SCHIRMORT:`, place on screen). Click one, then open a file: it becomes that quarter of the work
area. Each has its own file. Shapes can be drawn only in a quarter that has a file, otherwise `Zuerst eine Datei für diesen Bereich
öffnen!` (open a file for this area first; button `gleich`). With more than one drawing open, some functions (shape windows, `Print`,
normal view) first turn the pointer into a little four-square symbol: click the square of the drawing you mean. `ZIELEBENE:` chooses
the layer; the `BACKGROUND` layer cannot be edited.

## Files
**File manager** (left column, 14th): drives `A` `B` `C`; `kopieren` (copy), `schieben` (move), `Ordner` (folder), `umnennen` (rename),
`LÖSCHEN` (delete from disk), `FORMAT.` (format a disk), `Notizen` (notes); the name field; `O.K.weiter` (carry on), `O.K. ENDE`
(done), `CANCEL`. Typing goes into the path line until you click the name field. Do not click a drive without a disk: the window may stop
reacting to the mouse.

* `ÖFFNEN:` opens, or creates if the name is new. If the area already holds a drawing: `Dieser Bereich ist bereits mit X.CAD belegt.
  Y.CAD mergen?` `Merge` adds the second file to the first, `Abbruch` cancels.
* `SICHERN ALS:` saves the chosen area under the name in the field. It asks `n OBJEKTE in Datei X.CAD` `SAVEAS` / `Abbruch`; the
  number counts the file's records, so one line counts as 2.
* `ENTFERNEN:` empties the chosen area (`Gewählten Bereich ( Anzahl Objekte: n )` `löschen` / `Abbruch`). The file on disk stays.

**Saving part of a drawing**: move and enlarge the view until it shows the part, click `screen FILE`, open the file manager, type a new
name and click `SICHERN ALS:`. You get an A5 landscape drawing of what was visible, scaled to the sheet (to open it, choose `A 5` `Quer`). Its contents are a special
group that cannot be ungrouped, and no further screen file can be made from it.

**File kinds**

| File | What |
|---|---|
| `*.CAD` | drawing (the only drawing format; samples `053DEMO.CAD`, `TITEL.CAD`) |
| `*.BAK` | backup of the previous version |
| `LIB1.LIB` … `LIB5.LIB` | symbol libraries (the demo has only `LIB1.LIB`) |
| `PROJECT.PAR` | settings saved with `OK+SAVE` |
| `PROJECT.PAT` | fill patterns |
| `FONTS\*.FNT` | screen fonts |
| `PROJECT.PRG`, `.RSC`, `.BIN`, `.HLP` | the program, its windows, data and help |

A `.CAD` file is big-endian binary: 92 bytes of header (sheet settings and a checksum), then 36 bytes per record, with coordinates in
1/100000 mm from the sheet's top left, Y downwards.

## Symbol libraries
`LIB 1` opens a window `ELEMENTE ZUM PROBIEREN` (elements to try out) with screws, nuts, a transistor, logic gates, a lightning flash
and a machine part. **Drag** a part out of the window with the left button (a frame follows the pointer) and let go in a drawing that
has a file open. Right click on a `LIB` icon sets the folder where `LIB1.LIB` to `LIB5.LIB` are looked for, so several folders give you
more than five libraries.

**Warning:** the library window takes over the program: no icon works while it is open. Clicking a corner box to close it raised
`Fehler: 18 ◇ PROGRAMMENDE. vorher Dateien sichern ?`, answering `JA` led to `Fehler # 000` and the program ended **without saving**
(under EmuTOS). Save your drawing before opening a library, and do not rely on keeping a placed symbol.

## Printing and plotting
The demo cannot do either: after `Print` (and, with several drawings open, the choice of one) it answers `Angewählte Funktion ist nicht
in der DEMO implementiert.` In the full program an output window offers `MATRIXDRUCKER` (dot matrix printer) or `PLOTTER`, reductions
and print quality, `O.K.` starts, the Atari's **Undo** key stops; a plot file `.PLT` can be written alone. The program drives
9- and 24-needle printers and HPGL plotters.

## Messages and traps
* `Fehler: … ◇ PROGRAMMENDE. vorher Dateien sichern ?` (error, end of program; save files first?) `JA` / `QUIT`: the program's own
  catch-all for errors. `JA` may fail too, so **save often**.
* `Format nicht passend! Datei benötigt …`: the file was drawn on another sheet. Choose that sheet with `DIN A`.
* Shapes gone from the screen after typing text: `REDRAW`.
* `LÖSCHEN` asks nothing. `UNDELETE` helps only straight afterwards.
* `TASCHE / NUT` and closing the library window end the program.
* HELP works about 29 times in one run, then `Datei PROJECT.HLP nicht gefunden!` (`Abbruch`); restart the program (seen under EmuTOS).
* A dialog's values come from the last or selected object: check every field.
* If clicks on icons do nothing, a window or a mode is still waiting: finish it, or open and close the file manager.
