"""Cuts a drawing down to what an old format can hold, before anything is written.

What a format can't hold is swapped for the nearest thing that it can: another way of
saying the same, or several simpler shapes, or lines that are close enough. What's left
over is dropped. Every change is counted in the notes of the new drawing.
"""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.model import drawing
from oldcad.model import shapes as kinds
from oldcad.model.solids import SOLIDS, Mesh, mesh
from oldcad.shared import curves, dimensions, geometry, looking, parts, repeats, ruling, textures
from oldcad.shared.colours import distance
from oldcad.shared.facing import has_depth, in_space, is_deep, way_to_face
from oldcad.shared.order import in_order

DOT = 0.35  # millimetres on paper, for a line that's measured in dots
FAINT = 40000  # how far from the paper a colour is that can hardly be seen, by `distance`
PAGE = 270  # millimetres on paper that a drawing without a scale is taken to be across
MOST_BACKGROUNDS = 1000  # areas to look behind, so that a big drawing doesn't take for ever
NO_UNIT = "The file doesn't say what unit its numbers are in"
FINENESS = 5000  # how many times smaller than the drawing the errors of a curve have to be


@dataclass
class Limits:
    """What a format can hold."""

    program: str
    unit: str  # that its numbers are in, or "" if it can have any
    shapes: tuple  # the kinds of shape that it has
    says_unit: bool = True  # or nobody can tell from the file what its numbers are in
    styles: tuple | None = ((),)  # the lengths of dashes and gaps that it has, at any size, or None if it can have any
    dotted: tuple = ()  # the styles that it has in dots as well, which only have the one size
    in_dots: bool = False  # its styles are in dots, and only have the one size
    weights: tuple = (1,)  # how many dots across a line can be
    fills: tuple = ()
    palette: tuple = ()  # the red, green and blue of each of its colours
    paper: tuple | None = None  # the colour of its paper, if it's always the same
    own_colours: bool = True  # that aren't the layer's
    layers: int = 256
    first_layer: int = 1  # the number of the first of them
    layer_name: int = 255  # letters, or 0 if layers don't have names
    hides_layers: bool = True  # a layer can be hidden
    text: int = 255  # letters
    letters: str = "ascii"  # which ones it has
    aligns: tuple = ("left", "centre", "right")
    length_of: object = None  # a function that says how long a text is, in widths
    line_spacing: float | bool = 0  # in heights, if a text can have several lines, or True if it can be anything
    points: int = 65535  # in one line
    degree: int = 0  # of a Bézier curve
    turned_arcs: bool = True  # it can have part of an ellipse that's also turned
    turned_text: bool | tuple = True  # or the only angles that a text can have, in degrees
    slants: tuple | bool = (0,)  # that a text can have, or True if it can have any
    mirrored_text: bool = False  # it can be the wrong way round
    underlines: bool = False  # a text can be underlined
    bold: bool = False  # a text can be bold
    wide_pens: bool = False  # a line can have any width on paper
    wide_lines: bool = False  # a line can have any width in the drawing
    hollow_lines: bool = False  # and can be only the outline of that
    heights: bool = False  # every point can have a height, and solids can be meshes
    models: bool = False  # it's for solids, so they're better than the plan that a building has of them
    symbol_colours: bool = True  # what's in a symbol can have other colours than the rest of its layer
    even: bool = False  # a copy of a symbol can't be stretched more one way than the other
    nested: bool = True  # a symbol can have copies of others in it
    bare: bool = True  # an area can be without a line round it
    spacing: bool = False  # the lines of a hatch can be any distance apart
    ends: bool = False  # a line can have arrowheads
    several: bool = False  # an object can have more than one shape
    groups: bool = False  # an object can have others in it
    furthest: float = math.inf  # that a number can be from 0
    own_fills: bool = False  # its writer finds the colours of fills by itself
    keeps: object = None  # a function that says if a shape can stay as it is, for a format with some odd ones
    keeps_fill: object = None  # the same for a fill
    keeps_copy: object = None  # the same for a copy of a symbol, from what's in that and the place it goes
    dashes: int = 0  # how many dashes and gaps a line can have, if they can have any length on paper
    real_dashes: bool = False  # and they can have any length in the drawing too
    holes: bool = False  # an area can have several edges
    repeats: bool = False  # a line can have a symbol that goes along it
    rules: bool = False  # an area can have a fill with any `Rule`
    dimensions: tuple = ()  # the kinds of those that it has, in the words of `dimensions.KINDS`
    textures: object = None  # a function that says if a shape can be filled with its picture
    saved_views: bool = False  # it has places to look at a drawing from, with names
    about: tuple = ()  # which of the drawing's "title", "author" and "comment" it has
    areas_on_top: bool = False  # an area hides the lines and texts that come after it too


def simplify(original, limits, tolerance=None, same=(), facing=None):
    """A copy of a drawing that a format can hold, with notes on what was lost.

    The objects with the numbers in `same` are left alone, as they came from that format. `facing` is
    a place that turns it to be looked at, if that isn't the usual way.
    """
    original = repeats.shown(original)
    original = in_space(original) if limits.models else original
    original = original if same else in_order(original)
    original, count = textures.without(original, set(same), limits.textures)
    new = _Simplifier(original, limits, tolerance, set(same), facing).run()
    if count:
        new.note(textures.LOST, count=count)
    return new


def with_a_view(original):
    """A drawing on a sheet whose layers have the scale, with a view of that scale in the place of it.

    That's the same drawing, for programs that have one scale for the whole sheet.
    """
    scales = {layer.scale or 1 for layer in original.layers.values()}
    if not original.front or original.views or len(scales) != 1 or scales == {1}:
        return original
    if any(item.layer is None for item in original.objects):
        return original
    (scale,) = scales
    layers = {key: replace(layer, scale=None) for key, layer in original.layers.items()}
    objects = [replace(item, view=1) for item in original.objects]
    return replace(original, views={1: drawing.View(scale=scale)}, layers=layers, objects=objects)


def at_real_size(original):
    """A drawing whose sheet only has one flat view, of all there is, without that sheet. Its layers have the scale."""
    if not original.front or len(original.views) != 1:
        return original
    ((number, view),) = original.views.items()
    if view.size or view.turn or not view.open or view.unit not in ("", original.unit):
        return original
    layers = {key: replace(layer, scale=layer.scale or view.scale) for key, layer in original.layers.items()}
    objects = [_without_view(item, number) for item in original.objects]
    return replace(original, sheets=[], views={}, layers=layers, objects=objects)


def _without_view(item, number):
    """An object that doesn't say it's in a view that has gone, as nothing would show it."""
    children = [_without_view(child, number) for child in item.children]
    same = all(new is old for new, old in zip(children, item.children, strict=True))
    if same and item.view != number:
        return item
    return replace(item, view=None if item.view == number else item.view, children=children)


NOT_STROKES = kinds.Text, kinds.Dimension  # what has a pen, but isn't a line that can be wider


