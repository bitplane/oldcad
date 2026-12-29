# Using Tau Meta Tau Physica (tmtp), sewing patterns as SVG from Python (2015)

Tau Meta Tau Physica ("tmtp") is a free program by **Susan Spencer and Steve Conklin** (copyright 2010-2012,
GNU GPL version 3 or later, attribution required) that makes sewing patterns to measure. There is no window and
no drawing by hand. You give the command-line tool `mkpattern` three files:

| File | Format | What it holds |
|---|---|---|
| design | Python module | how to construct the pattern from measurements |
| measurements ("client file") | JSON | one person's measurements |
| styles | JSON | line colours, widths, dashes, text sizes |

It writes one SVG file. It cannot read SVG back, grade sizes, add seam allowances by itself, or split a drawing
into printer pages. The two supplied garments were adapted by **Sacha Chua** from Cal Patch's book
*Design-It-Yourself Clothes: Pattern Making Simplified*. The line-end markers came from Inkscape.

This guide is for the source snapshot `329b8cc` of `github.com/slspencer/tmtp`, the `standalone` folder.
It rests on running that code and reading it; statements taken from the package's own README or INSTALL say so.

## Installing

The code is **Python 2**. Under Python 3 it stops at once with `SyntaxError: Missing parentheses in call to
'print'`. It needs one library, **pySVG version 0.2.1** (by Kerim Mansour, BSD licence). The package's INSTALL
file says 0.2.2 does not work with it. Nothing has to be built or installed, and the code needs no changes.

**PyPy 2.7** is a Python 2.7 that can still be downloaded and runs from its own folder. These are the Linux
commands (x86-64). PyPy has Windows and macOS downloads too, at pypy.org.

```sh
# in an empty folder that also holds the package as tmtp-329b8cc.tar.gz
tar xzf tmtp-329b8cc.tar.gz
curl -LO https://downloads.python.org/pypy/pypy2.7-v7.3.20-linux64.tar.bz2
tar xjf pypy2.7-v7.3.20-linux64.tar.bz2
curl -LO https://files.pythonhosted.org/packages/ee/dd/e59d593cded06d514f9db13120c04d72fcf23973d40c46faa4c48409aab8/pysvg-0.2.1.zip
unzip -q pysvg-0.2.1.zip
export PYTHONPATH="$PWD/pysvg-0.2.1/src"
PY="$PWD/pypy2.7-v7.3.20-linux64/bin/pypy"
cd tmtp-329b8cc*/standalone
```

With an ordinary Python 2.7 the package's INSTALL file gives `pip install pySVG==0.2.1`; on Windows it then
runs `python mkpattern ...` from the `standalone` folder.

The program is a script: read a design before you run it, because a design is ordinary Python and can do
anything your account can.

## Your first pattern

**1. Check the installation** with the package's test design (still in `standalone`):

```sh
"$PY" mkpattern --client=tests/testdata.json --pattern=tests/P_layout_test.py --styles=tests/test_styles.json foo.svg
```

It prints `document height =` and `document width =` and writes `foo.svg`.

**2. Make a measurement file.** Save this as `me.json` in `standalone`. These are the six entries the supplied
A-line skirt needs; the numbers are round examples in centimetres.

```json
{
  "customername":        {"type": "string", "value": "Example"},
  "measureunit":         {"type": "string", "value": "cm"},
  "waist_circumference": {"type": "float",  "value": "80"},
  "hip_circumference":   {"type": "float",  "value": "100"},
  "front_hip_length":    {"type": "float",  "value": "20"},
  "waist_to_knee":       {"type": "float",  "value": "60"}
}
```

**3. Draft the skirt:**

```sh
"$PY" mkpattern --client=me.json --pattern=patterns/a_line_skirt.py --styles=tmtp_styles.json skirt.svg
```

