"""How a drawing of DynaCADD is set up: its sheet, its layers, types of line and colours, and its four views.

That's in the `.DWG` beside the `.DPT` with the drawing's objects. Everything has a fixed place in it, which is a bit
different on each computer.
"""

import itertools
import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError
from oldcad.formats.dynacadd import document as raw

UNITS = {1: "in", 2: "ft", 3: "yd", 4: "mi", 5: "mm", 6: "cm", 7: "m", 8: "km"}
INCHES = {"in": 1, "ft": 12, "yd": 36, "mi": 63360, "mm": 1 / 25.4, "cm": 1 / 2.54, "m": 1000 / 25.4, "km": 1e6 / 25.4}
LAYERS, STYLES, COLOURS, PLANES = 256, 64, 16, 16
DOTS = 64  # the longest pattern of a line
VIEW_NAME, PLANE_NAME, STYLE_NAME, LAYER_NAME = 9, 9, 32, 18


@dataclass
class Layer:
    name: str = ""
    locked: bool = False
    shown: bool = True
    colour: int = 1
    style: int = 0
    weight: int = 0


@dataclass
class Style:
    """A type of line. Its pattern has a + for each dot and a space for each dot that's left out."""

    name: str = ""
    scale: float = 1.0
    pattern: str = ""


@dataclass
class Window:
    """One of the four views of what's in space."""

    plane: int  # the number of the plane that it was turned to
    box: tuple  # its left, bottom, right and top on the sheet
    origin: tuple  # where the middle of space is on the sheet
    zoom: float = 1.0
    angles: tuple = (0.0, 0.0, 0.0)  # about z, x and y
    scale: float = 1.0
    scroll: tuple = (0.0, 0.0)


@dataclass
class Settings:
    """All lengths are in the drawing's unit."""

    unit: int = 1
    scale: float = 1.0  # how much bigger things are on the sheet
    width: float = 0.0
    height: float = 0.0
    line_scale: float = 1.0
    origin: tuple = (0.0, 0.0)
    by_layer: tuple = (False, False, False)  # whether the colour, the type of line and the weight are the layer's
    layers: dict = field(default_factory=dict)
    styles: dict = field(default_factory=dict)
    colours: dict = field(default_factory=dict)  # each part of them up to 1000
    windows: list = field(default_factory=lambda: [None] * raw.VIEWS)
    planes: list = field(default_factory=list)
    images: list = field(default_factory=list)
    last: tuple | None = None  # the part of the sheet that was on the screen
    unknown: int = 0  # objects that were passed over

    @property
    def unit_name(self):
        return UNITS.get(self.unit, "in")

    @property
    def inch(self):
        """How long an inch is in the drawing's unit."""
        return 1 / INCHES[self.unit_name]

    def style(self, index):
        return self.styles.get(index) or Style()


SHAPE = 329 / 501  # how high the drawing window of the Atari's screen is, for each of its width
ZOOMS = 10  # the last ones, which go round and round
SIZES = {21262: "atari", 21166: "atari", 19704: "amiga", 19608: "amiga"}  # some have no table of colours
# Where things start on the Atari, and how much earlier that is on the Amiga.
PLACES = {
    "plane": (38, 0), "box": (46, 0), "zoom": (238, 0), "angles": (270, 0), "scale": (366, 0), "scroll": (398, 0),
    "on": (462, 0), "plane names": (470, 4), "plane angles": (624, 4), "plane moves": (1032, 4),
    "image names": (1440, 4), "images": (1584, 4), "origin": (2096, 4), "unit": (2220, 20), "size": (2222, 20),
    "drawing scale": (2238, 20), "window": (2246, 20), "zooms": (2278, 20), "zoom count": (2598, 24),
    "inch": (2602, 24), "active": (2746, 38), "line scale": (2844, 54), "styles": (2852, 54),
    "layer names": (13732, 54), "locked": (18340, 54), "shown": (18596, 54), "looks": (18852, 54),
    "colours": (19622, 54),
}  # fmt: skip
STYLE = 170  # bytes, for the name, the number of dashes and gaps, how long they are together, each of them and then a
# 1 for each that's a dash
RUNS, DASHED, STYLE_SCALE = 34, 98, 162
# What else is in a new one, which has to do with the menus and how the program is set up.
OTHERS = {
    0: "00c8", 2116: "0001", 2152: "0003", 2164: "000f", 2184: "3faeb851eb851eb83fbeb851eb851eb83fd0", 2208: "3fd0",
    2216: "00010001", 2600: "0001", 2610: "00010001", 2620: "0001000100010001", 2634: "0001", 2654: "000100040004",
    2678: "000100040004000100000001000000003fd93264c993264d3fd1a3468d1a3469", 2726: "0001", 2738: "0082002c027d017b",
    2752: "000100010001", 2770: "00780001", 2778: "3ff0", 2786: "3ff0", 2794: "3ff0", 2810: "3fd0", 2818: "3ff0",
    2826: "3ff0", 2842: "0001", 21160: "000f01010101",
}  # fmt: skip
SCALES = 2638, 2646, 2662, 2670  # other places with the scale of the drawing
PENS = 21166, "0048009000d8" * 16  # the widths of pens


