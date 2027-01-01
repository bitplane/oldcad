"""What's in a CYCAS 2 drawing or symbol: settings, layers, and then everything that was drawn, one after the other."""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.cycas.fields import Reader, build

VERSION, SNAPPING = b"CYCV", b"PSNP"
GUIDE = 99  # the pen of a guide line
MOST = 65535  # bytes in a chunk
END = 999.0, 999.0  # of an outline

SETTINGS = {
    "PPEN": (("number", "B", None), ("name", "80s", None), ("width", "d", None), ("colour", "3d", None)),
    "PLIN": (
        *(("number", "B", None), ("name", "80s", None), ("total", "d", None)),
        *(("count", "B", None), ("dashes", "2d", 3)),
    ),
    "PVIW": tuple((name, "I", None) for name in ("widths", "black", "patterns", "points", "rooms")),
    "PROD": (
        *(("area_unit", "I", None), ("area", "40s", None)),
        *(("volume_unit", "I", None), ("volume", "40s", None)),
    ),
    "PMSC": (
        ("scale", "d", None),
        *((name, "I", None) for name in ("unknown", "view", "degrees", "unit", "linked", "moves_figures")),
    ),
    "PCOL": tuple((name, "3d", None) for name in ("background", "chosen", "guide")),
    "LAYR": (("number", "I", None), ("name", "80s", None), ("background", "I", None), ("unknown", "I", 2)),
}
HEAD = ("layer", "H", None), ("group", "H", None), ("pen", "B", None), ("line", "B", None)
_BLOCK = ("lower", "3d", 4), ("upper", "3d", 4)
_OPENING = (
    *_BLOCK,
    *((name, "B", None) for name in ("kind", "sign", "leaf")),
    *((name, "d", None) for name in ("base", "height", "stop_width", "stop_depth")),
)
_LETTERS = tuple((name, "d", None) for name in ("angle", "height", "width", "space"))
_FONT = ("font", "20s", None), ("zero", "B", None)
_POINT = (
    *(("line", "2d", None), ("measured", "2d", None)),
    *((name, "d", None) for name in ("length", "altered", "second", "unknown")),
    ("moved", "2d", None),
)
_LINES = (
    *(("second_pen", "B", None), ("second_line", "B", None), ("origin", "2d", None), ("second_origin", "2d", None)),
    *((name, "d", None) for name in ("angle", "spacing", "second_angle", "second_spacing")),
    ("count", "I", None),
)
_OUTLINE = ("points", "2d", lambda values: values["count"])
ELEMENTS = {
    "LINE": (("points", "2d", 2),),
    "LIN3": (("points", "3d", 2),),
    "CIRC": (
        ("centre", "2d", None),
        ("radii", "2d", None),
        ("sweep", "d", None),
        ("start", "d", None),
        ("turned", "d", None),
    ),
    "SPLI": (("points", "2d", 4),),
    "TEX2": (
        *(("place", "2d", None), *_FONT, ("align", "B", None), *_LETTERS),
        *(("line_spacing", "d", None), ("length", "d", None), ("text", "text", None)),
    ),
    "WALL": (
        *(*_BLOCK, ("line_count", "I", None), ("opening_count", "I", None), ("material", "40s", None)),
        *(("gable", "B", None), ("ridge", "3d", 2), ("lines", "4d", lambda values: values["line_count"])),
        ("openings", _OPENING, lambda values: values["opening_count"]),
    ),
    "ROO2": (
        *(("place", "2d", None), *_FONT, *_LETTERS, ("line_spacing", "d", None)),
        *(("name", "128s", None), ("number", "40s", None), ("factor", "d", None)),
        *(("floor", "d", None), ("ceiling", "d", None)),
        *((name, "B", None) for name in ("shows_area", "shows_volume", "shows_name", "shows_number")),
        *(("count", "I", None), _OUTLINE),
    ),
    "DIM3": (
        *(*_FONT, ("style", "B", None), ("mark", "B", None), *_LETTERS, ("gap", "d", None)),
        *(("figure_pen", "B", None), ("figure_line", "B", None), ("upright", "d", None)),
        *(("count", "I", None), ("kind", "B", None), ("points", _POINT, lambda values: values["count"])),
    ),
    "PAT2": (*_LINES, ("kind", "B", None), ("colour", "3d", None), _OUTLINE),
    "PATT": (*_LINES, _OUTLINE),
    "OBJ3": (
        *(("material", "40s", None), ("point_count", "I", None), ("face_count", "I", None), ("flat", "B", None)),
        *(("sizes", "I", lambda values: values["face_count"]), ("points", "3d", lambda values: values["point_count"])),
        ("corners", "I", lambda values: sum(values["sizes"])),
    ),
    "OCAM": (("eye", "3d", None), ("target", "3d", None), ("angle", "d", None), ("used", "I", None)),
    "LIGH": (
        *(("place", "3d", None), ("target", "3d", None), ("spotlight", "B", None), ("shadow", "B", None)),
        *(("colour", "3d", None), ("size", "d", None), ("angle", "d", None)),
    ),
}


@dataclass
class Chunk:
    """A setting, a layer or something that was drawn. `values` is empty for one that only has to be kept."""

    tag: str
    values: dict = field(default_factory=dict)
    data: bytes = b""  # as it's in the file, where the ends of texts can have older ones after them

    @classmethod
    def made(cls, tag, **values):
        fields = (*HEAD, *ELEMENTS[tag]) if tag in ELEMENTS else SETTINGS[tag]
        return cls(tag, values, build(fields, values))


@dataclass
class Document:
    settings: list = field(default_factory=list)
    elements: list = field(default_factory=list)
    data: bytes = b""
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("This isn't a CYCAS 2 drawing")
        new = cls(data=bytes(data))
        reader = Reader(new.data)
        try:
            while reader.left:
                new._add(reader)
        except FormatError as error:
            if not tolerant:
                raise
            new.problem = str(error)
        return new

    def _add(self, reader):
        tag, size = struct.unpack(">4sH", reader.take(6))
        tag = tag.decode("latin-1")
        data = reader.take(size)
        fields = (*HEAD, *ELEMENTS[tag]) if tag in ELEMENTS else SETTINGS.get(tag)
        if fields is None and not (tag.isascii() and tag.isalnum()):
            raise FormatError("There's something in the file that isn't from CYCAS")
        inside = Reader(data, tag)
        values = inside.record(fields) if fields else {}
        if tag == "OBJ3" and any(corner >= len(values["points"]) for corner in values["corners"]):
            raise FormatError("A solid has a corner that isn't there")
        (self.elements if tag in ELEMENTS else self.settings).append(Chunk(tag, values, data))

    def of(self, tag):
        """The values of every setting of a kind."""
        return [chunk.values for chunk in self.settings if chunk.tag == tag]

    def to_bytes(self):
        data = b""
        for chunk in (*self.settings, *self.elements):
            if len(chunk.data) > MOST:
                raise FormatError("Something is too big for a CYCAS drawing")
            data += struct.pack(">4sH", chunk.tag.encode("latin-1"), len(chunk.data)) + chunk.data
        return data


def accepts(data):
    """Whether these are the first bytes of a drawing or a symbol. A file with only settings isn't one."""
    return data[:6] == VERSION + b"\0\4" and (data[10:14] == SNAPPING or data[10:14].decode("latin-1") in ELEMENTS)


def outlines(points):
    """The outlines in a list of points, where each of them has an end."""
    found = [[]]
    for point in points:
        if point == END:
            found.append([])
        else:
            found[-1].append(point)
    return [outline for outline in found if outline]