`skirt.svg` holds a title block, the front (piece A), the back (piece B) and a 1 inch reference square
(piece R). Solid lines are cutting lines, long dashes are seam lines. Open it in a web browser or Inkscape.

**4. Make a printable file at true size** (see the next section):

```sh
rsvg-convert -f pdf -d 90 -p 90 -o skirt.pdf skirt.svg
```

The PDF is one large page. Send it to a plotter or print it tiled ("poster" printing) at 100 %. Measure the
reference square before cutting: each side is 1 inch (2.54 cm).

## Printing at the right size

tmtp draws at **90 units per inch** (35.43 per cm), the scale of old Inkscape. It writes the page `width` and
`height` as bare numbers, without a unit. Today's browsers and Inkscape (0.92 and later) read a bare number as
1/96 inch, so **everything comes out at 93.75 % of true size**. Either

- convert with `rsvg-convert -f pdf -d 90 -p 90`, as above, or
- print with a scale of 106.67 %.

In both cases check the reference square or the test grid with a ruler.

## The command line

```
mkpattern [options] --client=FILE --pattern=FILE --styles=FILE OUTPUT.svg
```

The three files and one output name are required. An existing output file is overwritten; its folder must
exist. Options may be written `--client=me.json` or `--client me.json`, and shortened while still unambiguous
(`--cli`, `--pat`, `--sty`). There are no one-letter options. File names are relative to the current folder, and
`mkpattern` can be run from anywhere.

| Option | Effect |
|---|---|
| `--client=FILE` | measurement file |
| `--pattern=FILE` | design (`.py`) |
| `--styles=FILE` | styles; `tmtp_styles.json` in the package is the normal one |
| `--printgroups=a,b` | write only these layers |
| `--tooltips` | add hover names to the reference points |
| `--verbose` | show the files used and how pieces are laid out |
| `--config=FILE` | read settings from this file instead of `tmtp.cfg` in your home folder |
| `--debug=dump` | print every measurement after conversion to drawing units |
| `--debug=cfg,exit` | print the settings in force and stop |
| `--cfgoptions=a,b` | switch on named settings. The one that exists for output, `noinkscape`, **writes a broken SVG** (XML error on an `inkscape:` prefix) |
| `--help` | usage text. It needs an output name too (`--help x`), or it first says `You must supply an output file name`. The text leaves out `--cfgoptions` |

A wrong or missing option prints a message and usage text **but exits with status 0**. In scripts, test that
the output file was written.

### Layers (`--printgroups`)

Every object belongs to a named group, which becomes an Inkscape layer:

| Group | Holds |
|---|---|
| `pattern` | cutting, seam, dart, grain and other lines, piece labels |
| `reference` | construction points (red dots), control points (blue circles), grid lines |
| `notes` | title block and test grid, in designs that use `setupPattern` |

`--printgroups=pattern` gives a clean pattern. Layout and page size stay the same as with all layers. The
supplied skirt and shirt put the title block in `pattern`. Names are case-sensitive. An unknown name gives
`Warning: ... that group is not in the pattern`, and **if no valid name is left, everything is written**.

### Configuration file

`tmtp.cfg` in your home folder is read on every run if it exists. It is one JSON object; `--config=FILE`
reads another file instead. The command line wins over the file.

```json
{"styles_file": "tmtp_styles.json", "print_groups": "pattern", "verbose": true}
```

Keys: `client_file`, `pattern_file`, `styles_file`, `print_groups`, `verbose`, `tooltips`, `noinkscape`.
`verbose`, `tooltips` and `noinkscape` are on **whenever the key is there**, whatever its value: delete the key
to switch one off. A `--config` file that does not exist is ignored without a word.

## The measurement file

A JSON object with one entry per measurement:

```json
"hip_circumference": {"type": "float", "value": "100", "gui_text": "Hip Circumference"}
```

