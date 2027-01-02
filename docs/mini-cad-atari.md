# Using Mini-CAD (Atari ST, 1986)

Mini-CAD is a very small 3D solid modeller for the Atari ST. You set nine numbers (size, position, rotation), click a shape, and it draws a shaded box, ball or tube with hidden surfaces removed. **It cannot save, load, export or print.** The picture on the screen is all there is.

The program file is `B200.PRG`. The disk comes with a one-page German manual (`BEDIENEN.DOC`), most of the C source, and `INFO.TXT`, which gives Dr. med. P. Spoleanschi of Frankfurt am Main as the contact for information and exchange of experience. The files on the disk are dated February 1986.

## What you need

- An Atari ST with a colour monitor, or an emulator, in **medium resolution** (640 x 200). The screen layout is made for it.
- No key, dongle or installation. Copy the folder and double-click `B200.PRG`.
- It works in Hatari with EmuTOS 1.4 (machine type ST, colour monitor, medium resolution).

## The screen

- **Left:** ten buttons in a column: `cubus`, `kugel`, `zyl`, `kanton`, `kantof`, `ohne`, `zyl on`, `cls`, `Neu MP`, `ENDE`.
- **Beside them:** nine values, each with `+` and `-`: `GX GY GZ` (size), `MX MY MZ` (position), `A1 A2 A3` (rotation). A value's number appears only after you have changed it; all start at 0.
- **Middle:** the drawing area. The bars around it show the position and size set: top for X, right for Y, left for Z.
- **Small square at the bottom left:** white means the program is waiting for a click. Dark means it is drawing; wait.

Only the mouse (left button) is used.

### Clicking: the one thing to get right

- To press a **button**, click the little square to the left of its name, or the first three letters of the name.
- From the fourth letter on, the rest of the name counts as **`+` for the value in that row**. Clicking the middle of the word `cubus` changes `GX` instead of drawing a box.
- `+` and `-` change the value by 1 per click. **Hold the button** and it runs on, quickly. There is no way to type a number. Let go a little early and finish with single clicks.

## The first screen: demonstrations

The program starts with this text in the drawing area:

```
cubus= kreuz  kugel= perlen
zyl= glucose  cls= tisch zylon= ende
```

| Click | Demonstration |
|---|---|
| `cubus` | a cross made of boxes (`kreuz`) |
| `kugel` | a string of pearls (`perlen`) |
| `zyl` | a glucose molecule with its formula (`glucose`) |
| `cls` | a table and a chair (`tisch`) |
| `zyl on` | **end of the demonstrations: this is how you get to work** |

When a demonstration has finished, press any key to get the first screen back. A demonstration leaves its numbers in the nine values, and the screen may stay in its colour (green or blue). If you have pressed `+` or `-` before starting one, its picture comes out askew. For a clean start, click `zyl on` straight away.

After `zyl on` the text stays in the drawing area until you click `cls`.

## A worked example: a ball on a post

The result is a flat base, a round post standing on it and a ball on top, with its edges outlined. Start the program fresh.

1. Click `zyl on`, then `cls`, then `kanton` (remember edges, for step 5).
2. **Base.** Set `GX` 30, `GY` 8, `GZ` 15, `MY` 40. Click `cubus` and wait for the white square.
3. **Post.** Set `GX` 5, `GY` -60, `GZ` 1, `MY` 72. Click `zyl on`.
4. **Ball.** Set `GX` 18, `GZ` 10, `MY` -6. Click `kugel`.
5. **Edges.** Set `GZ` 0, then click `kanton` again.

Why `MY` looks odd: the box takes `MY` in screen lines, while balls and tubes take half lines. So the post starts at 72, which is line 36, the top of the base (40 minus half of `GY` 8).

A finished picture stays until you click `cls` or quit, so photograph or capture it now (see below).

## The nine values

| Value | Meaning |
|---|---|
| `GX` | box: half the width. Ball: radius. Tube: radius |
| `GY` | box: half the height. Ball: not used. Tube: length of one piece; positive goes down, negative goes up |
| `GZ` | box: half the depth. Ball: brightness. Tube: how angular it is. `0` with `kanton`: draw the edges |
| `MX` | position, right is positive |
| `MY` | position, **down** is positive |
| `MZ` | position, away from you is positive; it moves the object up and to the right |
| `A1` | turn about the vertical axis |
| `A2` | tip about the horizontal axis (towards or away from you) |
| `A3` | turn in the plane of the screen; positive is clockwise |

**Units.** Across, one unit is one pixel. The drawing area is 200 units wide, so `MX` from -100 to 100 stays inside it. (0, 0, 0) is its middle. Equal `GX` and `GY` look square on a colour monitor. Depth is drawn slanted, at about a third.

**`MY` counts differently.** For a box, 1 is one screen line (the area is 200 lines high). For a ball or tube, 1 is half a line. To put a ball at the height of a box, give it twice the box's `MY`.

