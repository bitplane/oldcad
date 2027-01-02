# Using X-CAD Professional 1.0 (Amiga, 1989)

X-CAD Professional is a drafting program for the Amiga. You draw in real units on a sheet, by
typing commands or by clicking the command words. Beside plain geometry it has dimensions,
symbols, layers, views with their own scale, attributes and netlists for schematics, and DXF
and plotter output. It was also sold as part of **X-CAD 3000**, which adds a separate 3D
modeller. The 2D program's title line reads "X-CAD Professional Release 1.0 Copyright (C)
1989 CAD Vision International." The 3D program calls itself "X-CAD3000 (3D Modeller) (c)
Copyright 1992 Digital Multimedia", and the files of the X-CAD 3000 disks are dated 1991 and
1992.

## The dongle

The program was sold with a hardware key for **mouse port 2**. Saving, DXF and plotting ask
for it with a box, "Please place dongle in / mouse port 2." The 3D program refuses to save
with "NO DONGLE, Can't do this without one !". Everything else (drawing, dimensions, editing,
opening drawings, making and placing symbols) works without it.

| Asks for the dongle | Box or message |
|---|---|
| `save drawing` | "Please place dongle in / mouse port 2." |
| `output dxf`, `input dxf` | the same box |
| `plot hpgl`, `plot hardcopy`, `plot iff`, `plot raster` | the same box |
| `plot epson` | no box, but "Cannot open XCTEMP:rastc due to error 205.", because `plot raster` makes that file |
| 3D: SAVE DRAWING | "NO DONGLE, Can't do this without one !" |

So without a dongle, **work is lost when you leave**, except what you put into symbol files
(`define symbol`, which doesn't ask).

## What's on the disks

| Disk | Volume | Holds |
|---|---|---|
| 1 | `XCAD3000` | the 2D program (`XCAD.ntsc`), its modules, a `README`, the installer |
| 2 | `XCAD3000-2` | more modules, fonts (`xfonts/`), data files (`xcdata/`) |
| 3 | `XCAD3000-3` | the 3D program (`xcad3d`), its menus, a PAL version of the 2D program |
| 4 | `XCAD3000-4` | modules of the 3D program |
| 5 | `XCAD3000-5` | the help files, `XCdoc/` |
| 6 | | utilities (plot file converters, menu and tablet compilers) and maths co-processor libraries |
| 7 | | demonstration drawings |

The disks of this set are for **NTSC** machines. Disk 3 has a drawer `PAL_users_only` with an
icon `Click_to_copy` that puts the PAL version onto a working copy.

## Starting it

The program runs on an Amiga 1200 with Kickstart 3.1 and 8 MB of fast memory. Use copies of
the disks.

- From Workbench, open disk 1 and double-click **2D_3000.NTSC**.
- From a Shell, these assigns are needed, as the disk's `s/startup-sequence` makes them:

```
assign MENUS:    XCAD3000:menus
assign DRAWINGS: XCAD3000:drawings
assign SYMBOLS:  XCAD3000:symbols
assign LOVLY:    XCAD3000:lovly
assign MODS:     XCAD3000:mods
assign POVLY:    XCAD3000-2:povly
assign XFONTS:   XCAD3000-2:xfonts
assign XCDATA:   XCAD3000-2:xcdata
assign XCTEMP:   RAM:
assign XCDOC:    XCAD3000-5:xcdoc
stack 20000
cd XCAD3000:
XCAD.NTSC
```

The disk's `README` says where everything goes on a hard disk. With a floppy system, keep the
disks in their drives: commands are loaded from disk when you first use them, so the first use
of a command takes a moment.

`S:xcad-startup` is a list of commands that is run at the start. As supplied it turns the grid
on, places the two windows and sets `Select Environment AutoReturn On`.

## The screen

- **Drawing window**: the sheet, its border a dashed green line. A new session starts with a
  sheet of **22 by 17 inches**.
- **Command window**: at the bottom, where you type at the `#` prompt and where answers are
  printed. It shows two lines and **covers part of the sheet**: on the 22 by 17 sheet,
  everything below about 3 inches is behind it or hard to see. A click at its bottom right
  corner, by the CAD:Vision logo, sends it behind the drawing. A click on the red bar at the
  right edge brings it back.
- **Status window**: the drawing's name ("No drawing active." for a new one), layer (0 at the
  start), depth (3), viewport (SHEET) with its height, width and units, free memory, and the
  cursor's coordinates. Error messages appear here.
- **Panels**: **Verbs**, then **Nouns**, then **Available Modifiers**. Clicking a word types
  it. A modifier that takes one of a few values shows them in a "One of ..." panel. The panel
  also has **Return**, **Action** (the same as `:`), **Space**, **Quit** and **Help** buttons.
  It sits over the top of the sheet: above about 14 inches on the 22 by 17 sheet you don't see
  what you draw until you zoom or scroll.

`select environment automenus all off` removes the panels and `... all on` brings them back.
The right mouse button opens no menus in the 2D program; in the 3D program it is how you work.

## How a command works

```
VERB NOUN modifiers : points or objects   Return
```

For example, `draw circle radius 2 :x 10 12 ` and Return draws a circle.

- Words complete themselves: type the start of a word and press the space bar. The shortest
  accepted form is enough.
- **A letter that fits no word is dropped**, so a wrong word can turn into another one.
  Watch what appears: typing `pull window command` gives `PLot Iff`.
- A space ends a number. Keep the space after the last number of a point.
- `:` ends the modifiers and starts the points or picks. The **Action** button is `:`.
- **Values from a list are typed in CAPITALS**: `draw dimension type VERTICAL :`. In small
  letters the answer is "Value not in list".