def is_settings(data):
    return len(data) in SIZES and data[:2] in (b"\0\xc8", b"\2\4", b"20")


class Layout:
    """Gets things from the places that they have on one of the computers, or puts them there."""

    def __init__(self, data):
        self.data = data
        self.amiga = SIZES[len(data)] == "amiga"
        self.encoding = "latin-1" if self.amiga else "atarist"
        self.coloured = len(data) in (21262, 19704)

    def at(self, name, index=0, size=0):
        place, earlier = PLACES[name]
        return place - earlier * self.amiga + index * size

    def get(self, form, name, index=0, more=0):
        form = struct.Struct(">" + form)
        return form.unpack_from(self.data, self.at(name, index, form.size) + more)

    def put(self, form, name, *values, index=0, more=0):
        """Put something in its place, unless that's what is there already but for the last figure."""
        form = struct.Struct(">" + form)
        start = self.at(name, index, form.size) + more
        if "d" not in form.format or any(
            not math.isclose(value, was, rel_tol=1e-12)
            for value, was in zip(values, form.unpack_from(self.data, start), strict=True)
        ):
            form.pack_into(self.data, start, *values)

    def text(self, name, index, size, step=0):
        start = self.at(name, index, step or size)
        return raw.decode(bytes(self.data[start : start + size]).split(b"\0")[0], self.encoding)

    def put_text(self, name, index, size, text, step=0):
        if text != self.text(name, index, size, step):
            start = self.at(name, index, step or size)
            self.data[start : start + size] = raw.encode(text, self.encoding)[: size - 1].ljust(size, b"\0")


