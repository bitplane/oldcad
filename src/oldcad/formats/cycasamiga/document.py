"""What's in a drawing, symbol or part from CYCAS 1.78 for the Amiga: layers, records, and then the settings.

The records have what CYCAS 2's do, with the same names here, so that the same code can read both.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.cycas.document import END, GUIDE, Chunk
from oldcad.formats.cycas.fields import Reader, build

DRAWING, SYMBOL, PART = b"FORMCYB3001\n", b"FORMCYB3002\n", b"FORMCYB3003\n"
SETTINGS = 8408  # bytes after the records of a drawing
SHORT = 4  # and of the others
REVISION = 2  # of the settings
# Where some things are in the settings. The rest are for its tools and printers.
SCALE_AT, ACTIVE_AT, TEXT_AT = 4, 12, 140  # with the pen after the layer
SHOWN_AT = {"patterns": 72, "guides": 76, "rooms": 80}
TEXT = 2.5  # millimetres, for the next one that somebody writes
GUIDE_PEN = 5
PENS = 1, 4, 6, 7  # what the four pens are called in a file
MOST = 65535  # bytes in a record
ENDS = 0xFF, 0xFFFF  # after the point that ends an outline
NUDGE = 1e-9  # metres, for a corner at 0,0, which would end the outline

LAYER = ("number", "B", None), ("unknown", "B", None), ("name", "52s", None)
HEAD = (
    *(("kind", "B", None), ("flags", "B", None), ("variant", "H", None), ("layer", "H", None), ("size", "H", None)),
    *(("group", "H", None), ("pen", "B", None), ("line", "B", None)),
)
# A point has two bytes after it that mostly mean nothing.
_FLAT, _DEEP, _MARKED = "2dxx", "3dxx", "2dH"
_BLOCK = ("lower", _DEEP, 4), ("upper", _DEEP, 4)
_OPENING = (
    *(*_BLOCK, ("kind", "H", None), ("sign", "B", None), ("leaf", "B", None)),
    *((name, "d", None) for name in ("base", "height", "stop_width", "stop_depth")),
)
_LETTERS = tuple((name, "d", None) for name in ("angle", "height", "width", "space"))
_POINT = (
    *(("line", _FLAT, None), ("measured", _FLAT, None)),
    *((name, "d", None) for name in ("length", "altered", "second", "unknown")),
    ("moved", "2d", None),
)
_OUTLINE = ("points", _MARKED, lambda values: values["count"])
RECORDS = {
    1: ("LINE", (("points", _FLAT, 2),)),
    2: (
        "CIRC",
        (("centre", _FLAT, None), ("radii", "2d", None), ("sweep", "d", None), ("start", "d", None))
        + (("turned", "d", None),),
    ),
    3: (
        "TEX2",
        (("place", _FLAT, None), ("font", "B", None), ("align", "B", None), *_LETTERS)
        + (("line_spacing", "d", None), ("length", "d", None), ("text", "text", None)),
    ),
    4: (
        "DIM3",
        (("font", "B", None), ("style", "B", None), ("mark", "B", None), ("zero", "B", None), *_LETTERS)
        + (("gap", "d", None), ("figure_pen", "B", None), ("figure_line", "B", None), ("upright", "d", None))
        + (("count", "I", None), ("points", _POINT, lambda values: values["count"])),
    ),
    5: (
        "WALL",
        (*_BLOCK, ("line_count", "I", None), ("opening_count", "I", None), ("material", "20s", None))
        + (("gable", "Bx", None), ("ridge", _DEEP, 2))
        + (("lines", (("start", _FLAT, None), ("end", _FLAT, None)), lambda values: values["line_count"]),)
        + (("openings", _OPENING, lambda values: values["opening_count"]),),
    ),
    6: (
        "PATT",
        (("second_pen", "B", None), ("second_line", "B", None), ("origin", _FLAT, None))
        + (("second_origin", _FLAT, None), ("angle", "d", None), ("spacing", "d", None))
        + (("second_angle", "d", None), ("second_spacing", "d", None), ("count", "I", None), _OUTLINE),
    ),
    7: ("SPLI", (("points", _FLAT, 4),)),
    8: ("LIN3", (("points", _DEEP, 2),)),
    9: (
        "OBJ3",
        (("material", "20s", None), ("point_count", "I", None), ("face_count", "I", None), ("flat", "H", None))
        + (("sizes", "I", lambda values: values["face_count"]),)
        + (("points", _DEEP, lambda values: values["point_count"]),)
        + (("corners", "I", lambda values: sum(values["sizes"])),),
    ),
    11: (
        "ROO2",
        (("place", _FLAT, None), ("font", "B", None), ("zero", "B", None), *_LETTERS, ("line_spacing", "d", None))
        + (("name", "128s", None), ("number", "20s", None), ("factor", "d", None), ("floor", "d", None))
        + (("ceiling", "d", None),)
        + tuple((name, "B", None) for name in ("shows_area", "shows_volume", "shows_name", "shows_number"))
        + (("count", "I", None), _OUTLINE),
    ),
}
KINDS = {tag: kind for kind, (tag, _) in RECORDS.items()}


@dataclass
class Document:
    kind: bytes = DRAWING
    layers: list = field(default_factory=list)  # chunks, which are called LAYR as in CYCAS 2
    elements: list = field(default_factory=list)
    tail: bytes = b""  # the settings
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("This isn't a drawing from CYCAS for the Amiga")
        new = cls(bytes(data[: len(DRAWING)]))
        reader = Reader(bytes(data))
        reader.at = len(DRAWING)
        try:
            new._read(reader)
        except FormatError as error:
            if not tolerant:
                raise
            new.problem = str(error)
        return new

    def _read(self, reader):
        for _ in range(reader.one("I")):
            raw = reader.take(54)
            self.layers.append(Chunk("LAYR", Reader(raw, "a layer").record(LAYER), raw))
        for _ in range(reader.one("I")):
            kind, size = struct.unpack(">B5xH", reader.take(8))
            reader.at -= 8
            raw = reader.take(size)
            if kind not in RECORDS or size < 12:
                raise FormatError("There's something in the file that isn't from CYCAS")
            self.elements.append(_parsed(kind, raw))
        size = SETTINGS if self.kind == DRAWING else SHORT
        self.tail = reader.take(reader.left)
        if len(self.tail) != size:
            raise FormatError("The settings at the end of the file aren't all there")

    @property
    def scale(self):
        found = struct.unpack_from(">d", self.tail, SCALE_AT)[0] if len(self.tail) == SETTINGS else 0
        return found if 0 < found < 1e9 else 100

    @property
    def views(self):
        """What's shown, by the names that CYCAS 2 has for them."""
        if len(self.tail) != SETTINGS:
            return {}
        return {name: struct.unpack_from(">I", self.tail, at)[0] for name, at in SHOWN_AT.items()}

    def to_bytes(self):
        data = [self.kind, struct.pack(">I", len(self.layers)), *(layer.data for layer in self.layers)]
        data.append(struct.pack(">I", len(self.elements)))
        for element in self.elements:
            if len(element.data) > MOST:
                raise FormatError("Something is too big for a CYCAS drawing")
            data.append(element.data)
        return b"".join([*data, self.tail])