- While you give points, `x` is printed when a point or object is taken and `\` when nothing
  was found there or the point is off the sheet.
- **Return** finishes. In most commands `:` starts the next chain or the next step.
- **Ctrl+Q** leaves a command (the Quit button shows `^Q`).
- `?`, or the **Help** button, says what the command line will take at that moment: at the
  empty prompt the list of verbs, later such things as "Valid characters are uppercase
  alphabetic".
- The help files describe a `help manual` command that opens a section of the reference manual
  in a window; click the bar on its right to page on. Typed at the prompt, though, only the
  `H` is taken. The files are plain text in `XCDOC:`, one per command, and can be
  read in any text viewer.

## Points

At the `Loc` prompt, click in the drawing or type a position word, a space and any numbers.
Lengths are in the units of the sheet or view. X runs to the right and Y up, from the bottom
left corner.

| Word | Meaning | Example |
|---|---|---|
| `x 10 12 ` | that place: X, then Y | |
| `ix 3 0 ` | distance across and up from the last point | `x 2 4 ix 3 0 ` ends at 5,4 |
| `iy 2 ` | distance up from the last point | |
| `end ` | the end of a line near the point | |
| `mid ` | the middle of a line | |
| `org ` | the centre of a circle or arc: give a point on it | |
| `intof ` | where two objects cross: give one (`.` appears), then the other | |
| `near ` | the nearest point on an object; give a point very close to it | |
| `generate ` | all the ends and corners of the object | `measure distance:generate ` on a string gives its length |
| `chain ` | the corners of a run of joined objects | `draw polygon:chain ` fills a string |
| `loc ` | back to free points | |
| `lorg ` + point | set a local origin | then `ix` on the first point counts from it |
| `ia 90 ` | the last point turned 90 degrees about the local origin | 12,10 about 10,10 gives 10,12 |
| `ref ` + point | the point that the next `ix` is measured from | `ref x 12 5 ix 1 1 ` gives 13,6 |
| `xlock `, `ylock ` + point | later clicks take that X, or that Y | |
| `nolock ` | end the locks | |
| `gridon `, `gridoff ` | snapping for clicks, see Grid | |

**A position word stays in force**: after `end `, a later point in empty space gets `\`. Type
`loc ` to go back to free points. Locks don't change typed coordinates; their green marks stay
on the screen until it is redrawn. Typed points never snap to the grid; clicks do while a grid
is shown.

## Picking objects

At the `Ent` prompt, click on an object, or type a point that lies on it (`x 4 12 `). The
point must be on the line itself: a point inside a filled polygon finds nothing (`\`).
`window x 1 7 x 20 16 ` picks what lies inside a box.

While picking, an "IDENTS ents" panel shows the other words: `window`, `inside`, `outside`,
`cross`, `chain`, `family`, `viewport`, `include`, `exclude`, `ent`, `hilite`, `nohilite`,
`x`, `y`, and `display`, `units`, `entity`, `trap`.

## A first drawing, from empty sheet to dimensions

Start the program, which gives an empty 22 by 17 inch sheet. Type each line exactly, with its spaces, including the one after the last
number, and press Return where it says. The result is a 10 by 5 inch plate with two holes.

1. `draw line rectangle:x 4 6 x 14 11 ` Return. The outline, as four lines.
2. `draw circle radius 1 :x 7 8.5 ` Return. The first hole.
3. `draw circle diameter 1 :x 11 8.5 ` Return. The second hole.
4. `draw fillet radius 0.5 :x 5 11 x 4 10 ` Return. A rounded top left corner: pick the top
   side, then the left side.
5. `draw text text "PLATE" parameters height 0.5 :x 4 12 ` Return.
6. `draw dimension type HORIZONTAL :x 4 6 x 14 6 x 9 5 ` Return. The two ends, then where the
   dimension line goes. It reads 10".
7. `draw dimension type VERTICAL :x 14 6 x 14 11 x 15.5 8.5 ` Return. It reads 5".
8. `draw dimension type RADIAL :x 7 9.5 x 8.5 10.3 ` Return. A point on the first circle, then
   the place of the figure: R1".
9. With the dongle, `save drawing name drawings:plate` Return. Without it, the drawing can't
   be kept.
10. `exit xcad` Return. A box warns "The current drawing will not be saved." **OK** leaves.

## Commands

The verbs and nouns are the ones the panels show. Most drawing commands also take
`layer N` and `depth N` (put this object on that layer or depth), the line styles `hardfont`
and `softfont` (see Line styles) and `attribute` (see Attributes).

## DRAW

| Command | Syntax | Then give |
|---|---|---|
| Line | `draw line:` | points; each pair of neighbours becomes a separate line; `:` starts a new run; Return |
| Rectangle, four separate lines | `draw line rectangle:` | two corners |
| Joined line, one object | `draw string:` | points, Return |
| Circle | `draw circle radius 2 :` or `draw circle diameter 4 :` | a centre for each circle |
| Circle through three points | `draw circle:` | three points |
| Arc through three points | `draw arc:` | start, a point on it, end |
| Ellipse | `draw ellipse majordiam 3 minordiam 1 :` | centre |
| Smooth curve | `draw spline:` | points it passes through, Return |
| Solid polygon | `draw polygon:` | corners; Return closes the outline; **a second Return** ends the command |
| Hatching | `draw xhatch distance 0.2 angle 45 :` | corners of the outline, Return, Return. Give `distance`; without it nothing showed |
| Fillet | `draw fillet radius 0.5 :` | a point on each of two lines |
| Construction point | `draw cpoint:` | places; each gets a small `+` |
| Text node | `draw tnode:` | places; each gets a small triangle |
| Terminal | `draw terminal:` | places; each gets a circle with a dot |
| Netline | `draw netline label "N1" :` | start, end (see Netlists) |
| Text | `draw text text "TEXT 1" :` | places |
| Text file | `draw textfile name RAM:note.txt :` | the place of the first line |
| Label with arrow | `draw label text "NOTE" :` | the arrow's tip, the place of the text, Return |
| Arrowhead | `draw arrow:` | two points; a head appears at the second |
| Dimension | `draw dimension type LINEAR :` | see Dimensions |
| Symbol | `draw symbol name symbols:peg :` | places (see Symbols) |
| Box, component | `draw box:`, `draw component name ... :` | see below |

`draw box:` does nothing: it answers "Failed to load overlay: drawbox, error 1" or just
returns to the prompt. The help has nothing on BOX or COMPONENT. COMPONENT takes `name`, `nodir`, `parameters`, `label` and `attribute`, the
words of `draw symbol`.

In a POLYGON or XHATCH, everything typed before the second Return is taken as part of the
command.

### Construction options

| Command | Options |
|---|---|
| `draw line` | `length N` fixes the length (negative: the other way). `horizontal` and `vertical`: start, then a point that sets the end. `perpendicular`: pick an object, then start and end. `angle N`: pick a line, then start and end. `tangential`: pick two circles or arcs (or one and give a point). `parallel [N]`: pick a line, then the side, the start and the end |
| `draw string` | `rectangle` (two corners). `parallel [N]`: pick a string or polygon, then the side |
| `draw circle` | `radius` or `diameter` without a number: two points per circle (centre and radius point; or the two ends of a diameter). `tangential`: with `radius N`, pick two objects. `parallel [N]`: pick a circle or arc, then the side |
| `draw arc` | `radius`, `startang`, `endang`, each with or without a value. With `radius 2` give centre, start angle point, end angle point. With no value for one, give a point for it. Arcs run anticlockwise. `parallel [N]`: pick an arc, then the side |
| `draw ellipse` | `majordiam`, `minordiam`, `rotate`, with or without a value (without: one more point each, in that order); `startang N`, `endang N` for part of an ellipse. The major diameter must be the larger |
| `draw spline` | `closed` joins the end to the start |
| `draw polygon`, `draw xhatch` | a `:` after the outline starts a **hole**: up to 63 holes. Return ends the last. `polygon rectangle`: two corners per outline. `polygon parallel [N]`: pick a polygon, then the side |
| `draw fillet` | `notrim` leaves the two objects as they are. Pick the two in anticlockwise order. Works between cpoints, lines, arcs, strings and polygons |
| `draw arrow` | `arrowhead CLOSED`, `FILLED` or `OPEN`, then `length N`, `ratio R`. `extension`: more points make a tail. `on`: pick lines; a head goes on the nearest end |
| `draw label` | `arrowhead`, `length`, `ratio`; `position HORIZONTAL` or `ALIGN`; `bubble`, with `diameter N`, circles the text; several strings after `text` label several arrows in turn; `unlink` keeps the parts apart |

The three hatching and fill outlines can be taken from existing objects with the pick words
`chain`, `generate`, `end`, `mid`, `org` and `near`.

### Polygon fills

| Word | Fill |
|---|---|
| (none) | solid, in the layer's colour |
| `colourfill N` | colour 0 to 7; add `halftone`, `outline` |
| `patternfill NAME` | a pattern (see Pattern fills); add `colour N`, `background`, `outline`, `transparent`, `mask` |
| `halftone` | every second pixel of a solid fill left open |
| `shadow` | a mask that blanks every second pixel of what is under it |

## Text

`draw text text "HELLO" :` then one or more places. Quotes are needed only if the text holds a
space, `:` or another character with a meaning on the command line. Several strings, placed
one after another: `text ""one"two"three""`.

Other words of `draw text`: `rectangle` (two corners; the text is sized to fill them),
`increment ASCENDING` or `DESCENDING` (pin18, pin19, pin20 ...), `tnode` (pick text nodes
instead of giving places; the text takes the node's settings and moves with it).

Text settings go after `parameters`:

| Word | Value | As supplied |
|---|---|---|
| `height`, `width` | size | height 6 mm, width in proportion |
| `angle`, `slant` | degrees | 0, 0 |
| `align` | pick a line; the text takes its angle | |
| `spacing` | `PROPORTIONAL`, `UNIFORM` | proportional |
| `charspacing` | part of the width | 0.3 |
| `linespacing` | part of the height | 1.5 |
| `justify` | `LEFT`, `CENTRE`, `RIGHT` | left |
| `font` | a text font name: `STANDARD` and `TEMPO` drew, `HELV` and `TIMES` drew nothing | STANDARD |
| `boxed` | a box round the text | off |
| `filled`, `nofill` | fill, with `colourfill N` or `patternfill NAME`; STANDARD can't be filled | off |
| `hardfont style N thickness N` | line style of the strokes | solid |

- `select text parameters height 0.5` sets the defaults of the active view;
  `select text entity:` copies them from a text you pick.
- `list text viewport SHEET` (or `all`) shows them.

The text fonts in `XFONTS:` are `FINELINE`, `HELV`, `STANDARD`, `TEMPO`, `gts` and `times`.

### Making a text font

`define text font NAME character A :` adds one character to a font (`hexchar` takes a
character by its hexadecimal code). Give a tile (bottom left and top right corner for a new
font), `:`, a window round the character's objects, `:`, then the objects, one `:` between the
strokes that don't join, and Return. Only lines, strings, arcs and ellipses can make up a
character. A font in use is cached: changes show the next time the program starts.

## Dimensions

`draw dimension type T :` then the points. T is typed in capitals, with a space after it.

| Type | Give |
|---|---|
| `HORIZONTAL` (the default), `VERTICAL`, `LINEAR` | the two ends of what is measured, then the place of the dimension line. A fourth point places the figure |
| `POINT` | the point, then two points for the leader. Prints its coordinates, such as "X 11.000 / Y 8.000" |
| `ANGULAR` | the corner, a point on each leg in anticlockwise order, and a fourth point for the radius of the arc. With three you get "Too few locations entered." |
| `RADIAL`, `DIAMETRIC` | a point on the circle or arc, then the place of the figure |

Figures in inches carry a `"` mark (at small sizes it looks like `'`). **Once another viewport
is defined**, the command first asks for the "Dimension viewport": pick the view whose scale the
figures should use, or type `:` again for the sheet, as in
`draw dimension type HORIZONTAL ::x 3 5 x 7 5 x 5 4 `.