| Field | Meaning |
|---|---|
| the name | what the design asks for, as `cd.hip_circumference`. A dot makes a sub-group: `sleeve.length` is read as `cd.sleeve.length`. A name cannot be both a value and a group |
| `type` | `float`: a length, converted from `measureunit`. `string`: text. `int`: a whole number **that is not converted**, so use it for counts only. Required |
| `value` | a number or a number in quotes. Use a decimal point (`40.5`), never a comma |
| `gui_text` | a description; `mkpattern` ignores it |

Two entries are required by the program itself:

- `measureunit`, `string`, exactly `cm` or `in`. It applies to the whole file. Anything else ends in
  `'Client' object has no attribute '__conversion__'`.
- `customername`, `string`. It is printed in the title block and on every piece.

In `customername` use plain ASCII: an accented letter stops the program with `UnicodeEncodeError`. The
characters `&` and `<` are written unescaped and make the SVG unreadable; write `and`, or `&amp;`.

Lengths are needed only if the design uses them; extra entries do no harm. A missing one ends in
`AttributeError: 'ClientData' object has no attribute '...'`.

| Measurement | `a_line_skirt.py` | `basic_shirt.py` |
|---|---|---|
| `waist_circumference`, `hip_circumference` | yes | yes |
| `front_hip_length` (waist down to hip), `waist_to_knee` | yes | |
| `bust_circumference`, `arm_circumference`, `wrist_circumference` | | yes |
| `front_shoulder_height`, `front_shoulder_width`, `neck_width` | | yes |
| `overarm_length`, `armscye_height` | | yes |

`armscye_height` is missing from the list at the top of the shirt design, but it is needed.

The package has two sample files: `customer/Sacha/sacha-in.json` (inches; works with both garments) and
`customer/Susan/Susancm.json` (cm; works with the shirt but not the skirt, having no `waist_to_knee`).
`customer/test.data` is in another format that `mkpattern` does not read.

### Several sizes

One run makes one size. Make a measurement file for each and loop:

```sh
for f in size-*.json; do
  "$PY" mkpattern --client="$f" --pattern=patterns/a_line_skirt.py --styles=tmtp_styles.json "${f%.json}.svg"
done
```

There is no nesting of sizes in one drawing.

## The supplied designs

| Design | What it draws |
|---|---|
| `patterns/a_line_skirt.py` | front and back with waist darts, seam lines, cutting lines (0.5 in seam, 1 in hem), 1 in square. Ease is built in: 1 in on waist and hip |
| `patterns/basic_shirt.py` | front with placket, back, collar, sleeve, cuff, 1 in square. Seam lines only: **no seam allowances**. Fixed 4 in ease, 3.5 in front neck drop, 26 in length (edit the file to change them). It prints many `Sleeve cap` lines while it fits the sleeve to the armhole; that is normal |
| `tests/P_layout_test.py`, `tests/Gridtest.py` | layout and grid tests |
| `tests/P_marker_test_01.py`, `02.py` | a sheet of every line-end marker, and markers on curves |
| `tests/P_spline_test.py` | fails with `TypeError: iteration over non-sequence` (see Curves) |

The tests run with `--client=tests/testdata.json --styles=tests/test_styles.json`.

## Writing a design

A design is a `.py` file with a class named **`PatternDesign`** that has a method **`pattern()`**. Before
calling it, `mkpattern` sets `self.cd` (the measurements, already in drawing units), `self.styledefs`,
`self.markerdefs` and `self.cfg`.

**Coordinates:** x goes right, **y goes down**. Units are 1/90 inch; multiply by `CM`, `MM` or `IN` to write
lengths (`2*CM`). Measurements from the file are already converted: never multiply them again.

This complete design draws one panel with a dart, a curved hem and a notch. Save it as `box_panel.py` in
`standalone`.

