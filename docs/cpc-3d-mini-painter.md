# Using 3D Mini-Painter (Amstrad CPC BASIC, 1988/89): wire-frame solids from a profile

[![A sand glass as a wire frame](pictures/cpc-3d-mini-painter.png)](https://youtu.be/BDx2CEqu6Qc)

3D Mini-Painter is by **Volker Nordhoff**, a type-in listing in the German magazine **CPC Amstrad International** (1988/1989). You draw one side of an outline as points; it turns the outline round a vertical axis into a solid with 3 to 8 sides or a round one, and draws it as a wire frame. Figures can be saved as number files and the picture as a screen dump. All texts are German, written without umlauts.

There's a [film of drawing a pulpit sand glass](https://youtu.be/BDx2CEqu6Qc) in it.

## Start
On a CPC 6128 (the magazine entry says 64K and AMSDOS are enough), with `3DPAINT.BAS` on disk:

    run"3dpaint

To keep your files on a second drive: `|b` first, then `run"a:3dpaint`.

## Main menu: "3D MINI-PAINTER"
Press the digit; no ENTER.

| Menu text | Meaning |
|---|---|
| 1) KOERPER ERSTELLEN | create a body |
| 2) KOERPER LADEN | load a body |
| 3) KOERPER ABSPEICHERN | save the body |
| 4) BILDSCHIRMABDRUCK SPEICHERN | save the screen picture |
| 5) BILDSCHIRMMODUS AENDERN | change the screen mode |

There is no quit entry: press **ESC twice**.

## 1) Creating a body
First choose the **GRUNDFORM** (*basic shape*, the cross-section):

| Key | German | Sides | Angle step stored |
|---|---|---|---|
| 1 | DREIECKIG | triangle | 120 |
| 2 | VIERECKIG | square | 90 |
| 3 | FUENFECKIG | pentagon | 72 |
| 4 | SECHSECKIG | hexagon | 60 |
| 5 | SIEBENECKIG | heptagon | 51 |
| 6 | ACHTECKIG | octagon | 45 |
| 7 | RUND | round (45 sides) | 8 |

Then the drawing box appears, headed **GESETZTE PUNKTE** (*points set*) with their count.

| Key | Does |
|---|---|
| cursor keys (hold) | move the one-pixel cursor, 4 units (2 pixels) a step |
| SPACE | set a point (a dot appears just right of the cursor) |
| COPY | finish and draw; needs at least 2 points |

- Set the points **in order along the outline**, top to bottom or bottom to top. No lines are shown while you draw, only dots, and there are **no coordinates, no delete and no undo**. To start again, finish and choose 1.
- A place that already has a point is refused.
- **50 points at most**; after the 50th, drawing starts by itself.
- **Where the axis is:** not the box's left edge but a little to the left of it. The box's leftmost cursor position is already 12 units away from the axis, so a body drawn here always has a hole or neck of at least that radius. See "Exact values" for how to get a real tip.
- The joystick is not used (the program reads only the keys above).

## The picture
The body is drawn in the screen mode set by menu 5 (normally mode 2) from a fixed viewpoint, slightly from above: each ring is an ellipse a quarter as high as wide. **The view cannot be turned, moved or zoomed.** Vertical edges join successive points; full rings are drawn only at the first and last point and where the outline turns (a highest, lowest, widest or narrowest spot, or the end of a level run). At other points there is no ring.

When **[COPY]** appears at the top left, press COPY to return to the menu. Wait for it: a few points with few sides take seconds, but a round body of 33 points (the TEDDY example) was still drawing after two and a half minutes.

**Heptagon trap:** 7 × 51 = 357, not 360, so every seven-sided ring has a small gap or kink.

## 3) Saving and 2) loading a body
- Save: **S P E I C H E R N** / `FILENAME :` type up to 8 characters **without extension**; `.3d` is added.
- Load: the screen lists the `*.3D` files of the current drive, then `LADEN!!!  FILENAME :` (*load*). Type the name without extension. The body is drawn at once; COPY returns to the menu.
- To use another drive, give it with the name (`a:teddy`) or set it before starting.
- A wrong name ends the program with `NIX     .3D  not found` (here for the name `nix`) and `Ready`; type `run`. A body in memory is lost by `run`; `goto 90` keeps it.
- Do not save before you have made or loaded a body: the file holds no points and angle 0, and loading it would loop forever.

The original disk has four examples: FLASCHE (*bottle*), MAUS (*mouse*), MONDBAS (*moon base*), TEDDY.

### File format (.3d)
Plain text, lines ended CR LF, then &1A (the rest of the record is filler):

    angle step          (120, 90, 72, 60, 51, 45 or 8)
    number of points
    x           y       (one line per point, in drawing order)

`x` runs from 56 to 157 and `y` from 3 to 130 when drawn in the box; the values are cursor position ÷ 3. The radius is `2*(x-50)` screen units, so **x = 50 is on the axis**; the height is `50 + 2*y` on the 640 × 400 screen.

## 4) Saving the picture
`NAME DES FILES :` (*name of the file*) at the bottom: up to 8 characters (longer names are cut; an empty one is asked again). The program changes to the current screen mode, puts the last drawn picture back and saves the 16K screen as `NAME.PIC` (binary, load address &C000). The `[COPY]` marker is not in it. To see it:

    mode 2:load"glass.pic",&c000

Use the mode it was drawn in; colours are not stored. Change the mode **before** drawing, not between drawing and saving. Choose 4 only after a body has been drawn.

## 5) Screen mode
`MODE :` 0, 1 or 2 (anything else is asked again). It sets the mode for drawing the body: 2 is the sharpest (the default); 0 and 1 are coarser. The menu itself stays in mode 1.

## Exact values and editing (BASIC)
The program cannot edit a body, but its variables survive ESC ESC: `ee` = angle step, `anz` = number of points, `xx(n)`, `yy(n)` = the points. Type `goto 90` to return to the menu with them (**not** `run`, which clears everything), then save or look.

    print ee;anz:for t=1 to anz:print xx(t);yy(t):next
    xx(2)=50                       move point 2 onto the axis (a tip)
    ee=90:goto 90                  same outline, square instead

A whole body can be typed this way:

    ee=60:anz=2:xx(1)=75:yy(1)=10:xx(2)=75:yy(2)=100:goto 90

Then 3 saves it, and 2 loads and draws it. (`goto 90` needs the program to have been run once. This trick is ours, not the author's.)

## More sides (from the magazine article; tried with 12)
The article says further shapes can be added: a menu line and `505 IF a$="8" THEN ee=360 divided by the number of corners`. For twelve sides:

    495 PRINT"8) ZWOELFECKIG"
    505 IF a$="8" THEN ee=30:GOTO 160

(The article prints the menu line as 415, which would put it inside the drawing loop; use 495.) Pick a number that divides 360.
