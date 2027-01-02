"""What a drawing is made of, whichever program it came from.

A drawing is a tree of objects, and each of them is in it once. An object has shapes, or
other objects in it, or both. Symbols are kept beside the tree, and a `Reference` puts a
copy of one somewhere. `Drawing.walk` follows all of that, and gives the shapes that
there are to see.
"""

from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError
from oldcad.model.shapes import BY_LAYER, Colour, Numbers, Pen, Place, Reference, Shape

UNITS = {"mm": 1, "cm": 10, "m": 1000, "km": 1e6, "in": 25.4, "ft": 304.8, "yd": 914.4, "mi": 1609344}  # in millimetres
MOST_SEEN = 500000  # shapes in a drawing, when every copy of a symbol is counted
LEVELS = ("info", "changed", "lost")  # of notes
ABOUT = ("building", "colour", "curve", "dash", "dimension", "file", "fill", "font", "group", "layer", "line", "marker",
         "name", "object", "order", "picture", "place", "scale", "sheet", "solid", "symbol", "text", "unit", "view", "width")  # fmt: skip
DEEPEST = 100  # symbols inside symbols


@dataclass
class Step:
    """One thing that was done to make an object, such as "extrude" or "cut"."""

    kind: str
    objects: list = field(default_factory=list)  # the numbers of the ones it was done with
    values: dict = field(default_factory=dict)


@dataclass
class Attribute:
    """Something written about an object, which isn't drawn."""

    value: object
    kind: str = ""  # what sort of value, such as "length" or "price", if the program says
    unit: str = ""


@dataclass
class Relation:
    """Other objects that this one belongs with."""

    kind: str  # "children", "equals" or "parents"
    number: int  # what the program calls the reason for it
    ids: list


@dataclass
class Object:
    """Something in the drawing.

    `shapes` is what it is. `drawn` is the finished lines and areas that the program made
    from that and kept in the file. It's None if the file was saved without them, and
    empty if the program had nothing to draw. `worked_out` says that oldcad made `drawn`,
    as the file only has what's needed to make it. `exact` says that the shapes alone give
    the same picture as `drawn` does, only smoother.
    """

    id: int
    word: str = ""  # what the program calls it, such as "filled pie" or "ditto"
    layer: int | None = None  # None is the layer of whatever it's in
    view: int | None = None
    shapes: list = field(default_factory=list)
    drawn: list | None = None
    exact: bool = False
    worked_out: bool = False
    visible: bool = True
    depth: int = 0
    name: str = ""
    children: list = field(default_factory=list)  # which are only in this object, and move with it
    place: Place | None = None  # which moves its shapes and children
    scale: float | None = None  # how many times smaller it is on paper, if it has its own
    recipe: list = field(default_factory=list)  # the steps that made it
    attributes: dict = field(default_factory=dict)
    relations: list = field(default_factory=list)
    trade: object = None  # what it is in a trade, such as `oldcad.model.buildings.Wall`
    source: object = field(default=None, repr=False)  # what the program's own reader gave

    @property
    def kind(self):
        """What it is, in one of the words in `oldcad.model.kinds.KINDS`. It's empty if there's nothing in it."""
        from oldcad.model import kinds

        return kinds.of_object(self)

    @property
    def picture(self):
        """The shapes to draw it from."""
        return self.shapes if self.exact or self.drawn is None else self.drawn


@dataclass
class Constraint:
    """Something that has to stay true about some objects, such as "parallel" or "length"."""

    kind: str
    objects: list  # their numbers
    value: float | None = None  # if it's a size, in the drawing's unit or as an angle
    source: object = field(default=None, repr=False)


@dataclass
class Group:
    """Objects that are picked up together. They can be in other groups too, and it doesn't move them."""

    name: str
    members: list  # their numbers


@dataclass
class Layer:
    number: int
    colour: Colour
    name: str = ""
    visible: bool = True  # when the program opens the drawing
    was_visible: bool = True  # when it was saved
    scale: float | None = None  # how many times smaller it is on paper, if it has its own
    locked: bool = False  # what's on it can't be changed
    printed: bool = True
    pen: Pen | None = None  # that the lines which are `by_layer` have


