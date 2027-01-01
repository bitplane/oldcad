# Using Varkon 1.15 (Linux, 1997)

[![Pantry shelves with their jars](pictures/varkon.png)](https://youtu.be/lFJQtL3tFXE)

Varkon is a parametric CAD program from Microform AB in Örebro, Sweden. Its drawings are small programs. You can draw from the menus as in any other CAD program, and Varkon writes the program while you do it. Then you change one number, press Run, and the whole drawing follows.

These notes are from using version 1.15B for Linux, from 1997. Things that were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing pantry shelves that change with the jars](https://youtu.be/lFJQtL3tFXE) in it.

## Getting it

It's `VARKON.gz` in `11000.zip` on [item 12772 at DiscMaster](https://discmaster.textfiles.com/browse/12772/), a cover disc of the German magazine CHIP. Its folder there is `AOLDLs/CHIP [Top-Software  Aktuell]`. Its README calls it a restricted version for evaluation, free to use and copy for that. We never found out what's restricted: saving, DXF, plotting, surfaces and shading all worked.

Later versions are free software, on [SourceForge](https://sourceforge.net/projects/varkon/). Their manuals explain this one too.

## Starting it

It's a 32-bit program from the days of libc5, so a Linux of today needs the C and X libraries from a Debian of 1998 beside it. The old start script in `com/english` sets where everything is. Its variables end in the name of an INI file and the start of the program:

```
xvarkon PROJECT JOB -i$VARKON_INI/linux
```

If the job is new, add `-GEOMETRY` for a job in space or `-DRAWING` for a flat sheet, and `-LOCAL`. A job's name can have 10 characters at most. Longer ones give `Invalid jobname`. A project is a folder with `job`, `lib`, `mbs` and a few more in it. **Shading needs a display with 256 colours.** With millions of them, Shade does nothing.

Varkon opens a small menu and a drawing window with buttons down its left side.

| Button | Does |
|---|---|
| ZOOM, Auto, Scale, Pan, Prev | the view. Auto fits everything |
| View | one of the stored views. Graphics, view, create, 8 views makes xy, back, right, left, up, down, iso and 115 |
| Levels | show or hide levels |
| Persp | perspective, with a distance |
| Delete, Edit P | delete a shape, change the numbers of a part *(Edit P not tried)* |
| Run | runs the drawing's program again |
| MBS | opens the program in an editor, vi |
| Hide, Shade | a picture without hidden lines, or shaded |

Commands keep asking for the next shape. A right click ends that, and then Tab goes back to the main menu. Input boxes want an answer, or Reject. Text needs quotes: `"Gate"`.

## The first drawing

A tray, 60 high, in a flat job.

1. Variation, active module, parameters, create. Name `w`, prompt `Width of the tray`, float, value 240.
2. Create, line, 2 positions. For each position choose absolute and type it. **Any box for a number takes a formula.** The bottom goes from 0, 0 to `w`, 0. One side goes from 0, 0 to -15, 60, the other from `w`, 0 to `w+15`, 60. The top joins them.
3. Right click, then Auto.
4. Create, dimension, linear, horizontal. For the first point choose **end** and click the bottom line near its left end. Do the same at the right, then choose cursor and click below for the text.
5. Variation, active module, parameters, edit. Name `w`, value 330. Press Run.

The tray gets wider and the dimension says 330. It follows because "end" ties it to the line. A dimension between typed positions would have stayed at 240.

## Positions

| Choice | Gives |
|---|---|
| absolute | the numbers that you type, or formulas |
| relative | from another position *(not tried)* |
| cursor | where you click. Flat jobs only |
| mbs | anything you can write in the language, such as `on(#1,0.5)` |
| end, on, centre, intersect | a point of a shape that's there already. The new shape follows it |
| ref | a point used before *(not tried)* |

Use the last ones as much as you can. They're what makes a drawing follow.

## What it can draw

- Points, lines, arcs, roundings, tangents, splines, conics, offset and joined curves.
- Text in slanting or upright letters, hatches with holes, and dimensions: length, diameter, radius, angle. The letters have Å, Ä and Ö, but no é or ü: those are left blank.
- Surfaces: ruled, cylinder, turned, swept, conic, through points, offset. A surface can be cut along its u and v, but not by a curve.
- Coordinate systems. Make one active, and positions count from there.
- Flat faces, which Hide and Shade need as well as surfaces.
- Parts from the project's library, with their own numbers. Parts can have parts in them.

There are 2000 levels and 11 pen colours. Pen 0 is the background's colour.

There are no solids. To cut a hole in a block, you draw what's left.

## The program behind it

Press MBS and this is what's there after the example:

```
LOCAL DRAWING MODULE tray(
FLOAT w:=330.0 > "Width of the tray");
BEGINMODULE
  lin_free(#1,vec(0,0),vec(w,0));
  lin_free(#2,vec(0,0),vec(-15,60));
  lin_free(#3,vec(w,0),vec(w+15,60));
  lin_free(#4,vec(-15,60),vec(w+15,60));
  ldim(#5,startp(#1),endp(#1),vec(118,-24),0);
ENDMODULE
```

`#1` is the number of a shape, and other lines use it. For drain holes every 40, add `INT i; INT n;` above `BEGINMODULE` and this above `ENDMODULE`:

```
  n:=trunc(w/40)-1;
  for i:=0 to n do
    arc_1pos(#20,vec(w/2+(i-n/2)*40,10),4);
  endfor;
```

Save with `:wq`. Varkon compiles it and runs it at once. At 330 there are 8 holes, at 210 there are 5.

- Every statement ends in a semicolon.
- In space, use `vec(x,y,z)`.
- Attributes come last, after a colon: `lin_free(#1,vec(0,0),vec(90,0):PEN=2,LFONT=1)`.
- If something can't be drawn, the run stops there. A window named Listing says which shape it was and why. What came before stays.
- An ellipse is a conic curve of four pieces. This one has its centre at 50, 50 and half axes of 40 and 20. Each position is followed by a point on the tangent there: `cur_conic(#1,"PROJ",vec(90,50),vec(90,70),0.41421356,vec(50,70),vec(10,70),0.41421356,vec(10,50),vec(10,30),0.41421356,vec(50,30),vec(90,30),0.41421356,vec(90,50),vec(90,70));`

**Comments are lost** as soon as Varkon has the text. Keep a copy of a program that you've explained.

Other things to know when writing:

- The attributes for a dimension's text height and arrow length are `DTSIZ` and `DASIZ`. The number of decimals is `DNDIG`.
- An arc goes counterclockwise from its first angle to its second: `arc_1pos(#1,vec(50,50),20,120,30)` is three quarters of a circle.
- `arc_3pos` only uses the x and y of its three positions. For a tilted arc, make a coordinate system and draw in it, between `mode_local(#1);` and `mode_basic();`.
- `tform_move`, `tform_rotl` and `tform_mirr` make a movement, and `tcopy(#5,#1,#4);` makes a copy of shape #1 moved by #4. `tform_rotl` is only allowed in a job in space.

## Parts

A part is a module saved in the project's `lib` folder. In a program it looks like this, with four numbers for the part and `#1` for the coordinate system it goes in:

```
  csys_1p(#1,"HERE",vec(30,10,0),0,0,20);
  part(#2,post(100,20,"Oak",2),#1);
```

A `LOCAL` part must have a coordinate system.

**In a loop, `#5` always means the shape from the first pass.** `#5.2` is the second, but you can't write a variable there. So a coordinate system made in the loop won't place each part. Give the part a vector for its place instead, and add it to all of its positions.

In the menus it's create, part, add, which should ask for the same things by their prompts *(not tried)*.

## Files

| File | Holds |
|---|---|
| `.JOB` | views, levels and settings |
| `.MBO` | the program |
| `.RES` | the shapes |
| `.RIT` | the shapes of a job in drafting mode |

Keep the first three together.

A plot file is under create, part, plotfile, write. It asks what part of the drawing, where its zero shall be and for a name.

DXF is under create, part, dxf. The 2D export keeps lines, circles, arcs and text. Dimensions and hatches become strokes. The 3D export writes flat faces and nothing else, and doesn't tell you. An imported DXF is a part that's read again on each run, so leave the file where it is.

Start with `-r` for **drafting mode**. It has no program. It keeps its own drawing, in `.RIT`, so a job can have both, and neither sees the other. Its menu has create, edit, delete and so on, and shapes are drawn as in a normal job.

Under edit are move, mirror, rotate and copy. Each first asks for the shapes: click them, then right click.

| Command | Then asks for |
|---|---|
| move | a base position and a new one |
| rotate | the centre, and an angle |
| copy | a base position, a new one, the number of copies, and "Maintain original levels ? (y/n)" |
| mirror | two positions on the mirror line, and the same question about levels |

Mirror keeps the original. What copy and mirror make is put in a part, named COPY or MIRROR. To delete, press the Delete button in the drawing window, pick, right click and say y. Edit, trim and drag are *(not tried)*.

## Traps

- **Exit with "don't save" throws `.RES` away.** The next start asks to run the program again. Say yes.
- Ending Varkon from outside while a job is open leaves an empty `.RES`, and once an empty `.MBO` too. That one's the drawing itself. Keep copies.
- Changing the current pen or another attribute writes a line into the program, at the end. Shapes drawn later get it.
- Delete won't take a shape that others use. It offers to hide it instead.
- A dimension's text stays where you clicked when the drawing gets wider.
- In perspective, straight lines are right and circles aren't. A distance set in a second window isn't saved.
- The list of level names can show the same name twice. The file is right.
- A missing coordinate system only shows when you press Run, not when the program is compiled.
- Close the Listing windows. The buttons under them don't work until you do.
- Curves are shown in a few straight steps. The shapes themselves are exact.
- Auto doesn't always take in all of a dimension or a slanted text, which can end up partly outside the window.

## What it's good at

Anything that comes in sizes: a shelf for another wall, the same bracket for another pipe, a row of holes that has to come out even. For a single sketch the menus are slow, about 15 seconds for a line between two typed positions.