```python
from tmtpl.constants import *
from tmtpl.pattern import *
from tmtpl.document import *
from pysvg.shape import path


class PatternDesign():

    def __init__(self):
        self.styledefs = {}      # mkpattern fills these two in
        self.markerdefs = {}

    def pattern(self):
        cd = self.cd             # the measurements, already in drawing units

        # title block and test grid (group 'notes'), 5 cm border
        doc = setupPattern(self, cd, '36" wide carriage plotter',
                           'Example Studio', 'Example Designer', 'Box Panel', '1')
        layout = Pattern('layout')
        doc.add(layout)
        # both lines are needed before anything is drawn
        layout.styledefs.update(self.styledefs)
        layout.markerdefs.update(self.markerdefs)

        piece = PatternPiece('pattern', 'panel', letter='A', fabric=2)
        layout.add(piece)

        width = cd.hip_circumference / 4
        length = cd.length

        # corner points (shown in the 'reference' group)
        a = rPoint(piece, 'a', 0, 0)
        b = rPoint(piece, 'b', width, 0)
        c = rPoint(piece, 'c', width, length)
        d = rPoint(piece, 'd', 0, length)

        # notch: a small V pointing out of the right side, half way down
        n1 = rPoint(piece, 'n1', width, length / 2 - 0.5 * CM)
        n2 = rPoint(piece, 'n2', width + 0.5 * CM, length / 2)
        n3 = rPoint(piece, 'n3', width, length / 2 + 0.5 * CM)

        # control points for the curved hem
        c1 = cPoint(piece, 'c1', width * 2 / 3, length + 4 * CM)
        c2 = cPoint(piece, 'c2', width / 3, length + 4 * CM)

        outline = path()
        addToPath(outline, 'M', a, 'L', b, 'L', n1, 'L', n2, 'L', n3, 'L', c,
                  'C', c1, c2, d, 'L', a)
        addCuttingLine(piece, outline)

        # dart in the top edge
        left = rPoint(piece, 'dart_left', width / 2 - cd.dart_width / 2, 0)
        apex = rPoint(piece, 'dart_apex', width / 2, cd.dart_length)
        right = rPoint(piece, 'dart_right', width / 2 + cd.dart_width / 2, 0)
        dart = path()
        addToPath(dart, 'M', left, 'L', apex, 'L', right)
        addDartLine(piece, dart)

        # grain line with arrow heads
        addGrainLine(piece, pPoint(width / 4, length / 4),
                     pPoint(width / 4, length * 3 / 4))

        # where the piece's label text starts
        piece.label_x = width / 3
        piece.label_y = length * 2 / 3

        doc.draw()
```

and this as `panel.json`:

```json
{
  "customername":      {"type": "string", "value": "Example"},
  "measureunit":       {"type": "string", "value": "cm"},
  "hip_circumference": {"type": "float",  "value": "100"},
  "length":            {"type": "float",  "value": "40"},
  "dart_width":        {"type": "float",  "value": "2"},
  "dart_length":       {"type": "float",  "value": "10"}
}
```

```sh
"$PY" mkpattern --client=panel.json --pattern=box_panel.py --styles=tmtp_styles.json panel.svg
```

You get a panel 25 cm wide and 40 cm long at the sides, with a 2 cm by 10 cm dart. Change
`hip_circumference` to 108 and it is 27 cm wide. Measurement names are yours to choose.

Running a design leaves a `.pyc` file beside it.

### The frame: document, layout, piece

`setupPattern(self, cd, printer, company, designer, pattern_name, pattern_number)` returns the document with a
title block and test grid. The printer argument must be exactly `'36" wide carriage plotter'`; any other text
ends in `KeyError: 'paper_width'` unless you set `self.cfg['paper_width']` yourself first.

The supplied garments do it by hand, which you need for another paper width or border:

```python
self.cfg['clientdata'] = self.cd
self.cfg['paper_width'] = 90 * CM
self.cfg['border'] = 2 * CM
self.cfg['metainfo'] = {'companyName': 'X', 'designerName': 'Y',
                        'patternName': 'Z', 'patternNumber': '1'}      # all four are required
doc = Document(self.cfg, name='document', attributes={})                # attributes must be a dict
doc.add(TitleBlock('notes', 'titleblock', 0, 0, stylename='titleblock_text_style'))
```