class _Simplifier:
    def __init__(self, original, limits, tolerance, same, facing):
        self.same = same
        self.facing = facing
        self.changed = []  # the objects that aren't the same
        self.known = {item.id: item for item in original.everything()}
        self.symbols = {item.id for item in original.symbols}
        self.deep = 0
        self.measured = False  # it's in a dimension that came apart
        self.old = original
        self.limits = limits
        self.new = replace(
            original, objects=[], symbols=[], layers={}, views={}, groups=[], notes=[], sheets=[], source=None
        )
        self.seen = list(original.walk())
        self.depth = any(map(has_depth, self.seen))
        # What's on a sheet is flat, however it was before.
        self.heights = limits.heights and self.depth and not (original.front and original.views)
        self.turn = way_to_face(original, self.seen) if self.depth and not self.heights else None
        self.size = self.unit_size()
        self.tolerance = tolerance
        self.blank = self.backgrounds() if limits.areas_on_top else set()
        self.next = max(self.known, default=0) + 1
        self.nearest = {}  # the numbers of the colours in the palette, by what they stand for
        self.numbers = {}  # of the new layers, by the old one's number and a colour

    def run(self):
        self.new.unit = self.limits.unit or self.old.unit
        if self.seen and self.new.unit and not self.limits.says_unit:
            self.note(f"unit-lost: {NO_UNIT}")
        self.across = self.extent()
        self.tolerance = self.tolerance or self.across / FINENESS or 1e-6
        known = self.old.views or any(layer.scale for layer in self.old.layers.values())
        known = known or any(found.scale for found in self.seen)
        # A drawing that doesn't say what scale it's at is taken to fit on a page.
        self.paper = 1 if known else max(1, self.across * drawing.UNITS.get(self.new.unit, 1) / PAGE)
        self.layers()
        # Without copies there's nothing to have symbols for, and what's in them mustn't be drawn by itself.
        symbols = (
            self.old.symbols if self.limits.keeps or kinds.Reference in self.limits.shapes else self.same_symbols()
        )
        measured = self.of_dimensions()
        unused = set() if self.limits.repeats else self.only_along_lines()
        for symbol in symbols:
            if symbol.id in unused:
                continue
            if symbol.id in self.same:
                self.new.symbols.append(symbol)
                continue
            self.measured = symbol.id in measured
            found = self.inside(symbol, kinds.Place(), None, in_symbol=True)
            self.measured = False
            if len(found) == 1 and found[0].id == symbol.id and found[0].children:
                found = found[0].children  # as the symbol isn't a group in itself too
            self.new.symbols.append(drawing.Object(symbol.id, symbol.word, name=symbol.name, children=found))
        shown = {view.same_as: view.open for view in self.old.views.values() if view.same_as is not None}
        for number, view in self.old.views.items():
            if view.same_as is None or not view.open:
                continue
            self.note("place-changed: What a window on the sheet cuts off is still there")
            for item in self.old.objects:
                if item.view == view.same_as:
                    self.new.objects += self.inside(replace(item, id=self.number(), view=number), None, None)
        for item in self.old.objects:
            if not shown.get(item.view) or self.old.views[item.view].open:
                self.new.objects += self.inside(item, None, None)
        self.leftovers()
        self.look_at()
        if self.limits.palette:
            self.new.palette = self.limits.palette
        self.new.paper = self.limits.paper or self.old.paper
        lost = [
            name for name in ("title", "author", "comment") if name not in self.limits.about and getattr(self.old, name)
        ]
        for name in lost:
            setattr(self.new, name, "")
            self.note(f"file-info: The drawing's {name} was left out")
        return self.new

    def look_at(self):
        """Put the saved views where things are now, for the formats that can have them."""
        old, self.new.saved_views, self.new.last_view = self.old, [], None
        if not self.limits.saved_views:
            if old.saved_views and not self.same:
                self.note("view-lost: Its saved views were left out")
            return
        unit = drawing.UNITS.get(self.new.unit, 1)
        for view in (*old.saved_views, old.last_view):
            if not view or not view.box:
                continue
            window = old.views.get(view.view)
            turn = view.turn or window and window.turn
            if turn and (turn.eye if self.heights else turn != (window and window.turn or self.turn)):
                self.note("view-lost: A saved view that looks another way was left out")
                continue
            box = tuple(length / unit for length in looking.at_size(old, view))
            new = drawing.SavedView(view.name, box, turn if self.heights else None)
            if view is old.last_view:
                self.new.last_view = new
            else:
                self.new.saved_views.append(new)

    def backgrounds(self):
        """The areas that can't be seen, as they're the colour of the paper and there's nothing behind them."""
        blank, needed, before = set(), set(), []
        for found in self.seen:
            shape = found.shape
            if isinstance(shape, kinds.Area) and len(blank) + len(needed) < MOST_BACKGROUNDS:
                fill = shape.fill
                rgb = self.old.rgb(fill.colour, found.layer, found.colour)
                plain = not (ruling.is_ruled(fill) or fill.dots or fill.back or fill.pattern)
                box = _box(_placed_corners(found))
                behind = any(other.view == found.view and _crosses(other, box) for other in before)
                empty = plain and rgb == self.old.paper and not behind
                (blank if empty else needed).add(id(shape))
                if empty:
                    continue
            before.append(found)
        return blank - needed

    def of_dimensions(self):
        """The symbols that are only the pictures of dimensions, which the format doesn't have."""
        pictures, others = set(), set()
        for item in self.known.values():
            apart = any(isinstance(shape, kinds.Dimension) and not self.has(shape) for shape in item.shapes)
            targets = {shape.target for shape in item.picture if isinstance(shape, kinds.Reference)}
            (pictures if apart else others).update(targets)
        return pictures - others

    def same_symbols(self):
        return [symbol for symbol in self.old.symbols if symbol.id in self.same]

    def only_along_lines(self):
        """The symbols that are only there for lines that have them, and not for copies."""
        shapes = [shape for item in self.known.values() for shape in (*item.shapes, *(item.drawn or ()))]
        found = {repeat.target for shape in shapes if (repeat := repeats.of(shape))}
        return found and found - {shape.target for shape in shapes if isinstance(shape, kinds.Reference)} - self.same

    def note(self, text, error=0):
        self.new.note(text, error)

    def unit_size(self):
        """How many of the new units there are in one of the old."""
        if not self.limits.unit or self.old.unit == self.limits.unit:
            return 1
        return drawing.UNITS.get(self.old.unit, 1) / drawing.UNITS[self.limits.unit]

    def extent(self):
        """Roughly how big the drawing is, in the new unit."""
        points = []
        for found in self.seen:
            size = self.zoom(found.view)
            points += [tuple(value * size for value in point) for point in _placed_corners(found)]
        points = [point[:2] for point in points if all(map(math.isfinite, point))]
        if not points:
            return 0
        xs, ys = zip(*points, strict=True)
        # A stray point doesn't make the rest any coarser.
        xs, ys = (sorted(values)[len(values) // 20 : len(values) - len(values) // 20] for values in (xs, ys))
        return max(xs[-1] - xs[0], ys[-1] - ys[0])

    def zoom(self, view):
        """How long something in a view that's 1 long gets."""
        view = self.old.views.get(view)
        if not view or not self.old.front or self.facing or self.heights:
            return self.size
        to = drawing.UNITS[self.limits.unit] if self.limits.unit else drawing.UNITS[self.old.front.unit]
        return drawing.UNITS.get(view.unit or self.old.unit, 1) / view.scale / to

    def layers(self):
        limits = self.limits
        if self.old.unit not in drawing.UNITS and limits.unit:
            self.note("unit-info: Nobody knows what unit it's in, so it's taken to be millimetres")
        used = {found.layer for found in self.old.walk(hidden=True)}
        kept = {number: layer for number, layer in self.old.layers.items() if number in used or not self.old.objects}
        first, last = limits.first_layer, limits.first_layer + limits.layers - 1
        names = set()
        for number, layer in self.old.layers.items():
            # The ones with nothing on them only stay if there's room.
            if number not in kept and max(self.old.layers) > last:
                continue
            if len(self.new.layers) >= limits.layers:
                self.note(
                    f"layer-changed: {limits.program} only has {limits.layers} layer{'s' * (limits.layers > 1)}, so some were put together"
                )
                self.numbers[number, None] = last
                continue
            free = next(place for place in range(first, last + 1) if place not in self.new.layers)
            new = number if first <= number <= last and number not in self.new.layers else free
            self.numbers[number, None] = new
            if layer.name and not limits.layer_name:
                self.note(f"layer-lost: {limits.program} doesn't have names for layers")
            name = self.name(layer.name, names) if limits.layer_name else ""
            self.new.layers[new] = replace(
                layer,
                number=new,
                name=name,
                colour=self.layer_colour(layer.colour),
                pen=layer.pen and self.at_size(layer.pen),
                visible=layer.visible or not limits.hides_layers,
            )
        if not self.new.layers:
            self.new.layers[first] = drawing.Layer(first, self.clearest())
        scales = {layer.scale for number, layer in kept.items() if layer.scale}
        if len(scales) > 1:
            self.note("layer-changed: Its layers have different scales, and everything is at its real size now")
        self.names = names

    def at_size(self, pen):
        """A pen whose lengths are in the new unit."""
        if pen.on_paper:
            return pen
        return replace(pen, width=pen.width * self.size, dashes=tuple(length * self.size for length in pen.dashes))

    def name(self, name, names):
        """A name that fits, and isn't the same as another."""
        most = self.limits.layer_name
        plain = self.letters(name)
        short = plain[:most]
        if short != plain:
            self.note(f"layer-lost: A layer's name was cut to {most} letters")
        number = 1
        while short and short in names:
            number += 1
            short = f"{plain[: most - len(str(number)) - 1]}-{number}"
        names.add(short)
        return short

    def letters(self, text):
        """The text with a question mark for each letter that the format lacks."""
        found = text.encode(self.limits.letters, "replace").decode(self.limits.letters)
        if found != text:
            self.note(f"text-lost: {self.limits.program} doesn't have some of the letters")
        return found

    def colour(self, colour):
        """The nearest colour that there is."""
        rgb = self.old.rgb(colour)
        paper = self.limits.paper
        if self.limits.palette and paper and rgb is None:
            return self.clearest()
        if not self.limits.palette:
            # It can have any colour, but it still has to show.
            if not paper or paper == self.old.paper or rgb not in (paper, self.old.paper):
                return colour
            self.note("colour-changed: Something has another colour, because the paper does")
            return kinds.Colour(rgb=paper if rgb == self.old.paper else self.clearest().rgb)
        if rgb is None:
            return kinds.Colour(0, self.limits.palette[0])
        if rgb not in self.nearest:
            places = range(len(self.limits.palette))
            self.nearest[rgb] = min(places, key=lambda place: distance(self.limits.palette[place], rgb))
        number = self.nearest[rgb]
        if colour.number in range(len(self.limits.palette)) and self.limits.palette[colour.number] == rgb:
            number = colour.number
        if paper and paper != self.old.paper and (rgb == self.old.paper or paper in (rgb, self.limits.palette[number])):
            # What didn't show still doesn't, and what did isn't lost.
            self.note("colour-changed: Something has another colour, because the paper does")
            if rgb != self.old.paper:
                return self.clearest()
            # Not every palette has the paper's own colour.
            number = min(range(len(self.limits.palette)), key=lambda place: distance(self.limits.palette[place], paper))
            return kinds.Colour(number, self.limits.palette[number])
        if self.limits.palette[number] != rgb:
            self.note("colour-changed: A colour became the nearest one there is")
        return kinds.Colour(number, self.limits.palette[number])

    def line_colour(self, colour):
        """The nearest colour that there is, unless that hides a line that could be seen."""
        near, rgb = self.colour(colour), self.old.rgb(colour)
        paper = self.limits.paper or self.old.paper
        hidden = self.limits.palette and near.rgb and distance(near.rgb, paper) <= FAINT
        if hidden and rgb and distance(rgb, self.old.paper) > FAINT:
            return self.clearest()
        return near

    def layer_colour(self, colour):
        """The nearest colour for a layer, which has to show if there are only lines to put on it."""
        return self.colour(colour) if kinds.Area in self.limits.shapes else self.line_colour(colour)

    def clearest(self):
        """The colour that shows up best on the paper."""
        palette = self.limits.palette or ((0, 0, 0), (255, 255, 255))
        paper = self.limits.paper or self.old.paper
        number = max(range(len(palette)), key=lambda place: distance(palette[place], paper))
        return kinds.Colour(number, palette[number])

    def layer_for(self, layer, colour):
        """The layer to put something on. If only layers can have colours, there can be another for each colour."""
        plain = self.numbers.get((layer, None), next(iter(self.new.layers)))
        if colour is None or colour.by or self.limits.own_colours:
            return plain
        near = self.layer_colour(colour)
        if self.new.layers[plain].colour.rgb == near.rgb:
            return plain
        if (layer, near.number) not in self.numbers:
            first = self.limits.first_layer
            numbers = range(first, first + self.limits.layers)
            free = next((number for number in numbers if number not in self.new.layers), None)
            if free is None:
                self.note("layer-changed: There's no layer left for some of the colours")
                return plain
            name = self.name(f"{self.new.layers[plain].name[: self.limits.layer_name - 3]}-{near.number}", self.names)
            self.new.layers[free] = replace(self.new.layers[plain], number=free, name=name, colour=near)
            self.numbers[layer, near.number] = free
            self.note("layer-changed: A layer was split, because each can only have one colour")
        return self.numbers[layer, near.number]

    def where(self, item, view):
        """What moves a view's own places to where they are on the sheet, or changes the unit."""
        found = self.old.views.get(view)
        if self.facing or self.heights:
            place = self.facing or kinds.Place()
        elif self.turn or found and found.turn:
            place = (found and found.turn) or self.turn
        else:
            place = kinds.Place()
        size = self.size
        if found and self.old.front:
            sheet = drawing.UNITS[self.old.front.unit]
            zoom = drawing.UNITS.get(found.unit or self.old.unit, 1) / found.scale / sheet
            to = sheet / drawing.UNITS[self.limits.unit] if self.limits.unit else 1
            origin = tuple(
                (start * zoom + corner) * to for start, corner in zip(found.origin, found.corner, strict=True)
            )
            if found.scale != 1:
                self.note("scale-info: What's in a view is the size that it is on the sheet")
            return place.inside(kinds.Place.at(origin, (zoom * to, zoom * to)))
        return place.inside(kinds.Place((0, 0, 0), (size, 0, 0), (0, size, 0), (0, 0, size)))

    def inside(self, item, place, layer, in_symbol=False, view=None, scale=None, copied=False):
        """What an object and everything in it become."""
        if item.id in self.same and not copied:
            return [item]
        self.changed.append(item)
        layer = layer if item.layer is None else item.layer
        view = view if item.view is None else item.view
        scale = scale or item.scale
        if not item.visible or view in self.old.views and not self.old.views[view].open:
            self.note("object-lost: Something hidden was left out")
            return []
        if place is None:
            place = self.where(item, view)
        elif in_symbol and place == kinds.Place():
            place = kinds.Place((0, 0, 0), (self.size, 0, 0), (0, self.size, 0), (0, 0, self.size))
        if item.place and not copied:
            place = item.place.inside(place)
        real = self.real_size(layer, scale, view)
        found, together = [], []
        picture = self.best(item)
        # A dimension that came apart doesn't need the points that it was measured from.
        measured, self.measured = self.measured, self.measured or _came_apart(item, picture)
        for shape in picture:
            if self.measured and isinstance(shape, kinds.Marker):
                continue
            if id(shape) in self.blank:
                if shape.pen is None:
                    continue
                shape = kinds.Lines([_ring(edge, self.tolerance, shape.open) for edge in shape.boundaries], shape.pen)
            number = layer if shape.layer is None else shape.layer
            if not self.limits.hides_layers and number in self.old.layers and not self.old.layers[number].visible:
                self.note("object-lost: Something hidden was left out")
                continue
            for part in self.shape(shape, place, number, real, view, in_symbol):
                # If only layers have colours, even something that isn't on any needs one.
                bare = number is None and self.limits.own_colours
                on = None if bare else self.layer_for(number, _colour_of(part))
                if isinstance(shape, kinds.Reference) and not isinstance(part, kinds.Reference):
                    on = part.layer  # which has been worked out already
                part = replace(part, layer=None)
                if self.limits.several:
                    together.append(replace(part, layer=on))
                    continue
                known = not found and len(item.picture) == 1
                found.append(drawing.Object(item.id if known else self.number(), item.word, on, shapes=[part]))
        self.measured = measured
        if together:
            on = together[0].layer
            together = [replace(part, layer=None if part.layer == on else part.layer) for part in together]
            found.append(drawing.Object(item.id, item.word, on, shapes=together))
        inner = [part for child in item.children for part in self.inside(child, place, layer, in_symbol, view, scale)]
        if self.limits.groups and inner:
            for part in found:
                part.id = self.number()
            on = self.numbers.get((layer, None))
            return [drawing.Object(item.id, item.word, on, name=item.name, children=found + inner)]
        found += inner
        if item.children and not in_symbol and not copied:
            self.note("group-changed: A group or part came apart")
        return found

    def number(self):
        self.next += 1
        return self.next - 1

    def real_size(self, layer, scale, view):
        """How long a millimetre on the paper is, in the old unit."""
        found = self.old.layers.get(layer)
        view = self.old.views.get(view)
        scale = scale or found and found.scale or view and view.scale or self.paper
        return scale / drawing.UNITS.get(view and view.unit or self.old.unit, 1)

    def best(self, item):
        """What an object is if the format has that, or what the program drew for it."""
        if item.drawn is not None and not self.depth and (item.trade or any(map(is_deep, item.shapes))):
            # It's on a plan, and how it looks from the side isn't.
            return item.drawn
        odd = (kinds.Dimension, kinds.Reference, ruling.Hatch)
        for shape in item.shapes:
            missing = isinstance(shape, kinds.Reference) and shape.target not in self.known and not self.built_in(shape)
            if isinstance(shape, odd) and not self.has(shape) or missing:
                if isinstance(shape, kinds.Dimension):
                    self.note("dimension-changed: A dimension became lines and text")
                return item.picture
            pen = None if isinstance(shape, kinds.Area) else getattr(shape, "pen", None)
            if item.drawn is not None and pen and pen.repeat and not self.limits.repeats:
                self.note("line-changed: A line with a symbol along it came apart")
                return item.drawn
            named = pen and pen.name and not pen.dashes and not pen.dots
            named = named and not (self.limits.keeps and self.limits.keeps(pen))
            if item.drawn and (named or getattr(shape, "along", None)):
                self.note("line-changed: A line or text with a style of its own came apart")
                return item.drawn
            if item.drawn and isinstance(shape, kinds.Area) and self.only_named(shape.fill):
                self.note("fill-changed: Hatching became lines")
                return item.drawn
        return item.shapes or item.picture if item.picture else []

    def only_named(self, fill):
        """Whether all that's known of a fill is the name of a pattern that the format doesn't have."""
        known = ruling.is_ruled(fill) or fill.dots or fill.shade or fill.cover != 1
        kept = self.limits.keeps_fill and self.limits.keeps_fill(fill)
        named = [other.pattern for other in self.limits.fills]
        return bool(fill.pattern) and not known and not kept and fill.pattern not in named

    def built_in(self, shape):
        """Whether a reference is to a symbol that the format always has."""
        return shape.target is None and bool(self.limits.keeps and self.limits.keeps(shape))

    def has(self, shape):
        """Whether the format has shapes like this one."""
        if isinstance(shape, kinds.Dimension) and isinstance(shape.style, kinds.DimensionStyle):
            return shape.kind in self.limits.dimensions
        return type(shape) in self.limits.shapes or bool(self.limits.keeps and self.limits.keeps(shape))

    def shape(self, shape, place, layer, real, view, in_symbol):
        """The shapes to use in place of one, which can be itself."""
        if isinstance(shape, kinds.Reference):
            yield from self.reference(shape, place, layer, view, in_symbol)
            return
        if isinstance(shape, SOLIDS) and self.heights:
            yield self.solid(shape, place, real)
            return
        if isinstance(shape, SOLIDS):
            self.note("solid-changed: A solid became the lines of its edges")
            lines = mesh(shape, self.tolerance / (max(place.scale) or 1)).edges
            pen = shape.pen or kinds.Pen(colour=shape.fill.colour if shape.fill else kinds.BY_LAYER)
            shape = kinds.Lines(lines, pen)
        elif self.depth and not place.level and isinstance(shape, kinds.Text):
            self.note("text-changed: A text that was turned in space was put on the flat")
        for part in self.simple(shape, real):
            moved = curves.moved(part, place, self.tolerance)
            if self.heights and not place.level and isinstance(moved, kinds.Text):
                moved = _flat(moved)
            yield from self.fit(moved if self.heights else _flat(moved), max(place.scale) or 1, real)

    def solid(self, shape, place, real):
        """The faces of a solid, where it goes."""
        if not isinstance(shape, Mesh):
            self.note("solid-changed: A solid became a mesh")
        found = curves.moved(mesh(shape, self.tolerance / (max(place.scale) or 1)), place, self.tolerance)
        fill = found.fill and self.fill(found.fill)
        pen = found.pen and self.pen(found.pen, (max(place.scale) or 1) * real)
        return replace(found, pen=pen, fill=fill)

    def colours_in(self, item, deep=0):
        """The colours of everything in a symbol, where the layer's own is one of them."""
        found = set()
        for shape in item.picture if deep < drawing.DEEPEST else []:
            if isinstance(shape, kinds.Reference) and shape.target in self.known:
                found |= self.colours_in(self.known[shape.target], deep + 1)
                continue
            looks = getattr(shape, "pen", None), getattr(shape, "fill", None)
            found |= {kinds.BY_LAYER if look.colour.by else look.colour for look in looks if look}
        for child in item.children:
            found |= self.colours_in(child, deep + 1)
        return found

    def reference(self, shape, place, layer, view, in_symbol):
        where = shape.place.inside(place)
        target = self.known.get(shape.target)
        if self.built_in(shape):
            yield replace(shape, place=where)
            return
        if target is None:
            self.note("symbol-lost: A symbol that isn't in the file was left out")
            return
        colours = self.colours_in(target)
        kept = kinds.Reference in self.limits.shapes and (self.limits.nested or not in_symbol)
        kept = kept and (self.limits.symbol_colours or len(colours) < 2)
        # Something that's level can be higher up, if there are heights.
        flat = where.flat or self.heights and where.level and not any(where.z[:2]) and where.z[2] > 0
        fits = where.even if self.limits.even else where.square
        if kept and shape.target in self.symbols and flat and fits and not self.turn:
            # The symbol has been scaled already, so this place mustn't do it again.
            size = 1 / self.size
            axes = (tuple(length * size for length in axis) for axis in (where.x, where.y, where.z))
            there = kinds.Place(where.origin, *axes)
            kept = not self.limits.keeps_copy or self.limits.keeps_copy(target, there)
        else:
            kept = False
        if kept:
            colour = kinds.BY_LAYER
            if colours and not self.limits.symbol_colours:
                colour = next(iter(colours))
            elif self.limits.own_colours and self.limits.symbol_colours:
                colour = shape.colour if shape.colour.by else self.colour(shape.colour)
            yield replace(shape, place=there, colour=colour)
            return
        self.note("symbol-changed: A copy of a symbol became loose shapes")
        self.deep += 1
        if self.deep < drawing.DEEPEST:
            for item in _every(self.inside(target, where, layer, in_symbol, view, copied=True)):
                yield from (
                    replace(part, layer=item.layer if part.layer is None else part.layer) for part in item.shapes
                )
        self.deep -= 1

    def simple(self, shape, real):
        """The shape in parts, if it's of a kind that's more than one thing."""
        if isinstance(shape, kinds.Table):
            self.note("line-changed: A table became lines and text")
            return [part for piece in parts.table(shape) for part in self.simple(piece, real)]
        if isinstance(shape, kinds.Dimension) and not self.has(shape):
            return [part for piece in dimensions.in_parts(shape, 2.5 * real) for part in self.simple(piece, real)]
        if isinstance(shape, kinds.Lines) and kinds.Lines not in self.limits.shapes:
            return [kinds.Line(points, shape.pen, layer=shape.layer) for points in shape.lines if len(points) > 1]
        if isinstance(shape, kinds.Area) and not self.limits.rules and not ruling.is_on_paper(shape.fill):
            flat = [[point[:2] for point in edge] for edge in curves.boundaries(shape, self.tolerance) if len(edge) > 2]
            pieces = ruling.as_hatches(shape, flat, self.dot_size())
            return [part for piece in pieces for part in self.simple(piece, real)]
        if isinstance(shape, ruling.Hatch) and ruling.Hatch not in self.limits.shapes:
            self.note("fill-changed: Hatching became lines")
            return self.simple(kinds.Lines(curves.strokes(shape, self.tolerance), shape.pen, layer=shape.layer), real)
        if isinstance(shape, ruling.Hatch):
            edges = [self.edge(edge) for edge in shape.boundaries]
            same = all(new is old for new, old in zip(edges, shape.boundaries, strict=True))
            return [shape if same else replace(shape, boundaries=edges)]
        if isinstance(shape, kinds.Line) and shape.hidden:
            return [replace(part, hidden=[]) for part in _with_gaps(shape)]
        ends = self.limits.ends and self.has(shape)
        if isinstance(shape, (kinds.Line, kinds.Arc)) and any(shape.ends) and not ends:
            return [replace(shape, ends=("", ""), end_sizes=(0, 0)), *parts.line_ends(shape, real)]
        if isinstance(shape, kinds.Guide) and kinds.Guide not in self.limits.shapes:
            self.note("line-lost: A guide line was left out, as it isn't a part of the drawing")
            return []
        if isinstance(shape, kinds.Marker) and kinds.Marker not in self.limits.shapes:
            self.note("marker-lost: A mark for the screen was left out")
            return []
        if isinstance(shape, kinds.Text):
            return self.text(shape, real)
        return [shape]

    def text(self, shape, real):
        limits = self.limits
        if shape.on_paper:
            sizes = shape.height * real, shape.width * real, shape.length * real
            shape = replace(shape, height=sizes[0], width=sizes[1], length=sizes[2], on_paper=False)
        if shape.angle and not limits.turned_text:
            self.note("text-changed: A text was made level")
            shape = replace(shape, angle=0)
        elif limits.turned_text is not True and shape.angle:
            turn = math.degrees(shape.angle) % 360
            near = min((*limits.turned_text, 360), key=lambda angle: abs(angle - turn))
            if abs(near - turn) > 0.01:
                self.note("text-changed: A text has the nearest angle there is")
                shape = replace(shape, angle=math.radians(near % 360))
        if shape.along:
            self.note("text-changed: Text along a curve became single letters")
            return parts.text_along(shape, self.tolerance)
        slant, mirrored = shape.slant, shape.mirrored and limits.mirrored_text
        if limits.slants is not True:
            slant = min(limits.slants, key=lambda slant: abs(slant - shape.slant))
        if abs(slant - shape.slant) > 1e-6 or mirrored != shape.mirrored:
            self.note(
                f"text-changed: A text {'has the nearest' if slant else 'lost its'} slant, or was the wrong way round"
            )
        shape = replace(shape, slant=slant, mirrored=mirrored)
        found = []
        if shape.underlined and not limits.underlines:
            found = parts.underlines(shape)
            shape = replace(shape, underlined=False)
        if shape.bold and not limits.bold:
            self.note("text-changed: A bold text became an ordinary one")
            shape = replace(shape, bold=False)
        lines = shape.text.splitlines()
        if shape.length and limits.length_of:
            # The letters of the format have other widths.
            longest = max((limits.length_of(self.letters(line)) for line in lines), default=0)
            shape = replace(shape, width=shape.length / (longest or 1))
        together = limits.line_spacing is True or (
            limits.line_spacing and math.isclose(limits.line_spacing, shape.line_spacing, rel_tol=0.01)
        )
        if len(lines) > 1 and together and shape.align in limits.aligns and max(map(len, lines)) <= limits.text:
            return [*found, replace(shape, text="\n".join(map(self.letters, lines)))]
        if len(lines) > 1:
            self.note("text-changed: A text with several lines became several texts")
        for number, line in enumerate(lines):
            line = self.letters(line)
            down = number * shape.line_spacing * shape.height * (-1 if shape.mirrored else 1)
            along = 0
            if shape.align not in limits.aligns:
                along = limits.length_of(line) * shape.width * (-0.5 if shape.align == "centre" else -1)
            pieces = [line[start : start + limits.text] for start in range(0, len(line), limits.text)]
            if len(pieces) > 1:
                self.note(f"text-changed: A text with more than {limits.text} letters was cut up")
            for piece in pieces:
                cos, sin = math.cos(shape.angle), math.sin(shape.angle)
                x, y = shape.position[:2]
                position = x + along * cos + down * sin, y + along * sin - down * cos, *shape.position[2:]
                align = shape.align if shape.align in limits.aligns else "left"
                length = limits.length_of(piece) * shape.width if limits.length_of else 0
                found.append(replace(shape, position=position, text=piece, align=align, length=length))
                along += limits.length_of(piece) * shape.width if limits.length_of else 0
        return found

    def fit(self, shape, size, real):
        """Something flat, as shapes that the format has."""
        limits = self.limits
        if isinstance(shape, kinds.Area):
            yield from self.area(shape, size, real)
            return
        if isinstance(shape, kinds.Guide):
            yield shape
            return
        if isinstance(shape, kinds.Picture):
            if self.has(shape):
                yield shape
                return
            self.note("picture-lost: A picture became only a frame")
            shape = shape.frame
        pen = getattr(shape, "pen", None)
        on_paper = limits.wide_pens and pen and pen.on_paper
        if (
            limits.wide_lines
            and not on_paper
            and pen
            and pen.width
            and (pen.filled or limits.hollow_lines)
            and not isinstance(shape, NOT_STROKES)
        ):
            across = pen.width * (real * size if pen.on_paper else 1)
            shape = replace(
                shape,
                pen=replace(
                    self.pen(replace(pen, width=0), real * size), width=across, round=pen.round, filled=pen.filled
                ),
            )
            if limits.keeps and limits.keeps(shape):
                yield shape
                return
            for points in curves.strokes(shape, self.tolerance):
                yield from self.line(kinds.Line(points, shape.pen, layer=shape.layer))
            return
        wide = pen and pen.width and not on_paper
        if wide and not isinstance(shape, NOT_STROKES):
            across = pen.width * (real * size if pen.on_paper else 1)
            round_to = self.tolerance if pen.round else 0
            edges = [geometry.widen(points, across, round_to) for points in curves.strokes(shape, self.tolerance)]
            thin = kinds.Pen(colour=pen.colour)
            if any(pen.dashes) or any(pen.dots):
                self.note("dash-lost: A wide line lost its dashes")
            for edge in filter(None, edges):
                if pen.filled:
                    yield from self.area(
                        kinds.Area([edge[:-1]], kinds.Fill(pen.colour), thin, layer=shape.layer), size, real
                    )
                else:
                    yield kinds.Line(edge[:-1], self.pen(thin, real * size), True, layer=shape.layer)
            return
        if pen:
            shape = replace(shape, pen=self.pen(pen, real * size))
        if limits.keeps and limits.keeps(shape):
            yield shape
            return
        if isinstance(shape, kinds.Dimension):
            if self.has(shape):
                yield shape
                return
            # It was one that the format has until it got another size.
            self.note("dimension-changed: A dimension became lines and text")
            for piece in dimensions.in_parts(shape, 2.5 * real * size):
                for part in self.simple(piece, real):
                    yield from self.fit(part, size, real)
            return
        if isinstance(shape, kinds.Bezier) and shape.degree == limits.degree and kinds.Bezier in limits.shapes:
            for start in range(0, len(shape.points) - shape.degree, shape.degree):
                yield replace(shape, points=shape.points[start : start + shape.degree + 1])
            return
        if type(shape) in limits.shapes and not isinstance(shape, kinds.Bezier):
            turned = isinstance(shape, kinds.Ellipse) and shape.angle and abs(shape.end - shape.start) < math.tau
            if isinstance(shape, kinds.Line):
                yield from self.line(shape)
                return
            if not turned or limits.turned_arcs:
                yield shape
                return
        if isinstance(shape, kinds.Arc) and kinds.Ellipse in limits.shapes:
            radii = shape.radius, shape.radius
            yield kinds.Ellipse(shape.centre, radii, 0, shape.start, shape.end, shape.pen, layer=shape.layer)
            return
        if isinstance(shape, kinds.Outline):
            for part in shape.parts:
                yield from self.fit(replace(part, pen=pen, layer=shape.layer), size, real)
            if shape.closed:
                ends = (
                    curves.flatten(shape.parts[0], self.tolerance)[0],
                    curves.flatten(shape.parts[-1], self.tolerance)[-1],
                )
                if math.dist(*ends) > self.tolerance:
                    yield from self.line(kinds.Line(list(ends[::-1]), shape.pen, layer=shape.layer))
            return
        if isinstance(shape, curves.CURVES):
            self.note("curve-changed: A curve became short lines", self.tolerance)
            yield from self.line(kinds.Line(curves.flatten(shape, self.tolerance), shape.pen, layer=shape.layer))
            return
        self.note(f"object-lost: A {type(shape).__name__.lower()} was left out")

    def line(self, shape):
        points = shape.points
        most = self.limits.points
        if len(points) < 2:
            return
        if len(points) + shape.closed <= most:
            yield shape
            return
        self.note(f"line-changed: A line with more than {most} points was cut up")
        points = curves.flatten(shape, self.tolerance)
        for start in range(0, len(points) - 1, most - 1):
            yield replace(shape, points=points[start : start + most], closed=False)

    def ruled(self, area, size, real):
        """Lines all over an area, for a format that can't fill one."""
        fill, dot = area.fill, self.dot_size()
        edges = [edge for edge in curves.boundaries(area, self.tolerance) if len(edge) > 2]
        if not edges:
            return
        thin = kinds.Pen(colour=fill.colour)
        lines, pen = [], area.pen
        if ruling.is_ruled(fill):
            for angle, spacing in ruling.pairs(fill):
                lines += geometry.hatch_lines(edges, spacing * dot, angle, geometry.MOST_CORNERS)
            if ruling.marks(fill):
                lines += geometry.repeated_marks(edges, ruling.marks(fill), dot, geometry.MOST_CORNERS)
        elif self.old.rgb(fill.colour) == self.old.paper:
            self.note("fill-info: An area that's the colour of the paper doesn't hide what's behind it")
        else:
            spacing = DOT * dot / (0.5 if fill.shade else fill.cover or 1)
            lines = geometry.hatch_lines(edges, spacing, 0, geometry.MOST_CORNERS)
            pen = pen or thin
            if self.limits.wide_pens and spacing == DOT * dot:
                # Lines this thick don't have gaps between them.
                thin = replace(thin, width=DOT, on_paper=True)
        if lines:
            self.note("fill-changed: A filled area became lines")
        for points in lines:
            yield kinds.Line(list(points), self.pen(thin, real * size), layer=area.layer)
        for edge in area.boundaries if pen else []:
            if isinstance(edge, list):
                edge = kinds.Line(edge, pen, not area.open)
            yield from self.fit(replace(edge, pen=pen, layer=area.layer), size, real)

    def area(self, shape, size=1, real=1):
        ruled = self.limits.fills and all(ruling.is_ruled(fill) for fill in self.limits.fills)
        ruled = ruled and not (self.limits.keeps_fill and self.limits.keeps_fill(shape.fill))
        hatched = ruling.is_ruled(shape.fill)
        if hatched and self.limits.fills and not (self.limits.keeps_fill and self.limits.keeps_fill(shape.fill)):
            # A solid area or some dots would be nothing like it.
            ruled = not any(ruling.is_ruled(fill) for fill in self.limits.fills)
            hatched = not ruled
        if kinds.Area not in self.limits.shapes or ruled and not hatched:
            yield from self.ruled(shape, size, real)
            return
        if shape.pen and self.apart(shape):
            # The line around it needs its own object.
            yield from self.area(replace(shape, pen=None), size, real)
            for edge in shape.boundaries:
                if isinstance(edge, list):
                    edge = kinds.Line(edge, shape.pen, not shape.open)
                yield from self.fit(replace(edge, pen=shape.pen, layer=shape.layer), size, real)
            return
        fill = self.fill(shape.fill)
        pen = shape.pen and self.pen(shape.pen, real * size)
        boundaries = shape.boundaries
        if len(boundaries) > 1 and self.limits.holes:
            boundaries = [self.edge(edge) for edge in boundaries]
        elif len(boundaries) > 1:
            if shape.rule == "windings":
                self.note("fill-info: An area with overlaps may have holes where they are")
            if pen:
                for boundary in boundaries:
                    if isinstance(boundary, list):
                        yield from self.line(kinds.Line(boundary, pen, not shape.open, layer=shape.layer))
                    else:
                        yield from self.fit(replace(boundary, pen=shape.pen, layer=shape.layer), size, real)
            groups = geometry.separate(curves.boundaries(shape, self.tolerance))
            boundaries, pen = [geometry.join_holes(group) for group in groups], None
        elif boundaries:
            boundaries = [self.edge(boundaries[0])]
        whole = self.limits.holes
        if any(isinstance(points, list) and len(points) + 1 > self.limits.points for points in boundaries):
            whole = False
            self.note("fill-changed: An area with too many corners was cut up")
            if pen:
                for boundary in boundaries:
                    if isinstance(boundary, list):
                        yield from self.line(kinds.Line(boundary, pen, not shape.open, layer=shape.layer))
                    else:
                        yield replace(boundary, pen=pen, layer=shape.layer)
                pen = None
            if len(boundaries) > 1:
                groups = geometry.separate(curves.boundaries(replace(shape, boundaries=boundaries), self.tolerance))
                boundaries = [geometry.join_holes(group) for group in groups]
            boundaries = [part for points in boundaries for part in geometry.cut_up(points, self.limits.points - 1)]
        if pen is None and not self.limits.bare:
            pen = kinds.Pen(self.limits.weights[0])
            if fill.cover < 1 or ruling.spacing(fill):
                self.note("fill-changed: An area has a thin line round it, as it can't be without one")
        boundaries = [edge for edge in boundaries if not isinstance(edge, list) or len(edge) > 2]
        for group in [boundaries] if whole and boundaries else [[edge] for edge in boundaries]:
            yield replace(shape, boundaries=group, fill=fill, pen=pen, rule="overlaps")

    def edge(self, edge):
        """The edge of an area, as its corners if the format doesn't have what it's made of."""
        if isinstance(edge, kinds.Line):
            return list(edge.points)
        if isinstance(edge, list) or self.limits.keeps and self.limits.keeps(edge):
            return edge
        simple = type(edge) in self.limits.shapes and not isinstance(edge, kinds.Bezier)
        if isinstance(edge, kinds.Bezier):
            simple = edge.degree == self.limits.degree and len(edge.points) == edge.degree + 1
        if isinstance(edge, kinds.Ellipse) and edge.angle and abs(edge.end - edge.start) < math.tau:
            simple = simple and self.limits.turned_arcs
        if simple:
            return edge
        self.note("curve-changed: A curve became short lines", self.tolerance)
        points = curves.flatten(edge, self.tolerance)
        return points[:-1] if math.dist(points[0], points[-1]) < 1e-12 else points

    def apart(self, area):
        """Whether the line around an area can't be part of it."""
        pen, fill = area.pen, area.fill
        if pen.width and not (self.limits.wide_pens and pen.on_paper):
            return True
        return not self.limits.own_colours and self.old.rgb(pen.colour) != self.old.rgb(fill.colour)

    def pen(self, pen, millimetre):
        """The nearest pen that there is, where a millimetre on the paper is this long."""
        limits = self.limits
        weight = pen.weight
        dashes = pen.dashes or tuple(dots * DOT * self.dot_size() for dots in pen.dots)
        if pen.dashes and pen.on_paper:
            dashes = tuple(length * millimetre for length in dashes)
        near = min(limits.weights, key=lambda dots: abs(dots - weight))
        if near != weight:
            self.note("width-changed: A line has the nearest width there is")
        width = pen.width if limits.wide_pens and pen.on_paper else 0
        if limits.in_dots:
            dots = self.dots(pen, dashes) if any(dashes) else ()
            # Without colours of its own, it still needs this one to find its layer.
            plain = pen.colour.by or not limits.own_colours
            colour = pen.colour if plain else self.line_colour(pen.colour)
            kept = pen.name if limits.keeps and limits.keeps(pen) else ""
            if pen.name and not kept:
                self.note(f"dash-changed: The line style {pen.name} isn't in the file")
            return kinds.Pen(
                near, dots=dots, width=width, on_paper=bool(width), inside=pen.inside, colour=colour, name=kept
            )
        if pen.dots and not pen.dashes and pen.dots in limits.dotted:
            colour = pen.colour if limits.own_colours or not pen.colour.by else kinds.BY_LAYER
            colour = self.line_colour(colour) if limits.own_colours and not colour.by else colour
            return kinds.Pen(near, pen.dots, width, on_paper=bool(width), inside=pen.inside, colour=colour)
        free = any(dashes) and len(dashes) <= limits.dashes
        real = free and limits.real_dashes and pen.dashes and not pen.on_paper
        style = dashes if any(dashes) else ()
        if free and not real:
            style = tuple(length / millimetre for length in dashes)
        elif style and not free and limits.styles is not None:
            style = nearest_style(dashes, limits.styles)
        if not free and style != dashes and any(dashes):
            short = _best_size(dashes, style) if style else 0
            exact = style and len(style) == len(dashes)
            exact = exact and all(
                math.isclose(a, b * short, abs_tol=1e-9 * short) for a, b in zip(dashes, style, strict=True)
            )
            if not exact:
                self.note("dash-changed: A line has the nearest style there is")
            style = tuple(length * short for length in style) if not exact else dashes
        if pen.name and not (limits.keeps and limits.keeps(pen)):
            self.note(f"dash-changed: The line style {pen.name} isn't in the file")
        colour = pen.colour if limits.own_colours or not pen.colour.by else kinds.BY_LAYER
        if limits.own_colours and not colour.by:
            colour = self.line_colour(colour)
        return kinds.Pen(
            near,
            inside=pen.inside,
            round=pen.round and bool(width),
            width=width,
            on_paper=bool(width) or bool(free and not real),
            dashes=style,
            colour=colour,
            name=pen.name,
            repeat=pen.repeat if limits.repeats else None,
        )

    def dots(self, pen, dashes):
        """The nearest style, for a format whose styles are in dots."""
        dots = pen.dots
        if not dots:
            size = DOT * (1 if pen.on_paper else self.dot_size())
            dots = tuple(length / size for length in dashes)
        near = nearest_style(dots, self.limits.styles, sized=True)
        if near != dots:
            self.note("dash-changed: A line has the nearest style there is")
        return near

    def dot_size(self):
        """How long a millimetre on paper is in the new unit, for a drawing that's all at one scale."""
        scales = [layer.scale for layer in self.old.layers.values() if layer.scale]
        paper = self.across * drawing.UNITS.get(self.new.unit, 1) / PAGE
        return (scales[0] if scales else max(1, paper)) / drawing.UNITS.get(self.new.unit, 1)

    def fill(self, fill):
        """The nearest fill that there is."""
        if fill.texture:
            # Its colour is only a tint, so it can be the colour of the paper.
            near = self.fill(replace(fill, texture=None, colour=kinds.BY_LAYER))
            return replace(near, texture=fill.texture, colour=fill.colour)
        if not self.limits.fills and (self.limits.own_fills or not self.limits.own_colours):
            return fill
        if not self.limits.fills or self.limits.keeps_fill and self.limits.keeps_fill(fill):
            colour, back = (look if not look or look.by else self.colour(look) for look in (fill.colour, fill.back))
            rules = tuple(
                replace(rule, pen=replace(rule.pen, colour=self.colour(rule.pen.colour)))
                if rule.pen and not rule.pen.colour.by
                else rule
                for rule in fill.rules
            )
            return replace(fill, colour=colour, back=back, rules=rules)
        plain = _plain_fill(replace(fill, shade="", cover=0.5) if fill.shade else fill)
        # A pattern whose background is the same colour as its dots would only be a solid area.
        rgb = fill.colour.rgb
        wanted = ruling.spacing(fill) if self.limits.spacing else 0
        if wanted:
            plain = ruling.spaced(plain, 1)
        fills = [one for one in self.limits.fills if not (one.cover < 1 and one.back and rgb and one.back.rgb == rgb)]
        known = [_plain_fill(ruling.spaced(one, 1) if wanted else one) for one in fills]
        near, same = min(zip(fills, known, strict=True), key=lambda pair: _fill_apart(plain, pair[1]))
        near = ruling.spaced(near, wanted) if wanted else near
        if same != plain:
            self.note("fill-changed: An area has the nearest fill there is")
        elif near.back and fill.back and not self.limits.own_colours and near.back.rgb != fill.back.rgb:
            self.note("colour-changed: The background of a pattern has another colour")
        if not self.limits.own_colours:
            return replace(near, colour=fill.colour)
        near = replace(near, colour=fill.colour if fill.colour.by else self.colour(fill.colour))
        if self.limits.palette and near.back:
            near = replace(near, back=self.colour(fill.back or kinds.Colour(rgb=self.old.paper)))
        return near

    def leftovers(self):
        old = self.old
        lost = {
            "object-lost: Things written about an object were left out": any(item.attributes for item in self.changed),
            "object-lost: How an object was made was left out": any(item.recipe for item in self.changed),
            "object-lost: What an object belongs with was left out": any(item.relations for item in self.changed),
            "group-lost: The groups were left out": bool(old.groups),
            "layer-lost: The order of the layers or colours was left out": bool(old.layer_order or old.colour_order),
        }
        for text, happened in lost.items():
            if happened:
                self.note(text)
        self.new.layer_lists = {}
        self.new.layer_order, self.new.colour_order = [], []
        for item in self.new.everything():
            for shape in item.shapes:
                if any(abs(value) > self.limits.furthest for point in _corners(shape) for value in point[:2]):
                    raise drawing.FormatError(f"Something is too far away for {self.limits.program}")


def _placed_corners(found):
    """The corners of a shape where it's seen."""
    shape = found.shape
    if isinstance(shape, SOLIDS):
        shape = kinds.Marker("", mesh(shape, math.inf).points)
    points = _corners(shape)
    return [found.place.point(point) for point in points] if found.place else points


def _every(objects):
    """The objects, and all that are in them."""
    for item in objects:
        yield item
        yield from _every(item.children)


def _corners(shape):
    """Points that show roughly how far a shape goes."""
    if isinstance(shape, list):
        return shape
    if isinstance(shape, (kinds.Arc, kinds.Ellipse)):
        reach = shape.radius if isinstance(shape, kinds.Arc) else max(shape.radii)
        (x, y), more = shape.centre[:2], shape.centre[2:]
        return [(x - reach, y - reach, *more), (x + reach, y + reach, *more)]
    if isinstance(shape, kinds.Conic):
        return [shape.start, shape.corner, shape.end]
    if isinstance(shape, kinds.Picture):
        return shape.corners
    if isinstance(shape, kinds.Reference):
        return [shape.place.origin[:2]]
    if isinstance(shape, kinds.Guide):
        return []
    found = getattr(shape, "places", None)
    if found is not None:
        return found
    if hasattr(shape, "position"):
        return [shape.position]
    several = getattr(shape, "lines", None) or getattr(shape, "boundaries", None) or getattr(shape, "parts", [])
    return [point for part in several for point in _corners(part)]


def _flat(shape):
    """A shape without any heights."""
    if isinstance(shape, list):
        return [point[:2] for point in shape]
    if isinstance(shape, dict):
        return {name: point[:2] for name, point in shape.items()}
    if isinstance(shape, kinds.Picture):
        origin, x, y = ((*part[:2], 0) for part in (shape.place.origin, shape.place.x, shape.place.y))
        return replace(shape, place=kinds.Place(origin, x, y))
    changes = {}
    for name in ("centre", "position", "start", "corner", "end"):
        if isinstance(value := getattr(shape, name, None), tuple):
            changes[name] = value[:2]
    if hasattr(shape, "points"):
        changes["points"] = _flat(shape.points)
    if isinstance(shape, kinds.Lines):
        changes["lines"] = [_flat(line) for line in shape.lines]
    if hasattr(shape, "boundaries"):
        changes["boundaries"] = [_flat(boundary) for boundary in shape.boundaries]
    if hasattr(shape, "parts"):
        changes["parts"] = [_flat(part) for part in shape.parts]
    return replace(shape, **changes)


def _colour_of(shape):
    if isinstance(shape, kinds.Reference):
        return shape.colour
    look = getattr(shape, "fill", None) or getattr(shape, "pen", None)
    return look.colour if look else None


def _box(points):
    """The left, bottom, right and top of some points, or None if there aren't any."""
    if not points:
        return None
    xs, ys = [point[0] for point in points], [point[1] for point in points]
    return min(xs), min(ys), max(xs), max(ys)


def _overlap(one, other):
    """Whether two boxes have any of the paper in common, and not only an edge."""
    return bool(one) and one[0] < other[2] and other[0] < one[2] and one[1] < other[3] and other[1] < one[3]


def _crosses(found, box):
    """Whether any of a shape is in a box, and not only along its edge."""
    shape = found.shape
    if isinstance(shape, kinds.Marker) or not box:
        return False
    if not _overlap(_box(_placed_corners(found)), box):
        return False
    if isinstance(shape, kinds.Lines):
        lines = shape.lines
    elif isinstance(
        shape, (kinds.Line, kinds.Arc, kinds.Ellipse, kinds.Outline, kinds.Spline, kinds.Bezier, kinds.BSpline)
    ):
        lines = [list(curves.flatten(shape, max(box[2] - box[0], box[3] - box[1]) / 100))]
    else:
        return True
    if found.place:
        lines = [[found.place.point(point) for point in line] for line in lines]
    edge = min(box[2] - box[0], box[3] - box[1]) / 1000
    inner = box[0] + edge, box[1] + edge, box[2] - edge, box[3] - edge
    return any(geometry.clip_line([point[:2] for point in line], inner) for line in lines)


def _ring(edge, tolerance, is_open):
    points = list(curves.flatten(edge, tolerance))
    return points if is_open or points[0] == points[-1] else [*points, points[0]]


def _came_apart(item, picture):
    """Whether these shapes are in place of a dimension."""
    return picture is not item.shapes and any(isinstance(shape, kinds.Dimension) for shape in item.shapes)


def _with_gaps(line):
    """The pieces of a line between its hidden parts, which each have two ends on it."""
    points = curves.flatten(line, 0)
    starts = [0]
    for a, b in itertools.pairwise(points):
        starts.append(starts[-1] + math.dist(a, b))

    def along(point):
        best = min(range(len(points) - 1), key=lambda place: _off(point, points[place], points[place + 1]))
        return starts[best] + math.dist(points[best], point)

    gaps = sorted(sorted(map(along, pair)) for pair in line.hidden)
    place, kept = 0, []
    for start, end in gaps:
        if start > place:
            kept.append((place, start))
        place = max(place, end)
    if place < starts[-1]:
        kept.append((place, starts[-1]))
    return [replace(line, points=_part(points, starts, *ends), closed=False) for ends in kept]


def _part(points, starts, first, last):
    def at(distance):
        for place in range(len(points) - 1):
            if distance <= starts[place + 1]:
                share = (distance - starts[place]) / ((starts[place + 1] - starts[place]) or 1)
                return tuple(p + (q - p) * share for p, q in zip(points[place], points[place + 1], strict=True))
        return points[-1]

    between = [point for point, start in zip(points, starts, strict=True) if first < start < last]
    return [at(first), *between, at(last)]


def _off(point, a, b):
    return math.dist(a, point) + math.dist(point, b) - math.dist(a, b)


def _best_size(dashes, style):
    """How big a style has to be for its whole pattern to be as long as some dashes."""
    return sum(dashes) / sum(style) * (len(style) / len(dashes) if len(dashes) > len(style) else 1)


def nearest_style(dashes, styles, sized=False):
    """The style that looks most like some dashes, where their size can matter too."""
    whole = sum(dashes)

    def apart(style):
        size = 0.1 * abs(math.log(sum(style) / whole)) if sized else 0
        if len(style) != len(dashes):
            return 1 + abs(len(style) - len(dashes)) + size
        return sum(abs(a / whole - b / sum(style)) for a, b in zip(dashes, style, strict=True)) + size

    return min((style for style in styles if style), key=apart, default=())


def _plain_fill(fill):
    """A fill without its own colours, or how it takes the light."""
    return replace(fill, shine=None, colour=kinds.BY_LAYER, back=kinds.BY_LAYER if fill.back else None)


def _fill_apart(one, other):
    if one == other:
        return 0
    (lines, marks), (others, short) = ((ruling.pairs(fill), ruling.marks(fill)) for fill in (one, other))
    if bool(lines) != bool(others):
        return 100
    if lines:
        turn = sum(abs(math.sin(a[0] - b[0])) for a, b in zip(lines, others, strict=False))
        turn += 0.5 * (marks != short)
        return turn + 5 * abs(len(lines) - len(others)) + 0.1 * (one.pattern != other.pattern)
    if marks or short:
        return 100 if bool(marks) != bool(short) else 1
    if one.dots and one.dots == other.dots:
        return 0.5 * (bool(one.back) != bool(other.back))
    apart = abs(one.cover - other.cover) + 0.01 * (one.dots != other.dots) + 0.5 * (bool(one.back) != bool(other.back))
    return apart + (0 if one.pattern == other.pattern else 0.05 if not other.pattern else 0.3)