def accepts(data):
    """Whether these are the first bytes of a drawing, a symbol or a part."""
    return data[: len(DRAWING)] in (DRAWING, SYMBOL, PART)


def _parsed(kind, raw):
    tag, fields = RECORDS[kind]
    values = Reader(raw, tag).record((*HEAD, *fields))
    if tag == "OBJ3" and any(corner >= len(values["points"]) for corner in values["corners"]):
        raise FormatError("A solid has a corner that isn't there")
    if tag == "WALL":
        values["lines"] = [(*line["start"], *line["end"]) for line in values["lines"]]
    if fields[-1] is _OUTLINE:
        values["points"] = _ended(values["points"])
    return Chunk(tag, values, raw)


def _ended(points):
    """The corners of outlines, with the same end after each as in CYCAS 2. Here it's at 0,0, and newer ones are marked."""
    marked = any(mark in ENDS for *_, mark in points)
    return [END if (x, y) == (0, 0) and (mark in ENDS or not marked) else (x, y) for x, y, mark in points]


def made(tag, **values):
    """A record, given what's in it."""
    kind = KINDS[tag]
    _, fields = RECORDS[kind]
    full = values | {"kind": kind, "flags": 0, "variant": 0, "size": 0}
    if tag == "WALL":
        full["lines"] = [{"start": line[:2], "end": line[2:]} for line in values["lines"]]
    if fields[-1] is _OUTLINE:
        last = ENDS[tag == "ROO2"]
        corners = [point if point != (0, 0) else (NUDGE, 0) for point in values["points"]]
        full["points"] = [(0, 0, last) if point == END else (*point, 0) for point in corners]
    raw = build((*HEAD, *fields), full)
    if len(raw) > MOST:
        raise FormatError("Something is too big for a CYCAS drawing")
    return Chunk(tag, full | values, raw[:6] + struct.pack(">H", len(raw)) + raw[8:])


def settings(scale, active):
    """The settings of a new drawing, with the layer that somebody draws on first. The tools' own are empty, as if nobody had loaded any preferences."""
    data = bytearray(SETTINGS)
    struct.pack_into(">Id", data, 0, REVISION, scale)
    struct.pack_into(">II", data, ACTIVE_AT, active, PENS[0])
    struct.pack_into(">d", data, TEXT_AT, TEXT)
    for at in SHOWN_AT.values():
        struct.pack_into(">I", data, at, 1)
    return bytes(data)


def layer(number, name):
    values = {"number": number, "unknown": 0, "name": name}
    return Chunk("LAYR", values, build(LAYER, values))


__all__ = ["GUIDE", "Document", "accepts", "layer", "made", "settings"]