`TestGrid(group, name, x, y, stylename=...)` adds a 10 cm square grid and, to its right, a 4 inch one, always
those sizes.

Then add a `Pattern(name)` to the document and `PatternPiece(group, name, letter='?', fabric=0,
interfacing=0, lining=0)` objects to the pattern, and finish with `doc.draw()`.

- Each piece needs its **own letter** and both `label_x` and `label_y` set, or the run fails.
- The label reads: company, designer, client, pattern number, `Pattern Piece A`, then `Cut N Fabric` and
  `Cut N Interfacing` when not zero. `lining` is not printed.
- Every name inside one piece must be unique, or you get `The name A.dartline is used in more than one pattern
  object`. So each `add...Line` helper below works **once per piece**; for a second line of a kind use `Path`
  with a new name.

**Layout is automatic.** Pieces are placed left to right in letter order, 3 inches apart, starting a new row
when the next one would pass `paper_width` minus twice the border. They start 16.4 cm down, leaving room for
the title block. Only each piece's own shape matters, not where you drew it. A piece wider than the paper
prints `Error: Pattern piece <...> is too wide to print on page width`, **but the file is still written**.

The page is the size of the laid-out pieces (points and control points count, also when their layer is left
out) plus the border. **The title block and test grid are not counted**, so on a narrow pattern they are cut
off: with `setupPattern`, the pieces must span about 23 cm for the 10 cm grid to show and about 39 cm for both.

### Points

| Call | Result |
|---|---|
| `pPoint(x, y)`, `pPointP(p)` | a point for calculating; nothing is drawn |
| `offsetPoint(p, dx, dy)` | a point shifted from `p` |
| `rPoint(piece, name, x, y)`, `rPointP(piece, name, p)` | a named red dot in `reference` |
| `cPoint(...)`, `cPointP(...)` | a named blue circle, for control points |

Points have `.x` and `.y`.

### Paths and lines

Make an empty `path()` and add to it:

- `addToPath(p, 'M', p1, 'L', p2, 'C', c1, c2, p3, ...)`. Only `M`, `L` and `C` (capitals). **Any other letter
  makes the program loop for ever.**
- `moveP(p, pt)`, `lineP(p, pt)`, `cubicCurveP(p, c1, c2, end)`, `quadraticCurveP(p, c, end)` (which uses `c`
  as both cubic control points, so the curve is not a true quadratic).
- pySVG's own methods, such as `p.appendLineToPath(dx, dy, relative=True)`.

A path must begin with a move (`M`), and arcs are not supported.

Attach it to the piece:

| Helper (group `pattern`) | Style used | Name it takes |
|---|---|---|
| `addCuttingLine(piece, p)` | `cuttingline_style` | `cuttingline` |
| `addSeamLine(piece, p)` | `seamline_style` | `seamline` |
| `addDartLine(piece, p)` | `dartline_style` | `dartline` |
| `addFoldLine(piece, p)` | `foldline_style` | `foldline` |
| `addMarkingLine(piece, p)` | `markingline_style` | `markingline` |
| `addGridLine(piece, p)` (group `reference`) | `gridline_style` | `gridline` |
| `addGrainLine(piece, pt1, pt2)`, two points, arrows at both ends | `grainline_style` | `grainline` |

For your own names, styles or groups: `piece.add(Path(group, name, label, p, style))`. The shortcuts
`cuttingLinePath`, `seamLinePath`, `foldLinePath`, `gridPath`, `patternLinePath` and `stitchLinePath` (the
last two use the dart style) take `(name, label, p, transform='')` and return a `Path` to add. A straight
`Line(group, name, label, x1, y1, x2, y2, style)` also exists.

