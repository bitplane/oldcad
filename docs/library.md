# Using oldcad

```bash
pip install oldcad
```

## Reading

```python
import oldcad

drawing = oldcad.read("plan.xdr")
print(drawing.program, drawing.unit)
for item in drawing.objects:
    print(item.kind, drawing.layers[item.layer].name, item.shapes)
```

Curves stay as curves, text stays as text, and everything has its real coordinates,
in the units that it was drawn in. The shapes are described in `oldcad.model.shapes`, and the
ones with some depth in `oldcad.model.solids`. The tree of objects that they're in is described
in `oldcad.model.drawing`, and `drawing.walk()` follows it and gives every shape that there is
to see, with the copies of symbols where they belong. `item.source` has the program's own
version of an object, for anything that they leave out.

X-CAD also keeps the lines that it drew for each object, which are in `item.drawn`.
That's how text and symbols look right without X-CAD's fonts and symbol files. Use
`item.picture` for whichever is best to draw from: the real shapes when they give the
same picture as those lines, and the lines when they don't.

### Files

What's in a file says which program it's from. `oldcad.identify("plan.xdr")` gives the formats that it
could be, and `oldcad.FORMATS` has all of them by name:

```python
draftchoice = oldcad.FORMATS["draftchoice"]
print(draftchoice.title, draftchoice.extensions, draftchoice.versions)
```

`read` takes a path, an open file or bytes, and `oldcad.read(data, format="gem")` skips the guessing.
Some programs kept parts of a drawing in other files, which are found beside it. For a drawing in a zip,
give `read` a function that finds them. It gets a name and returns bytes, or None:

```python
drawing = oldcad.read(data, beside=find_in_zip)
```

`oldcad.shared.beside` says what the names look like.

### Errors

They're all `oldcad.FormatError`, and `read` and `write` raise one of these:

- `UnknownFormat`: it isn't from a program that oldcad knows
- `DamagedFile`: there's something wrong in the file
- `CannotWrite`: the format can't hold the drawing

## Looking inside

A drawing is a tree of objects with shapes in them. `find` goes through all of it and gives the shapes
that there are to see, each where it's seen:

```python
from oldcad.model.shapes import Line, Text

for text in drawing.find(Text):
    print(text.position, text.text)

walls = list(drawing.find(Line, layer="Walls"))
(left, bottom), (right, top) = drawing.extent()
```

The corners from `extent` have a height too if anything in the drawing does. For the objects
themselves, `drawing.everything()` has each of them once:

```python
doors = [item for item in drawing.everything() if item.kind == "door"]
```

`kind` is one of the words in `oldcad.model.kinds.KINDS`, which are the same for every program. What the
program itself calls it is in `word`. `source` is the record from the program's own file. It's there if
you need it, but it isn't the same from one version of oldcad to the next.

### Walls and doors

What a program knows about a wall, a room, a storey or a roof is in the object's `trade`. A wall has its doors and
windows in `openings`:

```python
from oldcad.model.buildings import Wall

for item in drawing.everything():
    if isinstance(item.trade, Wall):
        for hole in item.trade.openings:
            print(hole.kind, hole.along, hole.width, hole.opens, hole.swing)
```

`opens` is "hinged", "sliding", "folding" or "garage" for a door. `swing` says which way it goes. Left, right and the
ends are those of the wall, seen from its start, so `Swing(right=True, hinges=(False,))` opens to the right and has its
hinge at the end that's nearer to the start. A door with two leaves has `hinges=(False, True)`. `opened` is how far it's
open, in radians. `opens` is empty, and `swing` and `opened` are `None`, where nobody knows.

To make a wall with a door in it:

```python
from oldcad.model.buildings import Opening, Swing, Wall, wall

door = Opening("door", along=1000, width=900, height=2050, opens="hinged", swing=Swing(right=True, hinges=(False,)))
drawing.objects.append(wall(1, Wall((0, 0), (5000, 0), thickness=200, height=2400, openings=[door])))
```

`reversed` is the same wall from its other end, and `moved(place)` is the wall somewhere else, turned or mirrored. Both
keep its doors opening to the right place. The number that `wall` gets is the object's `id`, which has to be its own.