@dataclass
class Sheet:
    """A piece of paper. What's on it is in the views that have its place in `Drawing.sheets`."""

    name: str
    size: tuple
    unit: str


@dataclass
class View:
    """A window on the drawing, which has a place on the sheet."""

    name: str = ""
    size: tuple | None = None  # in its own unit, or None for all there is
    unit: str = ""  # that its objects are in, if it's not the drawing's
    scale: float = 1  # how many times smaller things are on the sheet, so 100 is 1:100
    origin: tuple = (0, 0)  # where (0, 0) is, from the bottom left corner
    corner: tuple = (0, 0)  # where the bottom left corner is on the sheet, in the sheet's unit
    ratio: float = 1  # the scale as it's written
    open: bool = True
    turn: Place | None = None  # how the model is turned to face you, and where you are if that matters
    same_as: int | None = None  # another view, if this is one more window on what's in that
    sheet: int = 0  # the place of its sheet in `Drawing.sheets`
    of_drawing: bool = False  # it's a window on the drawing itself, which is the objects that aren't in any view


@dataclass
class SavedView:
    """Somewhere to look at a drawing from, which the file has but which isn't a part of the drawing."""

    name: str = ""
    box: tuple | None = None  # the left, bottom, right and top of what shows, after it's turned. None is everything
    turn: Place | None = None  # which way to look, if it isn't the way that its `View` does or the plan
    view: int | None = None  # the number of the `View` whose places the box is in, or None for the drawing's own
    sheet: int | None = None  # the place of a sheet, if the box is in its unit, from its bottom left corner


@dataclass
class Note:
    """Something to know about a drawing that was read or written, which is mostly what isn't the same as it was.

    `code` is what it's about and what happened to that, such as "text-lost". It can be given in front of the text:
    "text-lost: Some letters were left out". What happened is one of `LEVELS`:

    - "info": nothing changed, but it's good to know
    - "changed": it's still there, but isn't the same
    - "lost": it's gone, or isn't shown
    """

    text: str
    count: int = 1
    error: float = 0  # how far from its right place anything is, at most
    code: str = ""

    def __post_init__(self):
        code, colon, text = self.text.partition(": ")
        if colon and code.partition("-")[2] in LEVELS:
            self.code, self.text = code, text

    @property
    def about(self):
        """What it's about, which is one of `ABOUT`."""
        return self.code.partition("-")[0]

    @property
    def level(self):
        return self.code.partition("-")[2]

    def __str__(self):
        times = f" ({self.count} times)" if self.count > 1 else ""
        return f"{self.text}{times}" + (f", up to {self.error:.3g} away" if self.error else "")


@dataclass
class Seen:
    """A shape as it's seen, which can be many times for one in a symbol."""

    shape: Shape
    object: Object  # which has the shape in it
    layer: int | None
    view: int | None
    place: Place | None = None  # where to move the shape to, if it isn't there already
    scale: float | None = None  # from the object or what it's in
    colour: Colour = BY_LAYER  # for anything that takes its symbol's colour
    path: tuple = ()  # the objects and references that it's in, from the outside to its own object


def _is_bare(item):
    """Whether there's something in an object that isn't in any view."""
    return item.view is None and (bool(item.picture) or any(map(_is_bare, item.children)))