**Notches and seam allowances** have no function. Draw a notch as two lines in the cutting line, as above.
Draw an allowance by computing a second, offset outline, as the skirt does with `pntOffLineP`. The package's
README instead offsets the cutting lines afterwards in Inkscape, with `--verb` commands that current Inkscape
no longer has; its *Path > Outset* does that job by hand.

`drawCenteredDart(p, mid, width, depth)` draws a dart pointing **down**: `mid` is the middle of the open end
(not the tip), and it draws a centre line and two legs.

### Curves

`curveThroughPoints(name, p, [p1, p2, p3, ...])` draws a smooth curve through two or more points (import it
`from tmtpl.curves`). It starts with its own move, so it is a separate stroke in the path. The `name` only
labels its internal control points. Two points give a straight line.

`curveLength([p0, c1, c2, p3, ...])` measures a chain of cubic curves, for matching a sleeve to an armhole.
`GetCurveControlPoints(name, points)` (in `tmtpl.curves`) returns the two lists of control points.
**`FudgeControlPoints` crashes** with three or more points.

### Markers

`path_object.setMarker('DotM', start=True, end=True, mid=False)` on a `Path`, or
`line.setMarker('DotM', start=True, end=True)` on a `Line`, after `piece.add(...)`, with `markerdefs` updated
as in the example. Markers:

- `Arrow1L/M/S`, `Arrow2L/M/S`, `Distance`: **give `mid=False`** on a `Path`, or the run stops with a bare `ValueError`.
- `DiamondL/M/S`, `EmptyDiamondL/M/S`: start, middle and end.
- `DotL/M/S`, `SquareL/M/S`, `StopL/M/S`, `TriangleInL/M/S`, `TriangleOutL/M/S`, `EmptyTriangleInL/M/S`,
  `EmptyTriangleOutL/M/S`, `SemiCircleIn`, `SemiCircleOut`, `CurveIn`, `CurveOut`, `CurvyCross`, `Scissors`,
  `Legs`, `Torso`, `Club`, `RazorWire`, `InfiniteLineStart`, `InfiniteLineEnd`, `Tail`.

`tmtp_default_markers.json` is not used.

### Text

`piece.add(TextBlock(group, name, '', x, y, ['line one', 'line two'], 'default_textblock_text_style'))`.
The third argument (a headline) and the optional box style are accepted but not drawn.

### Geometry

All in `tmtpl.pattern`. A trailing `P` means the function takes points; names starting `pnt` return a point,
others usually numbers. Angles are in radians and, with y down, turn clockwise on screen.

| Function | Gives |
|---|---|
| `lineLengthP(a, b)` | distance |
| `angleOfLineP(a, b)`, `angleOfDegree(d)`, `degreeOfAngle(r)` | direction of a to b; conversions |
| `slopeOfLineP(a, b)` | slope, or `None` for an upright line |
| `pntOnLineP(a, b, dist, rotation=0)` | point `dist` from a towards b, turned about a by `rotation` **degrees** |
| `pntOffLineP(a, b, dist)` | point `dist` beyond a, away from b |
| `pntFromDistanceAndAngleP(a, dist, angle)` | polar step from a |
| `pntMidPointP(a, b)` | midpoint. **Wrong for any third argument but 0.5**; use `pntOnLineP` |
| `pntOnLineAtXP(a, b, x)`, `pntOnLineAtYP(a, b, y)` | point of line ab at that x or y |
| `pntIntersectLinesP(a, b, c, d)` | crossing of lines ab and cd: **see warning** |
| `squareLine(a, b, c)` | foot of the perpendicular from c to line ab. **Fails if ab is level or upright** |
| `pntIntersectCircleCircleP(c1, r1, c2, r2)` | `.p1`, `.p2`, `.intersections`. **Crashes** with `UnboundLocalError` if they do not meet |
| `pntOnCircleY(c, r, y)` | `.p1`, `.p2` where the circle has that y |
| `pntOnCircleX(c, r, x)`, `pntIntersectLineCircleP(c, r, a, b)` | **wrong answers**: `pntOnCircleX` unless the centre's y is 0; the line version for sloping lines in general |
| `transformPoint(x, y, 'translate(..) scale(..)')` | only translate and scale |