## Making a drawing

```python
from oldcad.model.drawing import Drawing
from oldcad.model.shapes import Arc, Line, Text

drawing = Drawing(unit="mm")
walls = drawing.layer("Walls", (255, 0, 0))
drawing.add(Line([(0, 0), (100, 0), (100, 50)]), layer=walls)

shed = drawing.add(name="Shed")
drawing.add(Arc((20, 20), 5), Text((20, 30), "Tap", height=3), inside=shed)

bolt = drawing.symbol("Bolt", Arc((0, 0), 1))
drawing.copy(bolt, (10, 10), scale=2)
```

### Sheets

A drawing can have sheets of paper, with windows on it that are at a scale. Draw things at their real size, and then
put them on paper:

```python
plan = drawing.add_sheet("Plan", (420, 297), "mm")
drawing.add_view(plan, scale=50, corner=(20, 40))  # everything in the drawing, 20 mm from the left and 40 from below
drawing.add(Text((20, 15), "Plan, 1:50", height=5), sheet=plan)  # on the paper itself, in the sheet's unit

detail = drawing.add_sheet("Corner", (210, 297), "mm")
drawing.add_view(detail, scale=10, corner=(20, 40), origin=(-60, 0), size=(100, 50))  # only a part of it
```

`drawing.sheets` has them all, and each has a `name`, a `size` and a `unit`. `drawing.front` is the one that shows,
which was open when the file was saved. It's the first if nothing says otherwise, and None if it's the drawing itself.
It can be set to another, or to its name:

```python
drawing.front = "Corner"
```

`walk`, `find`, `extent` and pictures only have what's on the sheet in front. `drawing.on(sheet)` gives the same drawing
with another one there, so this finds the texts on all of them:

```python
for sheet in drawing.sheets:
    for text in drawing.on(sheet).find(Text):
        print(sheet.name, text.text)
```

`drawing.on(None)` is the drawing itself, without paper. `drawing.everything()` has all the objects, wherever they are.
The windows are in `drawing.views`. Each `view.sheet` is the place of its sheet in the list, and `of_drawing` says that
it's a window on the drawing itself and not only on the objects in that view.

If a drawing has one sheet and no such window, the objects that aren't in any view are on that sheet.

`oldcad.FORMATS["dxf"].sheets` says if files of a format can have sheets that are apart from the drawing. DXF from 2000 on
keeps them all. FelixCAD and older DXF have one, and FastCAD 32 keeps the ones that a file had already. Everything else gets
the sheet that's in front, or the drawing itself if that is. The note `sheet-lost` says so when there were more, and
`place-lost` when the windows on the sheet don't show all of the drawing. Use `drawing.on(None)` to save that instead.

### Pictures in a drawing

A `Picture` has a file such as a PNG, JPEG or BMP in its `data`, and a place that says where it goes. That's its bottom
left corner, its size, its angle and whether it's mirrored:

```python
from pathlib import Path

from oldcad.model.shapes import Picture, Place

photo = Picture(Place.at((10, 20), (40, 30), angle=0.1), Path("site.jpg").read_bytes(), "site.jpg")
drawing.add(photo)
```

`name` is the file that it's from, just as the drawing has it, which can be a whole path on an old computer. Some programs
only kept that. `read` looks for those files beside the drawing and in folders there, and `data` is empty if there's
none. Then only a frame is drawn, and the same goes for kinds that Pillow can't open. Formats that can't hold
pictures get a frame too, with the note `picture-lost`. Home Plan Pro and DXF 2007 get the name of the file without
its pixels, so copy that file to where the drawing goes.

To get the pixels, use `Image.open(io.BytesIO(photo.data))` with Pillow.

### Dimensions

A `Dimension` has points with names for what it measures, and a `DimensionStyle` for how it looks. Change any of them, and
it's drawn again when the drawing is saved or shown:

```python
from dataclasses import replace

for item in drawing.everything():
    for shape in item.shapes:
        if isinstance(shape, Dimension):
            shape.style = replace(shape.style, height=5, arrows=("slash", "slash"))
```