def read(data):
    """The settings in a `.DWG`, and the part of the drawing that was on the screen."""
    if not is_settings(data):
        raise FormatError("The .DWG beside it isn't from DynaCADD 2")
    here, new = Layout(data), Settings()
    (new.unit,), (new.width, new.height) = here.get("H", "unit"), here.get("2d", "size")
    (new.scale,), (new.line_scale,), origin = (
        here.get("d", "drawing scale"),
        here.get("d", "line scale"),
        here.get("2d", "origin"),
    )
    values = [new.width, new.height, new.scale, new.line_scale, *origin]
    if new.unit not in UNITS or not all(abs(value) < raw.FURTHEST for value in values) or not new.scale > 0:
        raise FormatError("The .DWG beside it is damaged")
    inch = new.inch

    def lengths(values):
        return tuple(raw.clean(value * inch) for value in values)

    (new.width, new.height), new.origin = lengths((new.width, new.height)), lengths(origin)
    for index in range(LAYERS):
        look = (here.get("B", "looks", index, more)[0] for more in (0, LAYERS, 2 * LAYERS))
        (locked,), (shown,) = here.get("B", "locked", index), here.get("B", "shown", index)
        new.layers[index] = Layer(here.text("layer names", index, LAYER_NAME), bool(locked), bool(shown), *look)
    for index in range(STYLES):
        start = here.at("styles", index, STYLE)
        count = min(data[start + RUNS - 2], DOTS)
        runs, dashed = (data[start + place : start + place + count] for place in (RUNS, DASHED))
        pattern = "".join(" +"[bool(dash)] * run for run, dash in zip(runs, dashed, strict=True))[:DOTS]
        (scale,) = struct.unpack_from(">d", data, start + STYLE_SCALE)
        if pattern:
            name = here.text("styles", index, STYLE_NAME, STYLE)
            new.styles[index] = Style(name, scale if 0 < scale < raw.FURTHEST else 1.0, pattern)
    if here.coloured:
        for index in range(COLOURS):
            if here.amiga:
                (value,) = here.get("H", "colours", index)
                new.colours[index] = tuple((value >> shift & 15) * 1000 // 15 for shift in (8, 4, 0))
            else:
                new.colours[index] = tuple(min(value, 1000) for value in here.get("3H", "colours", index))
    for index in range(raw.VIEWS):
        box, (zoom,), (scale,) = (
            here.get("6d", "box", index),
            here.get("d", "zoom", index),
            here.get("d", "scale", index),
        )
        angles, scroll, (plane,) = (
            here.get("3d", "angles", index),
            here.get("2d", "scroll", index),
            here.get("H", "plane", index),
        )
        (on,) = here.get("B" if here.amiga else "H", "on", index)
        if not on or not all(abs(value) < raw.FURTHEST for value in (*box, zoom, scale, *angles, *scroll)):
            continue
        box = lengths(box)
        new.windows[index] = Window(plane, box[:4], box[4:], zoom, angles, scale, lengths(scroll))
    for index in range(PLANES):
        if name := here.text("plane names", index, PLANE_NAME):
            angles, move = here.get("3d", "plane angles", index), here.get("3d", "plane moves", index)
            new.planes.append((index, name, angles, lengths(move)))
        if name := here.text("image names", index, PLANE_NAME):
            new.images.append((index, name, lengths(here.get("4d", "images", index))))
    box = here.get("4d", "window")
    if all(abs(value) < raw.FURTHEST for value in box) and box[0] < box[2] and box[1] < box[3]:
        new.last = lengths(value / new.scale for value in box)
    return new


def fresh():
    """A file for the Atari with nothing in it that has to do with the drawing."""
    data = bytearray(21262)
    for place, more in (*OTHERS.items(), PENS):
        more = bytes.fromhex(more)
        data[place : place + len(more)] = more
    return data


def write(new, data=None):
    """The bytes of a `.DWG`, which can be another one with what's different."""
    here, inch = Layout(bytearray(data or fresh())), new.inch
    was = read(data) if data else Settings()

    def inches(values):
        return [value / inch for value in values]

    here.put("H", "unit", new.unit)
    here.put("2d", "size", *inches((new.width, new.height)))
    here.put("d", "drawing scale", new.scale)
    here.put("d", "inch", inch)
    here.put("d", "line scale", new.line_scale)
    here.put("2d", "origin", *inches(new.origin))
    for index, layer in new.layers.items():
        here.put_text("layer names", index, LAYER_NAME, layer.name)
        here.put("B", "locked", layer.locked, index=index)
        here.put("B", "shown", layer.shown, index=index)
        for place, value in enumerate((layer.colour, layer.style, layer.weight)):
            here.put("B", "looks", value, index=index, more=place * LAYERS)
    for index, style in new.styles.items():
        if was.styles.get(index) == style:
            continue
        runs = [(sign == "+", len([*same])) for sign, same in itertools.groupby(style.pattern[:DOTS])]
        here.put_text("styles", index, STYLE_NAME, style.name, STYLE)
        body = bytes((len(runs), sum(run for _, run in runs))) + bytes(run for _, run in runs).ljust(DOTS, b"\0")
        body += bytes(dash for dash, _ in runs).ljust(DOTS, b"\0") + struct.pack(">d", style.scale)
        start = here.at("styles", index, STYLE) + STYLE_NAME
        here.data[start : start + len(body)] = body
    if here.coloured:
        for index, colour in new.colours.items():
            if here.amiga:
                here.put(
                    "H",
                    "colours",
                    sum(round(value * 15 / 1000) << shift for value, shift in zip(colour, (8, 4, 0), strict=True)),
                    index=index,
                )
            else:
                here.put("3H", "colours", *colour, index=index)
    for index, window in enumerate(new.windows):
        here.put("B" if here.amiga else "H", "on", window is not None, index=index)
        window = window or Window(0, (0, 0, 0, 0), (0, 0))
        here.put("H", "plane", window.plane, index=index)
        here.put("6d", "box", *inches((*window.box, *window.origin)), index=index)
        here.put("d", "zoom", window.zoom, index=index)
        here.put("3d", "angles", *window.angles, index=index)
        here.put("d", "scale", window.scale, index=index)
        here.put("2d", "scroll", *inches(window.scroll), index=index)
    for index, name, angles, move in new.planes:
        here.put_text("plane names", index, PLANE_NAME, name)
        here.put("3d", "plane angles", *angles, index=index)
        here.put("3d", "plane moves", *inches(move), index=index)
    for index, name, box in new.images:
        here.put_text("image names", index, PLANE_NAME, name)
        here.put("4d", "images", *inches(box), index=index)
    if data is None:
        here.put("H", "active", min((index for index, layer in new.layers.items() if layer.shown), default=0))
        wide = max(new.width, new.height / SHAPE) / inch
        box = [value * new.scale for value in inches(new.last)] if new.last else (0, 0, wide, wide * SHAPE)
        here.put("4d", "window", *box)  # on paper, unlike the ones before it
        for corner, value in enumerate(box):
            here.put("d", "zooms", value / new.scale, index=ZOOMS * corner)
        here.put("H", "zoom count", 1)
        for place in SCALES:
            struct.pack_into(">d", here.data, place, new.scale)
        ratio = (round(new.scale), 1) if new.scale >= 1 else (1, round(1 / new.scale))
        for place, value in zip((2758, 2764), ratio, strict=True):
            here.data[place : place + 4] = f"{min(value, 9999):04d}".encode()
    return bytes(here.data)