The settings follow `dparameters` (this dimension only), `select dimension parameters`
(the default from now on), or `change dimension` with a pick (a dimension already drawn), as in
`change dimension text precision 1 arrowhead FILLED :x 5 4 `.

| Word | Value | As supplied |
|---|---|---|
| `suppresslead` | `FIRST`, `SECOND`, `BOTH`, `NONE` | none |
| `leadgap`, `leadext` | gap from the object, extension past the line | 2 mm, 4 mm |
| `arrowhead` | `CLOSED`, `FILLED`, `OPEN`, `DASH`, `NONE`; `length N`, `ratio R` | closed, 5 mm, 2.5 |
| `scale` | factor applied to the values | 1 |
| `units` | `MM CM M KM IN FT ML DEFAULT` | the view's |
| `text position` | `HORIZONTAL`, `ALIGN`, `MANUAL`; `break` breaks the line for the figure | align |
| `text dtext`, `prefix`, `suffix`, `noprefix`, `nosuffix` | replace or extend the figure | none |
| `text precision`, `trailzero` | decimals; zeros on or off | 3, on |
| `text tolerance` | `T+`, `T-`, `T+T-` or the single plus-and-minus form, with `value` | none |
| `text format` | `DECIMAL` or `IMPERIAL` with `fractions 16`, `fixed` | feet and inches |