If its points move, the number is the new length, with as many decimals as it had. A text that isn't the measurement
stays as it is. The picture in `item.drawn` stays the old one in your drawing until then.

A new one needs its points and nothing else. They can be a list, such as what it's between and a place on its line:

```python
from oldcad.model.shapes import Dimension, DimensionStyle, Numbers

style = DimensionStyle(height=3.5, numbers=Numbers(decimals=1, zeros=True))  # in millimetres on paper
drawing.add(Dimension("aligned", [(0, 0), (100, 0), (0, 20)], style=style))
```

### Textures

A `Texture` in a `Fill` covers something with a picture, over and over. The colour of the fill tints it, and white
leaves it as it is:

```python
from oldcad.model.shapes import Area, Colour, Fill, Texture
from oldcad.model.solids import Mesh

bricks = Texture(Path("bricks.png").read_bytes(), "bricks.png")
white = Colour(rgb=(255, 255, 255))

# On something flat it starts at the top left, and each dot of the picture is a dot of the screen.
drawing.add(Area([[(0, 0), (40, 0), (40, 30), (0, 30)]], Fill(white, texture=bricks)))

# A mesh says where each corner of each face is on the picture, so this wall is 4 copies long and 2 high.
wall = Mesh([(0, 0, 0), (40, 0, 0), (40, 0, 20), (0, 0, 20)], [[0, 1, 2, 3]], fill=Fill(white, texture=bricks))
wall.on_texture = [[(0, 0), (4, 0), (4, 2), (0, 2)]]
drawing.add(wall)
```

`(0, 0)` is the bottom left of the picture and `(1, 1)` its top right. Faces without places get the average colour of
the picture, and so does everything in formats that can't have one, with the note `fill-changed`. SVG and glTF have
the pictures inside. Anim8or, Easymodel, FastCAD and Metasequoia files only have their names, so copy them to where the
drawing goes. Those programs open BMP files, and not always other kinds.

### Seeing through things

`Fill(cover=0.4)` lets 60% of what's behind a solid show through, or what's behind an area. Pictures, SVG, glTF,
Anim8or and Metasequoia have it.

## Saving

```python
for note in oldcad.write(drawing, "plan.dch"):
    print(note)
```

Old formats can't hold everything, so what they lack is swapped for the nearest thing
that they have, and the notes say what changed. A drawing that's saved in the format that
it came from keeps whatever wasn't changed, byte for byte.

Each note has a `text`, a `count` and a `code` such as `"text-lost"`, for scripts to go by. The first part is
in `note.about`, and the second in `note.level`:

- `info`: nothing changed, but it's good to know
- `changed`: it's still there, but isn't the same
- `lost`: it's gone, or isn't shown

With `strict=True`, or `--strict` for the command, anything lost raises `CannotWrite` and nothing is saved.

`write` takes an open file too, and `oldcad.dumps(drawing, "draftchoice")` gives the bytes. Those need the
name of the format, unless the file has a name.

The end of the name says which format to use, and some endings belong to several programs.
Those need the name of the format too, as in `oldcad.write(drawing, "plan.dwg", format="powercadd")`
or `oldcad plan.xdr plan.dwg --format powercadd`.

A DXF is the way into a modern CAD program. It's written as R12, which old and new programs
can open. Ask for 2007 to keep curves, hatches, line weights and exact colours as they are, with
`oldcad.write(drawing, "plan.dxf", version="2007")` or `oldcad plan.xdr plan.dxf --file-version 2007`.
R12 can't say what unit it's in, so its numbers are always millimetres, or inches if the drawing
was in feet or inches.

An SVG is as big as the real thing, or as the sheet if there is one. Each layer is a group with
its name, and text can still be edited. Solids are drawn from the same side as in a picture, with
what's behind them hidden.

A glTF is for looking at models in today's 3D viewers, from `oldcad.write(drawing, "model.glb")` or
`oldcad model.n3d model.glb`. A `.gltf` is the same as text, also in one file. Everything is at its real
size in metres. Solids and filled areas become triangles, and lines, curves and the letters of texts become
thin lines. Layers, symbols and objects keep their names, and copies of a symbol share one mesh. A flat
drawing stands up on a sheet of its paper.