@dataclass
class Drawing:
    program: str = ""
    objects: list = field(default_factory=list)  # in the order to draw them
    unit: str = ""  # of every place and size that isn't on paper. It's empty if nobody knows
    paper: tuple = (255, 255, 255)  # its colour
    up: str = "z"  # which way is up in a model: "y" if the program starts with it seen from the front
    sheets: list = field(default_factory=list)
    in_front: int | None = 0  # the place in them of the one that shows, or None for the drawing itself
    layers: dict = field(default_factory=dict)
    layer_lists: dict = field(default_factory=dict)  # names for choices of layers, with their numbers
    views: dict = field(default_factory=dict)
    saved_views: list = field(default_factory=list)  # each a `SavedView` with a name
    last_view: SavedView | None = None  # what was on the screen when it was saved
    symbols: list = field(default_factory=list)  # objects that are only seen where a reference puts them
    groups: list = field(default_factory=list)
    palette: tuple = ()
    layer_order: list = field(default_factory=list)  # the lowest first, if it wins over the order of the objects
    colour_order: list = field(default_factory=list)  # the same for the numbers of colours
    title: str = ""
    author: str = ""
    comment: str = ""
    is_library: bool = False  # the file is only there for its symbols
    dimension_styles: dict = field(default_factory=dict)  # each a `DimensionStyle`, by its name
    numbers: Numbers | None = None  # how the program shows sizes, if the file says
    materials: dict = field(default_factory=dict)  # each a `Fill`, by its name
    constraints: list = field(default_factory=list)
    models: list = field(default_factory=list)  # any others in the same file, each a `Drawing`
    notes: list = field(default_factory=list)
    format: str = field(default="", compare=False)  # the name of the one it was read from, such as "draftchoice"
    problem: str = ""  # why some of it is missing, if the file was damaged
    source: object = field(default=None, repr=False)
    _last: tuple = field(default=(), init=False, repr=False, compare=False)

    @property
    def front(self):
        """The sheet that shows, which is the first unless the file says another, or None for the drawing itself.

        It can be set to one of `sheets`, its name or its place in them, or to None.
        """
        known = self.in_front is not None and 0 <= self.in_front < len(self.sheets)
        return self.sheets[self.in_front] if known else None

    @front.setter
    def front(self, sheet):
        self.in_front = self.sheet_number(sheet)

    def sheet_number(self, sheet):
        """The place of a sheet in `sheets`, from the sheet itself, its name or its place. It's None for None."""
        if sheet is None:
            return None
        for number, other in enumerate(self.sheets):
            if other is sheet or number == sheet or isinstance(sheet, str) and other.name == sheet:
                return number
        for number, other in enumerate(self.sheets):
            if other == sheet:
                return number  # as it can be from another copy of the drawing
        raise ValueError(f"The drawing has no sheet {getattr(sheet, 'name', sheet)}")

    def on(self, sheet):
        """The same drawing with another sheet in front, or the drawing itself for None."""
        return replace(self, in_front=self.sheet_number(sheet))

    @property
    def millimetres(self):
        """The size of the sheet in front in millimetres, if there is one."""
        if self.front is None:
            return None
        return tuple(length * UNITS[self.front.unit] for length in self.front.size)

    @property
    def has_model(self):
        """Whether there's something in the drawing itself, which is the objects that aren't in any view.

        If a drawing has one sheet and no views, they're on that sheet.
        """
        apart = len(self.sheets) > 1 or self.in_front is None or self.views
        return bool(self.sheets and apart) and any(map(_is_bare, self.objects))

    def _number(self):
        """A number that no object has. They're only all looked at again if something else put objects in."""
        there = len(self.objects), len(self.symbols)
        last = self._last[1] if self._last[:1] == (there,) else max((item.id for item in self.everything()), default=0)
        return last + 1

    def _put(self, item, where):
        where.append(item)
        self._last = (len(self.objects), len(self.symbols)), item.id
        return item

    def layer(self, name="", colour=None, **more):
        """A new layer, to give to `add`. The colour is its red, green and blue, or a `Colour`."""
        colour = colour if isinstance(colour, Colour) else Colour(rgb=colour and tuple(colour))
        number = max(self.layers, default=0) + 1
        self.layers[number] = Layer(number, colour, name or str(number), **more)
        return self.layers[number]

    def add_sheet(self, name, size, unit="mm"):
        """A new sheet of paper, to give to `add_view` and `add`."""
        self._keep_on_paper()
        self.sheets.append(Sheet(name, tuple(size), unit))
        self._paper(self.sheets[-1])  # so that the drawing itself isn't on it
        return self.sheets[-1]

    def _keep_on_paper(self):
        """Give the only sheet a window on what's on it, before there are other things there."""
        if len(self.sheets) == 1 and not self.views and self.in_front == 0 and any(map(_is_bare, self.objects)):
            scale = next((layer.scale for layer in self.layers.values() if layer.scale), 1)
            self.add_view(0, scale)

    def add_view(self, sheet, scale=1, corner=(0, 0), size=None, of_drawing=True, **more):
        """A window on the drawing itself, with its bottom left corner at a place on a sheet.

        It can be `of_drawing=False`, for only what's put in it by `add`. Anything else that a `View` has can be
        given too, such as its `origin`.
        """
        of_drawing = of_drawing and more.get("same_as") is None
        place = self.sheet_number(sheet)
        new = View(size=size, scale=scale, corner=corner, sheet=place, of_drawing=of_drawing, **more)
        self.views[max(self.views, default=0) + 1] = new
        return new

    def _paper(self, sheet):
        """The number of the view with what's on the paper itself, which is as big as the sheet."""
        place = self.sheet_number(sheet)
        new = View(unit=self.sheets[place].unit, sheet=place)
        for number, view in self.views.items():
            if replace(view, name="") == new:
                return number
        number = max(self.views, default=0) + 1
        self.views[number] = new
        return number

    def add(self, *shapes, layer=None, inside=None, view=None, sheet=None, **more):
        """Put an object with some shapes in the drawing, or `inside` another one, and return it.

        Without any shapes it's a group to put others in. `view` is one of the drawing's or its number, and puts it
        in there. `sheet` puts it on the paper itself, in the sheet's own unit. Anything else that an `Object` has
        can be given too.
        """
        number = layer.number if isinstance(layer, Layer) else layer
        if isinstance(view, View):
            view = next(key for key, other in self.views.items() if other is view)
        if sheet is not None:
            self._keep_on_paper()
            view = self._paper(sheet)
        item = Object(self._number(), layer=number, shapes=list(shapes), view=view, **more)
        return self._put(item, self.objects if inside is None else inside.children)

    def symbol(self, name, *shapes, **more):
        """A new symbol, which is only seen where a `copy` of it is."""
        return self._put(Object(self._number(), name=name, shapes=list(shapes), **more), self.symbols)

    def copy(self, symbol, position, scale=1, angle=0, **more):
        """Put a copy of a symbol, or of any object, somewhere."""
        scale = scale if isinstance(scale, tuple) else (scale, scale)
        return self.add(Reference(symbol.name, Place.at(position, scale, angle), symbol.id), **more)

    def find(self, *wanted, layer=None, hidden=False):
        """The shapes that there are to see, each where it's seen and with its layer's number.

        With several sheets it's only what's on the one in front, as in a picture. `on` puts another one there, and
        `everything` has all the objects.

        `wanted` is classes, such as `Text`, and `layer` is the name or number of one, or a `Layer`.
        """
        from oldcad.shared import extent

        some = []
        for found in self.walk(hidden):
            on = self.layers.get(found.layer)
            if layer is not None and layer not in (found.layer, on, on and on.name):
                continue
            if not wanted or isinstance(found.shape, wanted):
                some.append(found)
        yield from extent.settled(self, some)

    def extent(self):
        """The lowest and the highest corner of what there is to see, or None if there isn't anything.

        With several sheets it's only of the one in front.
        """
        from oldcad.shared import extent

        return extent.corners(self)

    def note(self, text, error=0, count=1):
        """Write down something that's not as it was. The same thing again is only counted.

        The text starts with what it's about, as a `Note` says. Or it's a note from another drawing.
        """
        new = replace(text) if isinstance(text, Note) else Note(text, count, error)
        for note in self.notes:
            if note.text == new.text:
                note.count += new.count
                note.error = max(note.error, new.error)
                return
        self.notes.append(new)

    def everything(self):
        """Every object once, on any sheet, including the ones in symbols and in other objects."""
        left = [*reversed(self.objects), *reversed(self.symbols)]
        while left:
            item = left.pop()
            yield item
            left += reversed(item.children)

    def rgb(self, colour, layer=None, symbol=BY_LAYER):
        """The red, green and blue of a colour, for something on a layer and in a symbol. It's None if nobody knows."""
        if colour.by == "symbol":
            colour = symbol
        if colour.by:
            colour = self.layers[layer].colour if layer in self.layers else Colour()
        if colour.rgb is None and colour.number is not None and 0 <= colour.number < len(self.palette):
            return self.palette[colour.number]
        return colour.rgb

    def walk(self, hidden=False):
        """Every shape that there is to see, in the order to draw them. Or that there could be, with the hidden ones.

        With several sheets it's only what's on the one in front.
        """
        seen = self._walks(hidden)
        if self.layer_order or self.colour_order:
            layers = {number: place for place, number in enumerate(self.layer_order)}
            colours = {number: place for place, number in enumerate(self.colour_order)}

            def height(found):
                colour = getattr(found.shape, "fill", None) or getattr(found.shape, "pen", None)
                colour = colour.colour if colour else found.colour
                colour = found.colour if colour.by == "symbol" else colour
                if colour.by and found.layer in self.layers:
                    colour = self.layers[found.layer].colour
                return layers.get(found.layer, -1), colours.get(colour.number, -1)

            seen = sorted(seen, key=height)
        return seen

    def _walks(self, hidden):
        """The windows on what's somewhere else, and then everything else, such as what's on the paper itself."""
        here = self.views_in_front()
        itself = self.front is None or not self.has_model

        def wanted(view):
            return itself if view is None else view in here or view not in self.views

        for number in here:
            view = self.views[number]
            if view.same_as is not None:
                yield from self._walk(hidden, {view.same_as, number}.__contains__, number)
            elif view.of_drawing and self.front:
                yield from self._walk(hidden, lambda found: found is None, number)
        yield from self._walk(hidden, wanted)

    def views_in_front(self):
        """The views that are on the sheet in front, by their numbers, or all of them if there's no paper."""
        if not self.sheets:
            return self.views
        return {number: view for number, view in self.views.items() if self.front and view.sheet == self.in_front}

    def _walk(self, hidden, wanted, window=None):
        """Every shape in some views, or what a window shows of those."""
        known = {item.id: item for item in self.everything()}
        left = [(item, None, None, None, None, BY_LAYER, 0, ()) for item in reversed(self.objects)]
        count = 0
        while left:
            item, outer, layer, view, scale, colour, deep, path = left.pop()
            path = (*path, item)
            layer = layer if item.layer is None else item.layer
            view = view if item.view is None else item.view
            scale = scale if item.scale is None else item.scale
            if window is not None and item.view == window:
                continue  # as it has been already
            if window is None or view != window:
                if not wanted(view):
                    left += [
                        (child, outer, layer, view, scale, colour, deep, path)
                        for child in reversed(item.children)
                        if view is None
                    ]
                    continue
                view = view if window is None else window
            if window is not None and self.views[window].of_drawing:
                scale = self.views[window].scale
            shown = view is None or view in self.views and self.views[view].open
            if not hidden and not (item.visible and shown):
                continue
            place = outer
            if item.place:
                place = item.place.inside(outer) if outer else item.place
            inside = []
            for shape in item.picture:
                number = layer if shape.layer is None else shape.layer
                if not hidden and number in self.layers and not self.layers[number].visible:
                    continue
                count += 1
                if count > MOST_SEEN:
                    raise FormatError("The drawing has too many copies of its symbols")
                target = known.get(shape.target) if isinstance(shape, Reference) else None
                if target is None or deep >= DEEPEST:
                    yield Seen(shape, item, number, view, place, scale, colour, path)
                    continue
                where = shape.place.inside(place) if place else shape.place
                own = colour if shape.colour.by == "symbol" else shape.colour
                if own.by and number in self.layers:
                    own = self.layers[number].colour
                # An object that's already somewhere is copied from where its shapes are, before it's moved.
                copy = replace(target, place=None, visible=True, view=None)
                inside.append((copy, where, number, view, scale, own, deep + 1, (*path, shape)))
            left += [(child, place, layer, view, scale, colour, deep, path) for child in reversed(item.children)]
            left += reversed(inside)
