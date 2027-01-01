# Using Perspektive 1.1 (Atari ST, about 1990): 3D views from files of points

[![A barn beside a henhouse](pictures/perspektive-pd-atari.png)](https://youtu.be/elNIC-aJpMI)

Perspektive 1.1 is a small German program for the Atari ST that shows three-dimensional objects in perspective, as a wire-frame or with the hidden lines removed. You can move the viewer, turn and shift the model, join several models and export the picture. It was written by Timm Braasch of Braunschweig in Turbo C 2.0 and released by the author as public domain.

**It has no editor.** You cannot draw in it. A model is a plain text file with the extension `.PER`, which you write in any text editor. Most of this guide's value is in the section on that file.

The program's own description (its About box): "Dieses Programm dient zur räumliche Darstellung von beliebigen konvexen Körpern mit einer 3-Punkt-Perspektive! Hidden-Lines werden auf Wunsch entfernt!" (This program shows any convex bodies in space with a 3-point perspective. Hidden lines are removed if you wish.)

There's a [film of drawing a barn that doesn't hide the henhouse](https://youtu.be/elNIC-aJpMI) in it.

## Files and starting

| File | What it is |
|---|---|
| `HIDDEN.PRG` | the program |
| `HIDDEN.RSC` | its menus and dialogs; keep it in the same folder |
| `README` | a short German note by the author |
| `DODEKA.PER` | sample: a dodecahedron (20 points, 12 faces) |
| `DODO.PER` | sample: two twelve-sided solids, one partly inside or behind the other (40 points, 24 faces) |
| `HAUS.PER` | sample: a house with several wings, seen from close by (130 points, 59 faces) |
| `KREIS.PER` | sample: a circle of twelve dodecahedra (240 points, 144 faces); takes a few seconds to load |

Put the files in one folder and start `HIDDEN.PRG`. To run it today, the free emulator Hatari with the free EmuTOS 1.4 works: a plain ST with monochrome monitor (640 × 400), and the folder mounted as hard disk C:.

## The screen

A menu bar, and under it the drawing. At start the drawing is empty. The menus drop down as soon as the pointer touches their title. Once a model is loaded you see:

- the model;
- a small **×**, which marks the Blickpunkt (the point you are looking at);
- a dash-and-dot line, the horizon.

Both marks can be switched off in the **Flags** menu.

## Writing a PER file

### A worked example

Type this into a text editor and save it as `HUT.PER`. It is a small house, 4 long, 3 deep, walls 2 high, with a gable roof whose ridge is at height 3.5, and a door.

```
12 -9 7
2 1.5 1.5
2 1.5 1.5
1 0 0 0
2 4 0 0
3 4 3 0
4 0 3 0
5 0 0 2
6 4 0 2
7 4 3 2
8 0 3 2
9 0 1.5 3.5
10 4 1.5 3.5
11 1.5 -0.05 0
12 1.5 -0.05 1.2
13 2.5 -0.05 1.2
14 2.5 -0.05 0
9999 0 0 0
1 1 2 3 4 1
1 1 5 6 2 1
1 2 6 7 3 2
1 3 7 8 4 3
1 4 8 5 1 4
2 6 10 7 6
2 8 9 5 8
2 5 9 10 6 5
2 7 10 9 8 7
3 11 12 13 14 11
9999
```

### Line by line

| Lines | Numbers | Meaning |
|---|---|---|
| 1 | `x y z` | **Standort**: where the viewer stands |
| 2 | `x y z` | **Blickpunkt**: the point the viewer looks at |
| 3 | `x y z` | **Mittelpunkt**: the point shown in the middle of the screen; also the centre of rotations. Usually the same as line 2 |
| next | `number x y z` | one line for each point (corner) |
| | `9999 0 0 0` | end of the point list. All four numbers are needed |
| next | `object p1 p2 … p1` | one line for each face: an object number, then the point numbers round the face, **ending with the first one again** |
| last | `9999` | end of the face list |

In the example the five faces numbered 1 are floor, front wall (y = 0), right wall (x = 4), back wall (y = 3) and left wall (x = 0); the faces numbered 2 are the two gable triangles and the two roof slopes; number 3 is the door.

### Coordinates

X and Y lie on the ground and **Z is height**. In the plan view (Vogelperspektive) X runs to the right and Y upwards. There is no unit: use metres, centimetres or anything else, as long as viewer and model use the same one.

### Numbers

- Use a decimal **point**, never a comma. Whole numbers (`4`) and forms such as `5.` are fine.
- Separate numbers with spaces or line breaks. The program reads them one after another, so several points or faces may share a line. The program's own saved files have two points on each line.
- Line ends may be Atari/DOS (CR LF) or LF alone.
- **No text, comments or headings** anywhere in the file.
- Point numbers need not start at 1, be consecutive or be in order. According to the program they are 16-bit integers ("Nr. sollte im Integer-Bereich liegen"), so keep them below 32767. Do not use 9999, which ends the list. `KREIS.PER` goes up to 1120.

### Faces: go round clockwise

A face is visible from **one side only**. Looking at it **from outside** the body, its corners must run **clockwise**. The front wall `1 5 6 2 1` goes, seen from the front: bottom left, top left, top right, bottom right.

The floor follows the same rule seen from below, which looks anticlockwise in a plan.

A face wound the wrong way looks normal in the wire-frame view but **disappears when hidden lines are removed**. A free-standing wall seen from both sides needs two faces, one each way round.

Faces and bodies should be **convex** ("Objekte sollten rechtsrum orientiert und konvex sein"). Build an L-shaped part from two convex pieces.

### A single line

Write a face with two points: `4 15 16 15` draws a line from point 15 to point 16. To try it, add the points `15 5 0 0` and `16 5 0 3` before `9999 0 0 0`, and that face before the last `9999`: a pole beside the house.

### Doors and windows

An edge that lies inside another face, such as a door drawn exactly on a wall, is lost with hidden lines on: the door vanishes, and with it the piece of the wall's edge under it. Move it a little towards the viewer's side. The door above stands at y = −0.05 in front of the wall at y = 0.

### Sharing points

The author advises giving the same place the same point number. Two points at one place can cause side effects, such as a missing line (which the author notes can sometimes be useful).

### Object numbers

They are 16-bit integers (a larger number such as 40000 is saved as a negative one). They need not be unique. Faces with the same number can be looked at together with **Edit > Show Objekt**.

### A mistake hangs the program

The program does not check the file and has no error message. In each of these cases it stopped responding, with the file box still on the screen:

- the final `9999` is missing (after some seconds: `Panic: Bus Error`);
- a face does not come back to its first point;
- there is a word in the file;
- a number has a decimal comma.

You must then reset the Atari and start the program again. Check these four things first.

Files from version 0.9 of the program cannot be read; only their point table can be reused.

### Size

A model of 400 points and 300 faces works. One of 800 points and 600 faces crashed the program back to the desktop. Large models take a while to draw; the mouse pointer is hidden until it is done, and keys are best left alone until it is back.

## First session

1. Start `HIDDEN.PRG`.
2. **Datei > Laden...** (Control+L). In the box "Lade Datensatz" (load data set) pick `HUT.PER`, or click the `Selection:` line, type `HUT.PER` and press Return. You see the house as a wire-frame.
3. **Flags > Hidden** (Control+H). The hidden lines go. Press again for the wire-frame.
4. Press `<` to make the picture bigger, `>` for smaller, `0` for normal.
5. **Parameter > Transformationen...** (Alternate+K). With the cursor in the first angle press Esc, type `0900000` (90.0000°) and click **Let's Fetz!** ("let's go"). The house turns a quarter about the vertical.
6. **Datei > Sichern...** (Control+S), type a new name such as `HUT90.PER`.
7. **Datei > Banane** (Control+Q) leaves the program.

## Menus and commands

In the menus `^` means Control and the other mark before a letter means Alternate. A letter or sign without a mark is pressed by itself.

### Desk menu (Atari symbol)

**Perspektive** shows the About box with the author's address; close it with **Ach nee!** ("you don't say").

### Datei (File)

| Entry | Key | What it does |
|---|---|---|
| Laden... | ^L | loads a `.PER`, replacing the model in memory |
| Zuladen... | ^M | loads a `.PER` **in addition** to the model (see "Joining models") |
| Sichern... | ^S | saves model and view as `.PER` |
| Banane | ^Q | quits **at once**, without asking and without saving. The author's joke: whoever looks for the exit should look for a banana |

The `.PER` you save holds the present Standort, Blickpunkt and Mittelpunkt and the present coordinates, including all turns and shifts. It does not hold the zoom, the arrow-key panning, the Flags or whether hidden lines are on.

### Parameter

| Entry | Key | What it does |
|---|---|---|
| Standort... | Alt+S | where you stand |
| Blickpunkt... | Alt+B | what you look at |
| Mittelpunkt... | Alt+M | what is in the middle of the screen, and the centre of rotation |
| Vergrößerungsfaktor... | (Alt+V, does nothing) | (magnification factor) not implemented: chosen from the menu it says "GEM-Error: Not implemented!", button **notiert** ("noted"). Use `<` `>` `0` |
| Sichtwinkel... | (Alt+W, does nothing) | (angle of view) not implemented, same message |
| Transformationen... | Alt+K | turns and shifts the model |

**Standort, Blickpunkt, Mittelpunkt** each open a box with X, Y, Z, showing the present values, and the buttons **Abbruch** (cancel) and **Okay!**. A field has eight digits before the point and four after it, and you type digits only. Down arrow goes to the next field, Esc empties one. For −12 type `-00000120000`; for 4 type `000000040000`.

**Transformationen** ("Koordinatentransformationen"):

- **α β δ**, "Verdrehung um Mittelpunkt" (rotation about the Mittelpunkt), in degrees, three digits and four decimals; type the seven digits, `0450000` for 45°. **No minus sign here**: for −90° type 270 (`2700000`). A minus is taken as part of the number and gives a wrong angle.
- **X Y Z**, "Verschiebung" (shift), added to every point. Typed like the Standort fields: `000000100000` is 10, `-00000020000` is −2.

| Angle | Turns about | 90° moves |
|---|---|---|
| α | the vertical axis (Z) | +X to +Y (anticlockwise in plan) |
| β | the Y axis | +X to +Z (up) |
| δ | the X axis | +Y to +Z (up) |

Click **Let's Fetz!** to carry it out or **Abbruch** to cancel. When several are given at once they are done in the order α, β, δ, then the shift. These commands change the point coordinates themselves, so the result is saved by Sichern. Expect tiny rounding errors (3.500003 for 3.5). To get the old model back, load the file again. A shift moves the model only; Blickpunkt and Mittelpunkt stay where they were, so a large shift takes the model out of the picture.

### Sicht (View)

| Entry | Key | What it does |
|---|---|---|
| Bild verkleinern | `>` | picture smaller |
| Bild normal | `0` | normal size |
| Bild vergrößern | `<` | picture bigger |
| Mitte auf Blickpunkt | `=` | (centre on view point) puts the Blickpunkt in the middle of the screen, by setting the Mittelpunkt to it |
| Vogelperspektive | `V` | (bird's-eye view) moves the Standort 50 units straight above the Blickpunkt: a plan |
| Bild hoch, runter, links, rechts | arrow keys | moves the picture up, down, left, right |

The **arrow keys move by a very large step**, about a whole screen, so one press usually leaves an empty window. Press the opposite arrow to come back. `0` does not undo it, and neither does loading a file.

After `V`, the Standort stays overhead. To go back, type the old Standort again or reload the file.

### Edit

**Show Objekt** opens a small box: "Objekt = 1". Type a number (Esc first) or use the up and down arrow buttons, then click the button **Objekt**: a face with that number is marked in the drawing. Each further click on Objekt moves to the next face with the same number (the author says Enter does too). **CANCEL** closes the box. The box sits in the middle of the screen; to see what is behind it, give the file a Mittelpunkt to one side of the model so that the model is drawn beside the box.

**Edit Objekt** only says "Coming soon! (mal nachfragen)" ("just ask"). There is no editing. Click the text to close it.

### Flags

A tick marks what is on. At start Guck and Horizont are on.

| Entry | Key | What it does |
|---|---|---|
| Sicht | `S` | can be ticked; it makes no visible difference in an ordinary view |
| Guck | `G` | the × at the Blickpunkt |
| Punkt | `P` (press p without Shift) | draws the points only, as single dots; only points that belong to a face. Exports still contain the lines |
| Horizont | `H` | the horizon line |
| Nummern | `N` | (point numbers) greyed out: not available |
| Hidden | ^H | removes hidden lines |

### Support

| Entry | Key | What it does |
|---|---|---|
| Save Campus | ^C | exports the picture as `.CAD`, box "Sichere Campusfile" |
| Save Arabesque | ^A | exports the picture as `.AOB`, box "Sichere Arabesque-File" |
| GemFile | ^G | GEM metafile; greyed |
| GemImage | ^I | GEM image; greyed |
| Ausdruck | ^P | print; greyed |
| Nº-Offset | ^N | renumbers the points of the loaded model |

The program says GEM exports are only available when GDOS or a similar driver system is installed ("wenn GDOS o.ä. installiert ist").

### Infos

Five pages of text by the author:

- **Datensatz** (data set): the layout of a `.PER` file (button **Aha!**).
- **Sourcecode**: the source can be had from the author by post; changes are expressly allowed (address of 1990s Germany, probably no longer valid).
- **Menüpunkte**: hints on quitting, merging and keys.
- **Public-Domain**: the declaration, and a wish list: graphical input and light effects such as shadows.
- **Exporte**: the export formats (button **Mal sehn!**, "we'll see").

Return closes them.

## Joining models

**Zuladen** adds the points and faces of a second file. Its Standort, Blickpunkt and Mittelpunkt replace yours. The program takes the point numbers as they are ("die Punkte ohne Rücksicht reingezogen"), so if both files use the same numbers, faces get the wrong corners and the picture is garbled. Don't save such a model: the file holds each number twice and may look different again when reopened.

To avoid that:

1. Load the first model.
2. **Support > Nº-Offset** (^N), "Nummern-Offset". Type an offset such as `00100` and click **Mach hin!** ("get on with it"). All point numbers of the loaded model, and its faces, go up by 100.
3. **Zuladen** the second model, whose numbers must be below 100.
4. Save.

The author says the offset can also lower the numbers. Object numbers are not changed.

A second model is placed where its coordinates say. To put a copy somewhere else: load it, shift it with Transformationen, save it under a new name, then join.

## Exports

Both formats hold **only the flat picture as lines**, in the present view: no 3D and no faces. With Hidden on you get only the visible pieces. In the wire-frame an edge shared by two faces is written for each of them, and a single line (a face of two points) is written twice. Lines that run off the screen, after zooming or moving the picture, are written in full with coordinates outside the screen area. Each press of `<` or `>` changes the size by a factor of 1.2.

- **`.CAD` is for TechnoBox's CAD program for the Atari** (the menu calls it Campus; the Infos page "TechnoBox-CAD"). It is binary: a 64-byte header, then 20 bytes per line: a 4-byte mark and x1, y1, x2, y2 as Motorola Fast Floating Point numbers. They are millimetres with y upwards; the 640 × 400 screen covers about 320 × 200 mm.
- **`.AOB` is for Arabesque**, the Atari drawing program (its vector object file; the program also calls it "ABM"). It is binary: an 18-byte header starting `tC`, then 26 bytes per line, with coordinates as signed 16-bit integers of about the screen position × 22.47, y downwards.

To export a measurable plan, press `V` first, then export.

## Quick key list

| Key | | Key | |
|---|---|---|---|
| ^L | load | `>` `0` `<` | smaller, normal, bigger |
| ^M | load in addition | `=` | centre on Blickpunkt |
| ^S | save | `V` | view from above |
| ^Q | quit | arrows | move picture (large steps) |
| ^H | hidden lines | `G` `H` `P` `S` | flags |
| ^C ^A | export CAD, AOB | Alt+S B M K | view and transformation boxes |
| ^N | point-number offset | | |

## Troubleshooting

| What you see | Cause and cure |
|---|---|
| The program hangs while loading | a mistake in the `.PER` file (see above) |
| Faces vanish with Hidden on | wound anticlockwise; reverse the point order |
| A door or window vanishes | it lies in the wall; move it slightly outwards |
| Just after loading with Hidden on, something is missing (seen after a model with a vanished face) | press ^H twice to redraw |
| A line that ends behind the viewpoint is missing | it is left out whole, not cut off (seen with one line); move the Standort further back |
| Much of the picture is missing from some viewpoints | the author names this as a weakness: some borderline cases are not handled. Move the Standort a little |
| You can see into an object from behind | a face has no back; add faces wound the other way |
| Empty window after using the arrow keys | press the opposite arrows; reloading does not help |
| Empty window after a shift | the model has left the view: reload the file, or set the Blickpunkt and Mittelpunkt to the new place |
| A menu seems to ignore keys | a menu is still open; click on the empty drawing area |