## Pictures

```bash
pip install oldcad[pillow]
```

`oldcad.write(drawing, "plan.png", size=(1600, 1200))` draws a picture that fits in that many pixels. It can be
any kind that Pillow saves. The formats also work as a Pillow plugin:

```python
import oldcad.pillow  # registers the formats with Pillow
from PIL import Image

with Image.open("plan.xdr") as image:
    image.load(size=(1600, 1200))
    image.save("plan.png")
```

Leave out `load()` to draw at 72 DPI, or use `load(dpi=300)`. Sheets can be anything
from a few millimetres to a few miles, so ones that would be tiny or huge at 72 DPI
open with a longest side of 640 or 2048 pixels. The drawing is in `image.drawing`, and
`image.info["missing"]` lists what isn't in the file, such as fonts and symbols, which have
something plain in their place.

### What to show

A picture shows the sheet in front if there is one, or else everything. `show` picks something else, for pictures and SVGs:

```python
oldcad.write(drawing, "plan.png", show="sheet")
oldcad.write(drawing, "plan.png", show="Corner")  # a sheet by its name, or "2" for the second
oldcad.write(drawing, "plan.png", show="model")  # the drawing itself, without its sheets
oldcad.write(drawing, "plan.png", show="all")  # not only what's on the sheet
oldcad.write(drawing, "plan.png", show="last")  # what was on the screen when it was saved
oldcad.write(drawing, "plan.svg", show="Kitchen")  # a view, by its name
oldcad.write(drawing, "plan.svg", show=(0, 0, 100, 50))  # a part: its left, bottom, right and top
```

The numbers of a part are in the drawing's own unit, or on the sheet if that has several views. `image.load()`
takes `show` too.

With Pillow, each sheet of a drawing with several is a frame. The one in front is the first, and the others are in their
usual order. So this makes a PDF with a page for each:

```python
with Image.open("plan.dxf") as image:
    image.save("plan.pdf", save_all=True)
```

`drawing.saved_views` has the views that were saved with a name, and `drawing.last_view` is what was on the
screen, or None if the file doesn't say. Each is a `SavedView` with a `box`, and a `turn` if it looks at a model from
some other side. You can make your own and use it as `show`. A few programs only keep the middle or a corner of their
window, so the edges are where they'd be in one of the usual size. A DXF keeps the views, and other formats leave them
out.

`drawing.views` is something else: those are windows that are part of the drawing, each with its place on the sheet.
Their names work with `show` as well.

### X-CAD

X-CAD's drawings look like they do in X-CAD 2000, without the marks that it doesn't print:

- Every layer is shown, as X-CAD shows them all again when it opens a drawing.
  `drawing.layers[1].was_visible` says if one was showing when it was saved.
- A line's weight is in dots, whatever size the drawing is. Here, a dot is a pixel at
  the size that the drawing opens at, and it grows from there.
- Drawings from X-CAD Professional use the first of their colours as the background,
  which is usually black. X-CAD 2000 uses the second for every drawing, and that hides
  some of the lines in these.

## The command

`oldcad plan.xdr plan.png` draws a file, `oldcad plan.xdr plan.dch`
turns it into another kind of drawing, `oldcad plan.xdr part.png --show=0,0,100,50` draws a part of it, `oldcad --info plan.xdr` says what it is, and `oldcad --help` has its exit codes for use in a script.

## Limits

- Pillow's `Image.save()` can't write these, as they hold shapes and not pixels.
- X-CAD can save drawings without the lines that it drew. Those have their text in
  Pillow's font, plainer dimensions, and only the symbols whose files are there. Patterned areas are plain in any
  drawing. Whatever's affected is listed in `image.info["missing"]`.
- Damaged drawings raise `oldcad.DamagedFile`. To see what can be read of one that's
  cut short, use `oldcad.read(path, tolerant=True)`, or set Pillow's
  `ImageFile.LOAD_TRUNCATED_IMAGES`.