Also: `tparameters` takes the text words; `align` picks an existing dimension to line up with;
`explode` draws loose lines and text (`unlink` keeps them ungrouped). `select dimension
entity:` copies the settings of a dimension you pick. `list dimension all` prints them.
`explode dimension:` takes one apart later.

## Editing

Pick, then `:` where a second step follows. Points in TRIM, BREAK and STRETCH ENTITY are
different: **the prompt moves on by itself** after the pick, and a `:` typed there gives
"Invalid character".

| To | Command and prompts |
|---|---|
| Delete | `delete entity:` pick, Return |
| Undo the last change | `undo last` (a box asks to confirm; it can't be redone) |
| Move | `move entity:` pick `:` from, to |
| Copy | `move entity copy:` pick `:` from, to, more places |
| Turn | `rotate entity angle 45 :` pick `:` centre |
| Scale | `scale entity scale 2 :` pick `:` origin |
| Mirror | `mirror entity copy:` pick `:` two points on the mirror line. Without `copy` the object itself is mirrored |
| Stretch one end | `stretch entity:` pick near the end, then from, to |
| Stretch a region | `stretch window:` two corners, then from, to |
| Trim or lengthen | `trim entity:` pick near the end that moves, then the point |
| Split in two | `break entity:` pick, then the point |

Options:

- `move`, `rotate`, `mirror` with `copy`: `activelayer`, `activedepth` put the copies on the
  active layer or depth.
- `rotate entity copy angle 30 ntimes 3 :` makes three copies. Without `angle`, give the
  centre and two points that set the angle. `notextrot` keeps text level.
- `scale entity`: `copy`, `notextscale`, `nodimscale`. `mirror entity`: `notextmirror`.
- `trim entity intersection:` trims two objects to where they cross. `trim entity against:`
  pick the cutter, then the others. `trim entity length 5 :` gives lines that length.
- `break entity intersection:` and `against:` work the same way.
- `delete entity unlink:` deletes only what you pick. Without it, linked children and equal
  members go too.
- `undo last` reverses changes and deletions, not drawing. Saving, `define sheet` and
  `delete viewport` empty its buffer (64 KB; `select environment undo buffersize N`).
- `exclude entity:` locks objects: they are highlighted and no command can pick them.
  `include entity` releases them all.

### Changing what's there

Each takes modifiers, then `:`, picks and Return. The first command of a kind loads from disk:
wait for it.

| Command | What it changes |
|---|---|
| `change layer layer N` (or `name NAME`) | the layer |
| `change depth depth N` | the depth, 0 to 7 |
| `change font hardfont style N thickness N` or `softfont ...` | line style of anything but polygons, dimensions and symbols. `change font hardfont` alone gives a plain line |
| `change arc radius N startang N endang N` | arcs and circles |
| `change ellipse majordiam N minordiam N startang N endang N rotate N` | ellipses |
| `change string` | pick the string, then points of the new section, first and last on the old string |
| `change polygon font ...` | the fill (`null` for solid) |
| `change polygon add`, `subtract`, `edit` (the same for `xhatch`) | add a hole, remove one, or redraw part of a boundary |
| `change text edit` | a box for each text: **OK**, **CANCEL** (skip), **QUIT**. Ctrl+R types a line break |
| `change text parameters ...` | size and look of texts and dimension figures |
| `change tnode ...` | the text settings of text nodes |
| `change dimension ...` | dimension settings |
| `change symbol parameters scale N angle N` ... | `mirrorx`, `mirrory`, `nomirror`, `unitsconvert`, `textrotate`, `textscale`, `textmirror` |
| `change symbol name from name A to B :` (also `from directory`, `to directory`) | swap symbols for others; ending with Return instead of `:` does the whole drawing |

`change netline`, `change network` and `change terminal` are in the panels; the help has
nothing on them. `change attribute` answers "Failed to load overlay: chgatt, error 1" on these
disks: remove the attribute and add the new one instead.

### Linking objects

Linked objects are moved and deleted together.

- `link entity member EQUAL :` pick, Return: one group.
- `link entity member PARENT_CHILD :` pick the parents, `:`, the children, Return.
- `unlink entity family:` unlinks everything below; `unlink entity immediate PARENTS`,
  `EQUALS`, `CHILDREN` or `ALL`, one level.
- `verify family:` highlights the family of what you pick and prints how many; click the
  "CONTINUE?" box to go on.

Link and Unlink also list NETLINE, SYMBOL, TERMINAL, TEXT and TNODE as nouns.

## Sheet

Set the sheet **before drawing**; it can't be changed once something is on it.

| Command | Sizes |
|---|---|
| `define sheet iso A4` (`A0` to `A4`) | millimetres: 297 x 210 up to 1189 x 841; `units MM`, `CM`, `M` |
| `define sheet bs B4` (`B1` to `B4`) | inches: 13.87 x 9.87 up to 39.5 x 27.75; `units IN`, `FT` |
| `define sheet ansi A` (`A` to `E`) | inches: 11 x 8.5 up to 44 x 34 |
| `define sheet custom width 500 height 300 units MM` | any; also `CM M KM IN FT ML` |

Add `vertical` for an upright sheet.

## Views with their own scale

The sheet is the paper. A viewport is a part of it with its own scale, units and origin, for
drawing things at their real size. There can be 31 besides the sheet.

| To | Command |
|---|---|
| Make one | `define viewport name PLAN units M scale 100 :` two corners, then the origin, Return |
| By size | `define viewport custom name PLAN width 20 height 10 origin 0,0 :` its bottom left corner |
| Draw in it | `select viewport viewport PLAN` (or `select viewport :` and click in it) |
| Back to the paper | `select viewport sheet` |
| Move it with its contents | `move viewport viewport PLAN :` from, to |
| Make its window smaller | `change viewport :` pick it, two corners. `change viewport full` restores it |
| Hide and show | `close viewport viewport PLAN`, `open viewport viewport PLAN` |
| Delete it **and what is in it** | `delete viewport viewport PLAN` |
| Borders on screen | `echo borders on`, `off` |
| See it | `list viewport all` |

A view shows as a dashed frame, and the status window gives its size in its own units: a 5 by
6 inch view in metres at scale 100 is 12.7 by 15.24 m.

`save viewport` and `restore viewport` are in the panels; the help has nothing on them.

## Layers and depths

There are 256 layers (0 to 255) and 8 depths (0 to 7). A new session draws on layer 0,
depth 3.

| To | Command |
|---|---|
| Draw on a layer | `select layer layer 2 ` (the status line shows it) |
| Name a layer | `define layer name PIPES active`; then `select layer name PIPES` |
| Colour a layer | `select laycolour colour 2 layer 1` (also `layername`, `layerlist`, `active`, `all`, `reset`) |
| Show some layers | `echo layer layer 0-2,5`, `echo layer excluding 1`, `echo layer colour 1,4`, `echo layer none`, `echo layer all` |
| Save a set of visible layers | `define layer name WALLS echoed`; `echo layer name WALLS` |
| See the state | `list layer used`, `list layer colour` |
| Depths | `select depth depth 5`, `echo depth depth 0-2,5`, `echo depth all`; `list depth` |

The active layer and depth are always shown.

## Line styles and pattern fills

- **Hardfont**: `hardfont style N` (0 to 15) and `thickness N` (1 to 5). `list hardfont`
  opens a window that shows the 16 styles: 0 solid, 1 to 3 dotted to short dashes, 4 long
  dashes, then chain lines and further dash and dot patterns.
- **Softfont**: a line with a width, or dashes of your own. Words: `width N` with `centre`
  (`extend`), `left` or `right`, `openended`, `thickness`, `filled` (`colour N`, `outline`),
  `patternfill NAME`; `spacing .5,.25` gives up to eight dash and space pairs.
  `define softfont name DASHED softfont spacing .5,.5` stores one; then
  `draw line softfont name DASHED :`. `type FIXED` keeps its real size in any view. The file is
  `XCDATA:softfonts`; `select softfont name FILE` or `default` changes it;
  `list softfont` lists it. The supplied file holds `DASH` (dashes of 2, spaces of 2) and `TEST`
  (width 0.5, filled). `draw line softfont width 0.5 filled :` draws a solid band.
- **Pattern fills**: `define patternfill name BRICK` opens a 16 by 16 grid with eight colour
  squares; click a colour, then the dots; the close gadget stores it. A pattern made only of
  colour 1 can be drawn in any colour. `list patternfill` shows them in a window:
  `WOOD`, `MARSH`, `WATER`, `AMIGA`, `BRICK`, `KEYS`, `CHESS`, `GRIDC`, `GRIDB`, `GRIDA`,
  `CROSS`, `PAVE`, `MASKD`, `MASKC`, `MASKB`, `MASKA`. Use one without the word `name`:
  `draw polygon patternfill BRICK outline :`. `delete patternfill name BRICK` removes one,
  `select patternfill name FILE` changes the file (`XCDATA:patternfill`).

## Symbols

A symbol is a set of objects stored in its own `.sym` file and placed as one object. This
works without the dongle.

**Make one**

1. `define symbol name ` opens a file requester on `symbols:`. Type the name in the lower
   field and click **OK**. To type the name on the command line instead, first give
   `select environment filereq off`, then `define symbol name symbols:peg `.
2. `:` then pick the objects, for example `window x 3 8 x 15 15 `.
3. `:` then the origin, the point you will place it by. Return.

The program adds `.sym`.

**Place it**

- `draw symbol name ` then choose the file; with `filereq off`, `draw symbol name symbols:peg `.
- `:` and the places, Return.
- `parameters scale 2 angle 45 ` before the `:` scales and turns it.

Other words of `draw symbol`: `mirrorx`, `mirrory`, `align` (pick a line to take the
angle from), `unitsconvert`, `textrotate`, `textscale`, `textmirror`, `abslayer` (the layers
the symbol was made on; otherwise its layers are added to the active one), `reldepth`,
`explode` (`unlink`), `label TEXT` (replaces `#LABEL` in the symbol's node texts), `nodir`.
A symbol keeps the line styles, solid fills, text and layers of its objects. Each placed symbol has a small circle with a cross at its origin: pick it there.

- `select symbol directory symbols:pipes` sets a default drawer, saved with the drawing;
  `nodir` cancels it, `list` shows it.
- `explode symbol:` pick, Return: breaks a placed symbol into its objects.
- `list symbol attribute STOCKNO to RAM:parts` reports the symbols with their attribute
  values.
- To change a symbol, define it again under the same name, then `rebuild graphics`.

## Netlists

For schematics: **terminals** are the connection points of components, **netlines** join them,
and a **network** is what is connected.

- `draw terminal:` places terminals (`connection`, `layer`, `depth`, `attribute`).
- `draw netline label "N1" :` then two points. An end that is not on a terminal brings up
  "End of netline is not connected to a terminal", **OK** / **CANCEL**. OK draws it anyway.
- `list network:` pick netlines, Return: a from-to list. `to FILE` writes it to a file;
  `source`, `label`, `destination` set the columns; `component` (with `type`, `desc`, `name`,
  `line`) adds a parts list; `header` adds a heading.
- `list component pfile FILE :` pick symbols: a fixed-column report laid out by a parameter
  file with lines starting `ITEM`, `INCLUDE`, `EXCLUDE`, `HEADER` ... `ENDHEAD`, `PAGE`. An
  `ITEM` line is `ITEM key source attribute row col width just prec`, all in capitals, with
  source one of `SYM_TNODE_TEXT`, `SYM_TERM_TEXT`, `SYM_ATTR_VAL`, `SYM_NAME`,
  `SYM_FIRST_TEXT`, `SYM_NET_LABEL`, `TNODE_TEXT`.
- The attributes `BRANCH`, `FLOW`, `NETCHANGE`, `NETBREAK`, `ITEMNAME`, `TERMNAME`,
  `NOREPORT`, `COMPTYPE`, `COMPDESC`, `COMPNAME` steer the reports.

The panels also have `break netline`, `delete component`, `delete network`, `reverse network`,
`verify network` and `hide cross`, which the help does not describe.

## Attributes

An attribute is a named value on an object, such as a stock number. The names must be in the
file `XCDATA:attribute`, one to a line: name (up to 16 characters), type (`NULL`, `TEXT`,
`INTEGER`, `REAL`), comment. The supplied file holds the netlist names and `STOCKNO`,
`LENGTH`, `RADIUS`.

| To | Command |
|---|---|
| Add | `add attribute attribute STOCKNO text "A-12" :` picks |
| Replace | `change attribute from ... to ...`: fails to load on these disks |
| Remove | `delete attribute attribute STOCKNO :` picks |
| List the names | `list attribute` (it can print nothing) |

Drawing commands and `define symbol` take `attribute NAME value` too. `verify entity` shows
what an object carries, under "Attribute value": the name, `Type: TEXT` and the value.

## Display

| To | Command |
|---|---|
| Zoom to a box | `zoom window:` two corners |
| Zoom in, out, as far as it goes | `zoom window up`; also `down`, `maximum`, with an optional `:` point as the centre |
| Whole sheet | `zoom all`; `zoom all viewport NAME` for one view |
| Overview window | `zoom map`: click two corners in the small picture; its close gadget ends it |
| Named views | `define image name DOOR`, `zoom image name DOOR`; `list image all`, `delete image name DOOR` |
| Scroll | `scroll window left`, `right`, `up`, `down`, or `scroll window:` from, to |
| Redraw | `redraw display` |
| Redraw from the data | `rebuild graphics` (`curveonly`) |
| Hide objects | `echo entity off:` picks; `echo entity all` brings them back; `echo entity entity cpoint OFF` (`tnode`, `symorg`; `ON`, `OFF`, `DOT`) |
| Screen colours | `change colours`: eight colour boxes and red, green, blue sliders; `reset`, `last`, `ymc`, `grayscale`, `dump` |

`echo slide` is in the panels; the help has nothing on it.

### Grid

- `select grid size 1 ` shows a grid of dots. `xpitch` and `ypitch` set the two spacings,
  `emphasize 5` marks every fifth dot.
- `echo grid off` and `echo grid on` hide and show it. `redraw display` clears the dots that
  erased objects leave behind.
- `list grid` prints it ("Viewport SHEET  no grid selected." if there is none).

### Settings

`select environment` takes: `automenus all|verbnoun|modifiers|idents ON/OFF` (with `top` or
`bottom` for where panels appear), `arcquality XCOARSE|COARSE|MEDIUM|FINE|XFINE` (then
`rebuild graphics curveonly`), `undo buffersize N` or `undo list`, `autoreturn on/off`,
`redraw on/off`, `echo on/off` (output in the command window), `filereq on/off` (file
requesters).

## Asking about the drawing

| To | Command |
|---|---|
| Distance | `measure distance:` two points: "Distance: 5.000000 inches,  delta x: 3.000000  delta y: 4.000000". One point gives its coordinates; more give the total length |
| Area | `measure area:` the corners, Return: "This area = 6.000000 square inches." `:` between outlines subtracts the later ones from the first |
| Area of an object | `measure area entity:` pick a polygon's edge: "This area = 12.000000 square inches." Also circle, ellipse, hatching |
| Angle | `measure angle:x 0 0 x 3 3 ` Return: "Absolute angle is: 45.000000 degrees." Also one or three points |
| An object's data | `verify entity:` pick, Return: kind, viewport, index, layer, depth, coordinates, sizes. The window holds two lines, so only the end shows. **Open a journal first** to read it all |
| How many of each | `verify entity count` Return: Cpoints, Polygons, Lines, Text, Total |
| Everything | `verify entity` Return; also `index N`, `headeronly`, `hexdump` |
| Memory | `list memory` |
| A drawer | `list directory name symbols:` lists names and sizes |

## Files

### Drawings

| To | Command |
|---|---|
| Open | `open drawing name ` opens a requester on `drawings:`; choose, **OK**. Or type the name: `open drawing name drawings:OXFORD-MODEL` |
| Open as a template | `open drawing name standard as drawings:new1` |
| Save, and go on | `save drawing`, `save drawing name drawings:plate` (dongle) |
| Save and close | `close drawing`; `name` for another name (dongle) |
| Throw away | `close drawing quit`: "All modifications made to this drawing will be lost." |
| Leave | `exit xcad`: "The current drawing will not be saved." |

Opening over a drawing asks "The current drawing will not be saved.", then "Do you want to
create a backup of this drawing?". **OK** copies the drawing to `XDRBACK:backup`, which has to
be assigned; **Cancel** opens without one. The sample on disk 7, `OXFORD-MODEL.xdr`, is
1600 by 1000 mm, a building drawn in perspective on many colours.

`nographics` on `save drawing` or `close drawing` writes the data without the screen picture,
up to 75% smaller; it is rebuilt when opened. An existing name is only overwritten
after a question.

### DXF (dongle)

- `output dxf name drawings:plate.dxf` writes ASCII DXF. The header holds only the drawing's
  extents. Symbols become blocks if their `.sym` files can be found. Some kinds of object are
  left out.
- `input dxf name FILE` reads ASCII DXF into the **active view**, which must be big enough;
  a box shows the extents first. DXF layer names get layers 0, 1, 2 ... in turn. `unlink`
  keeps the parts of inserted blocks ungrouped.

### Plotting (dongle)

Pen plotters and a laser printer take the drawing itself:

| Command | Goes by default to | Options |
|---|---|---|
| `plot hpgl` | `PAR:` | `to`, `penspeed 2-127`, `scale`, `offset X,Y` (mm), `rotate`, `origin LOWER_LEFT` or `CENTRE`, `shadepitch`, `nofill`, `mono` |
| `plot houston` | `SER:` | `to`, `penspeed 1-127`, `scale`, `offset`, `rotate`, `shadepitch`, `nofill`, `mono` |
| `plot benson` | `PAR:` | `to`, `scale`, `offset`, `rotate`, `shadepitch`, `nofill`, `mono`, `hardfont` (`dashlength`, `thickpitch`), `nohardfont`, `slew` |
| `plot kyocera` | `PAR:` | `to`, `orientation LANDSCAPE` or `PORTRAIT`, `scale`, `offset`, `shadepitch`, `nofill`, `copy N`, `noeject` |
| `plot calcomp` | | in the panels; the help has nothing on it |

End with Return for the whole sheet, or with `:` and two corners for a part. Plots are 1:1 with
the sheet unless `scale` says otherwise. `to drawings:plate.hpgl` writes a file.

Dot printers take two steps. First `plot raster` (`to FILE`, default `XCTEMP:rastc`;
`dotsperinch N`, default 300; `scale`; `colour` with `dither`; `rotate`), then one of:

| Command | Raster at | Options |
|---|---|---|
| `plot epson` | 72 (8 pin) or 180 (24 pin) | `from`, `to`, `density LOW` or `HIGH` |
| `plot laserjet` | 75, 100, 150, 300, no colour | `from`, `to`, `resolution`, `orientation`, `currentpos`, `copy`, `noeject` |
| `plot mitsubishi` | 240 (120 with `enlarge`) | `from`, `to`, `enlarge` |
| `plot xerox` | 120 | `from`, `to`, `interlace` |

Pictures of the screen:

- `plot iff source SCREEN` or `DRAWING`, `to FILE`: an IFF picture. DRAWING leaves out windows
  and grid.
- `plot hardcopy source SCREEN` or `DRAWING`: prints through the Preferences printer, at
  screen resolution.

For serial HPGL plotters the disk's `README` gives set-up files and cable wiring. Disk 6 has
converters from HPGL plot files: `HPGL2DXF`, `HPGL2PS`, `HPGL2AEGIS`, `HPGL2SCULPT`,
`HPGL2CNC`.

### Journals and command files

- `open journal name RAM:log` records everything the command window shows, including long
  listings; `close journal`, then read the file.
- `execute file name RAM:cmds` runs a text file of commands, typed as you would type them;
  `norequesters` answers every box with yes. `execute delay continue`, `seconds N` or
  `minutes N` pauses.
- `amigados command string "dir drawings:"` runs an AmigaDOS command and shows its output.

### Tablets and screen menus

`open tablet` takes `cherry` or `summagraphics MM1812|MM1201|MM961`, with `tabletmenu NAME`
(compiled with `COMPTAB`, disk 6); `close tablet` goes back to the mouse. `open menu` adds
screen menus made with `MODMENU` (disk 6): `screenmenu`, `automenu NAME keys !!A!B!!`, or
`dynamicmenu DIR`.

### The files

| File | What it is |
|---|---|
| `name.xdr` | a drawing, in `DRAWINGS:` |
| `name.sym` | a symbol, in `SYMBOLS:`; it starts with the letters `ACSY` |
| `XCDATA:attribute` | attribute names |
| `XCDATA:patternfill.ptf`, `aegis.ptf`, `softfonts.sft` | pattern fills and softfonts |
| `XFONTS:` | text fonts |
| `XCDOC:` | help |

## The 3D program (X-CAD 3000)

`xcad3d` on disk 3 is a wireframe modeller of its own. Start it with one of the `3D_MED-...` or
`3D_HI-...` icons on disk 3 (medium or high resolution, 8 or 16 colours, `-NTSC` for NTSC), or
from a Shell: `cd XCAD3000-3:`, then `xcad3d ntsc colours 8` (add `MEDRES` for medium
resolution). It needs the `XCad3D...` assigns of the disk's `startup-sequence`. Without ARexx
running it says "Failed to open an ARexx port." and goes on. There are no help files for it.

The lower window shows two columns of three numbers and a message line. **Hold the right mouse
button** for the menus. A menu entry types its command, and a "Modifier Menu." panel offers the
words that go with it.

| Menu | Entries |
|---|---|
| FILE | ADD XCAD, CLOSE DRAWING, EXIT XCAD3D, INPUT DXF, OPEN DRAWING, SAVE DRAWING (dongle), SAVE IFF, SAVE TURBOSILVER |
| DRAW | CIRCLE, LINE, POINT, SPLANE, SREV, STRING, SURFACE, SYMBOL |
| EDIT | BREAK ENTITY, CHANGE COLOUR, DELETE ALL, DELETE ENTITY, EXPLODE ENTITY, EXPLODE SYMBOL, MIRROR COPY, MIRROR ENTITY, MOVE COPY, MOVE ENTITY, PROJECT ENTITY, PROJECT SURFACE, ROTATE COPY, ROTATE ENTITY, SCALE COPY, SCALE ENTITY |
| DISPLAY | MODIFY COLOURS, REDRAW DISPLAY, RENDER SURFACES, ROTATE DISPLAY, SCROLL DISPLAY, SCROLL DOWN, LEFT, RIGHT, UP, SELECT DISPLAY, ZOOM ALL, DOWN, EXTENTS, SCALE, UP, WINDOW |
| LAYER | CHANGE, ECHO, LIST, SELECT LAYER |
| PLOT | PLOT HP-GL |
| VERIFY | LIST SYMBOLS, MEASURE DISTANCE, VERIFY ALL, VERIFY ALL COUNT, VERIFY ENTITY |
| SELECT | ARC POINTS, AUTOMENU, COLOUR, CPL, GRID, LAYER, MESH, UNITS |

Commands can also be typed, with the same `:` before the points, such as `draw line:`,
`draw circle radius 60 :`, `delete all:`, `verify all:`. Clicking in the view gives points,
and the right column of numbers follows. **Typed points work differently from the 2D
program**: each word `x`, `y` or `z` takes one number, changes only that coordinate of the
current point, and counts as a point by itself. So `draw line:x 100 ` draws from where you are
to X=100, and `x 0 y 0 z 0 ` is three points, not one. Commas don't separate numbers.
`verify all:` lists each object with its index, layer, colour and X, Y, Z in a window; any key
closes it. "Add XCad" (FILE, ADD XCAD) asks for the name of a 2D `.xdr` drawing to bring in.

OPEN DRAWING offers Activate, Colours, Name, NoActivate, NoColours, NoRequesters, Requesters
and Symbol; **Name** opens the "Input Filename." requester. Samples are in
`drawings:3D/` on disk 7 (`OXFORD-MODEL`, `HOUSE`). After opening, the screen may show only a
flat line: **DISPLAY, ZOOM EXTENTS** finds the model and draws it.

## Traps

- Saving asks for the dongle, after all the work is done. Plan for it.
- A word typed wrong becomes another command, because letters that fit nothing are dropped.
- List values in small letters are refused: use capitals.
- In `polygon` and `xhatch`, one Return is not enough; the next command you type would go into
  the outline.
- No `:` after the pick in `trim entity`, `break entity` and `stretch entity`; `:` is needed in
  `move`, `rotate`, `scale` and `mirror`.
- The panels hide the top of the sheet and the command window the bottom: what you draw there
  is there, but you don't see it.
- After a second viewport exists, dimensions need one more `:`.
- `draw line rectangle` is four lines. To turn or move it as one, pick all four or use
  `draw string rectangle`.
- A fillet between two lines of one chain can come out as a three-quarter loop. Draw the two
  lines separately.