**Warning about line crossings.** The test for "parallel" compares where the two lines meet the x = 0 axis, not
their slopes. Two lines that really cross on that axis (often the centre front) return `x = None`; parallel
lines that do not share that intercept return a meaningless point instead of `None`. Check the result when
this can happen.

Also in the module, for special uses: `controlPoints`, `interpolateBezierCurve`, `connectObjects` (moves and
turns a set of points so that two of them join another piece), `angleOfVectorP`.

A `transform` given to a single path (`cuttingLinePath(..., 'translate(100,0)')`) is written into the SVG
but ignored by the layout, so the shape can end up outside its place or the page.

## Styles

The styles file maps a name to SVG style properties:

```json
"cuttingline_style": {"fill": "none", "stroke": "green", "stroke-width": "4"}
```

Change the values as you like, or add names and use them in `Path`. Every style a design uses must be there,
or you get `Style ... was specified but isn't defined` (or a `KeyError`). Text styles need `font-size` as a
whole number. In `tmtp_styles.json`:

| Style | Look |
|---|---|
| `cuttingline_style` | green, solid, width 4 |
| `seamline_style` | green, long dashes, 4 |
| `dartline_style`, `hemline_style` | green, short dashes, 3 |
| `foldline_style` | dark green, 6 |
| `grainline_style` | green, 4 |
| `markingline_style` | light green, 5 |
| `buttonhole_style` | green, 3 |
| `placement_style`, `reference_path_style` | grey, spaced dashes |
| `gridline_style` | grey, dashed, 2 |
| `line_style` | pink, 4 |
| `default` | red, 4 |
| `point_style`, `controlpoint_style` | red dot, blue circle |
| `titleblock_text_style`, `default_textblock_text_style`, `point_text_style`, `tooltip_text_style` | text, size 40, 12, 15, 50 |
| `textblock_box_style` | listed but never drawn |

## The output file

- One `g` element per group, marked as an Inkscape layer; in it one group per piece
  (`document.layout.panel.pattern`), moved into place by a `transform`.
- Objects keep names as ids: `A.cuttingline`, `A.dart_apex` (piece letter, then name).
- Paths are `M`, `L`, `C` in drawing units; points are circles of radius 5; styles are written into each
  object. The test grid path is in the file five times over, which is harmless.
- The file declares ISO-8859-1. It does not record which design or measurement file made it.

With `--tooltips` the SVG refers to the script `tmtp_mouse.js`: **copy that file from `standalone` into the
folder of the SVG** and open the SVG in a web browser. Pointing at a dot then shows its name. (This is what the
script and the file are written to do.)

## Traps, in short

| You see | Cause |
|---|---|
| `SyntaxError ... print` | Python 3 |
| `No module named pysvg...` | `PYTHONPATH` or pySVG 0.2.1 missing |
| nothing written, status 0 | a wrong or missing option; `unable to load Styles File` also exits 0 |
| `no attribute '__conversion__'` | `measureunit` is not `cm` or `in` |
| `'ClientData' object has no attribute` | measurement missing or misspelled |
| `no attribute 'label_x'` | a piece without a label position |
| `Style grainline_style ... isn't defined` | forgot `layout.styledefs.update(self.styledefs)` |
| `Marker Arrow1M ... isn't defined` | forgot `layout.markerdefs.update(self.markerdefs)` |
| `The same Pattern Piece letter` | two pieces with one letter |
| print is about 6 % small | bare units; see Printing |
| test grid or title cut off | they do not count towards the page size |
| run never ends | an unknown letter in `addToPath` |
| bare `ValueError` | arrow marker on a `Path` without `mid=False` |
