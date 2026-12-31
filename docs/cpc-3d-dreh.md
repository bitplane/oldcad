# Using 3D-Dreh (Amstrad CPC BASIC, 1986): wire-frame figures turned from a profile

[![A bird feeder as a wire frame](pictures/cpc-3d-dreh.png)](https://youtu.be/65uhObTyE7c)

3D-Dreh ("3-D-DREH-FIGUREN", *3D turned figures*) is by **Frank Müller** (the listing says "VON FRANK MUELLER") and was printed as a type-in listing in a special issue (*Sonderheft*) of the German magazine **Happy Computer**. You give it one half of an outline, as a chain of points. It turns that chain round the vertical axis in six steps and draws the result as a wire frame, from any three angles. All its texts are German and are written without umlauts.

There's a [film of drawing a bird feeder](https://youtu.be/65uhObTyE7c) in it.

## Start
On a CPC 6128, with the disk that holds `3D-DREH.BAS`:

    run"3d-dreh

Three pages of instructions come first; press any key at **TASTE** (*key*). Then:

> Eingabe ueber DATAs oder direkt am Bildschirm (d/b) [Ein Beispiel ist eingegeben]?

(*Input from DATA lines or directly on the screen? [An example is already entered]*)

- `b` then ENTER: draw the points on screen. It must be a **small b**.
- anything else, such as `d`: take the points from the DATA lines. A capital `B` lands here too.

To skip the instructions, delete line 65 (`65 GOTO 890`), as the program itself suggests.

## Drawing the outline on screen
Two yellow axes cross at the origin, the middle of the screen. The **vertical axis is the axis of rotation**. The cursor is a single small red dot; its x and y show at top left.

| Key | Does |
|---|---|
| cursor keys | move 2 units (one screen pixel) |
| SPACE | set a point here; a line joins it to the previous one |
| ENTER | finish and go on to the angles |

- The screen is 640 × 400 units: x from -320 to 318, y from -200 to 198.
- The first point draws nothing; you see the outline from the second point on.
- **The dot erases whatever it passes over**, leaving holes in the axes and in your lines. The points are not affected.
- There is no undo, no delete and no way back to the editor without starting again.
- The joystick is not read. From the listing: the readout does not clear old digits, so a shorter number can leave a stray character.

## The three angles
> 1.Winkel :?   2. :?   3. :?

(*1st angle, 2nd, 3rd*), in **degrees**, each followed by ENTER. The program's own help:

| Prompt | German help | Meaning |
|---|---|---|
| 1 | Drehwinkel um die X-Achse | about the X axis: tips the figure towards or away from you; 90 looks along its own axis |
| 2 | Dehwinkel um die Z-Achse (sic) | about the Z axis: turns the picture anticlockwise on the screen |
| 3 | Drehwinkel um die Y-Achse | about the figure's own axis |

From the listing: they are applied in the order 3, 2, 1, and the view is parallel (no perspective). Negative values work as usual.

Good ones to try (the program's list): `0,0,0` (side view), `0,90,0`, `90,0,0` (along the axis), `10,0,0`, `10,0,45`, `90,80,45`.

The yellow lines are the outline and its five turned copies; the **red** lines join matching points into hexagons. A point on the axis (x = 0) gives no ring. **Drawing is slow**: about 25 seconds for an outline of nine points. The prompt for the 1st angle comes back over the finished picture, and typing clears nothing until all three angles are in; then the screen is cleared and the figure drawn anew. Do not type ahead unless you mean to: keys are kept and answer the next prompts. A word instead of a number gives `?Redo from start`.

## Your own figure from DATA lines
Lines 840 and 850 hold the example:

    840 DATA 1,100,100,2,100,20,3,26,20,4,26,-52,5,80,-52,6,80,-72
    850 DATA -9999,0,0

Each point is **three** values: a number (any value except -9999; it is ignored), X, Y. The list must end with `-9999,0,0` or BASIC stops with `DATA exhausted in 130`. Points are joined in order. X is the radius, Y the height. Unlike the screen editor, DATA takes odd and fractional values. Replace line 840 (more DATA lines may follow as 841, 842 …), then `run`.

Example, a goblet:

    840 DATA 1,0,-80,2,40,-80,3,40,-72,4,12,-64,5,8,0,6,48,60,7,44,64,8,0,20
    850 DATA -9999,0,0

## Stopping
**ESC twice.** At an angle prompt the first ESC prints `*Break*` and the second gives `Break in 360` and `Ready`. During drawing the first ESC pauses.

## Saving and loading
**The program has no save or load command.** Points drawn on screen are lost when you run it again. Use BASIC:

1. Stop with ESC ESC. **Before changing any line** (that wipes the variables), list the points and write them down:

       mode 1:for t=1 to s:print x(t);y(t):next

2. Keep only your DATA lines and save them as a small text file:

       new
       840 data 1,0,-80,2,40,-80 ...
       850 data -9999,0,0
       save"goblet",a

   (`delete -830` and `delete 860-` do the same if the program with your lines is in memory.) The `,a` makes a plain text file, with no extension in the catalogue.
3. Later, load the program and pour the figure into it:

       load"3d-dreh
       merge"goblet
       run

   `merge` replaces lines 840 and 850. If an earlier figure used more lines (841 …), load the program afresh first.

A plain `save"name"` also works and gives a tokenised `.BAS` file. There is no export to any drawing format; a picture of the screen is the only output.

## Changing the program
| Change | Effect | Source |
|---|---|---|
| line 270 `st=60` | angle between copies: `st=90` four, `st=30` twelve. Use a divisor of 360 | program's help |
| `REM` on line 600 (`600 rem`) | no red rings | help, tried |
| `REM` on line 280 | no turning: draws your chain once | help |
| delete line 65 | no instructions | help |

### A free 3D chain (not only turned figures)
The help says that with line 280 as REM "any figure can be processed", but the program reads no Z value, so that alone gives a flat chain. These changes add one:

    130 read c,x,y,q:if c=-9999 then 150
    140 i=i+1:x(i)=x:y(i)=y:z(i)=q:goto 130
    280 rem

Then each point has four values (number, X, Y, Z) and the end marker is `-9999,0,0,0`. Tried with a little pyramid. This is our addition, not the author's.

## Limits and traps
- Arrays hold 1000 entries, and every copy counts: at most 142 points with `st=60`, fewer with smaller steps; beyond that BASIC stops with `Subscript out of range`.
- Nothing is scaled or centred. What leaves the screen is cut off.
- Function keys, set by line 60: **f0** (number pad 0) lists the program in mode 2, **f1** types `edit `.
- The program's help spells *letzte* as "lezte" in "Die lezte DATA-Zeile muss -9999,0,0 enthalten" (*the last DATA line must contain -9999,0,0*).

## The instruction pages in short
Only one half of a figure is needed; it is turned round the Y axis. Input by DATA or on screen, origin in the screen centre. On screen: cursor keys move a small dot, "SPACE-TASTE" stores a point, "ENTER-TASTE" ends. Then "Das Pg erwartet die Eingabe 3er Winkel" (*the program expects three angles*).