**Angles** are in steps of about 10 degrees: 9 is a quarter turn, 18 a half turn. A round dial beside `A1`, `A2`, `A3` shows the angle. Balls look the same at any angle.

**Limits.** The program sets no range: values can go far below zero or far past the area. Whatever falls outside the drawing area is simply not drawn (wireframe lines are not cut off this way, according to the source). A box treats a size below 1 as 1. Keep `GX` positive for balls and tubes. There is no limit on the number of objects, because only the picture is kept.

## Every button

### `cubus`: a box

Draws a box of width 2 x `GX`, turned by `A1 A2 A3`, centred on `MX MY MZ`. Some faces are white, and then look as if they were missing; draw edges (`kanton`) to show them. A box of size 20, 20, 10 takes about 12 seconds on an 8 MHz ST.

### `kugel`: a ball

Radius `GX`, lit from the upper left. `GZ` sets how light it is: about 4 is nearly black, 10 is medium with a highlight, 30 is a pale crescent. (The German manual says the opposite; this is what the screen shows.) `GZ` 0 or 1 draws as 10.

**Never click `kugel` in wireframe mode (`ohne`): the program crashes** with a bus error, and the picture is lost. This was with EmuTOS.

### `zyl on`: start a tube

Draws one piece of tube starting at `MX MY MZ`, radius `GX`, length `GY`, turned by `A1 A2 A3`.

`GZ` is the angle between the tube's sides, in steps of 10 degrees:

| `GZ` | Shape |
|---|---|
| 0 or 1 | round (36 sides); 0 is changed to 1 |
| 2 | 18 sides, looks round |
| 9 | square |
| 12 | three sides |
| 18 | a flat sheet, which can be edge-on and invisible |

Use numbers that divide 36 (1, 2, 3, 4, 6, 9, 12). Others leave the tube open along one side.

### `zyl`: carry the tube on

Adds to the **end of the last tube** and ignores `MX MY MZ`. This is the program's modelling tool:

- **Longer:** click `zyl` again.
- **Taper, funnel, vase profile:** change `GX`, click `zyl`. The new piece goes from the old radius to the new one.
- **Flat ring or flange:** set `GY` 0, change `GX`, click `zyl`.
- **Bend:** change `A1`, `A2` or `A3`, click `zyl`. The tube turns one step at a time, drawing a piece of length `GY` for each step. A change of 9 is a quarter bend made of 9 pieces, so make `GY` small first (try 8).

Keep `GZ` the same along one tube, or the joints do not fit. Two or three angles can change at once. The German manual says that if you get endless loops or odd pictures, "D'ONT PANIC!".

`cls` does not forget the end of the tube: `zyl` afterwards carries on from where it was. Before any `zyl on`, `zyl` draws a cone from the middle of the area.

### `kanton`, `kantof`: edges

Edges are a second pass:

1. Click `kanton`. Everything drawn from now on is remembered for edges.
2. Draw your objects.
3. Set `GZ` to 0 and click `kanton` again. Lines are drawn where one surface meets another or the background.

`kantof` switches remembering off. Either button also ends wireframe mode. While `kanton` is on and `GZ` is 0, the edge pass runs after every button press.

### `ohne`: wireframe

From now on boxes and tubes are drawn as lines, with nothing hidden. It stays on until you click `kantof` or `kanton`. Not for balls (crash, above).

### `cls`: clear

Empties the drawing area and the memory of what hides what. The values and the drawing mode stay. There is no undo and no way to remove one object.

### `Neu MP`: take a position from the picture

The pointer becomes a cross. Click on a surface already drawn: `MX MY MZ` are set to that point, so the next object can be placed on it.

- If you click the background, a bar flashes at the top right, nothing changes and the pointer stays a cross. Click `Neu MP` and try again.
- Click only inside the drawing area.
- The `MY` it gives is in screen lines: right for a box. **Double it for a ball or tube.**

### `ENDE`: quit

Click `ENDE`, then press a key. You are back at the desktop and the picture is gone. `ENDE` does nothing on the first screen: click `zyl on` before it.

## Keeping a picture

The program writes no files, so capture the screen from outside:

- **Real machine:** photograph the monitor.
- **Emulator:** use its screenshot command. In Hatari, `AltGr`+`G` saves the screen as `grab0001.png` (and counts up).

Write the nine values beside the picture if you want to build the model again: with the order of the buttons you clicked, they are the only record.

## If something goes wrong

| What you see | Reason |
|---|---|
| A number changed instead of a shape appearing | You clicked too far right on the button's name |
| Nothing happens on a click | It is still drawing (bottom-left square dark) |
| Nothing is drawn | The object is outside the area, or too small (sizes still 0) |
| A ball or tube is not level with a box | `MY` counts half lines for balls and tubes |
| `zyl` draws somewhere unexpected | It continues the last tube; use `zyl on` to start at `MX MY MZ` |
| A face of a box is missing | It is white; draw the edges |
| A smear beside a number | The pointer was over it while it changed; the number is still right |
| `Panic: Bus Error` | `kugel` in wireframe mode. Press a key and start the program again |
