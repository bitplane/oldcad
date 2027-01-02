"""What's in the files of DynaCADD: the objects of a part or a sheet, and a sheet's settings.

Numbers have the high byte first. Lengths are in inches whatever the drawing is in, and angles are in radians. The
versions for the Atari and the Amiga have the same things, but not all of them in the same places.
"""

import itertools
import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError
from oldcad.shared import atari

MAGIC = b"DYNACADD"
POINT, LINE, CIRCLE, ARC, ELLIPSE, ELLIPSE_ARC, TEXT, SPLINE, BEZIER, SOLID = 1, 2, 3, 4, 6, 7, 8, 9, 10, 11
SPACE = 100  # more than the flat kind that's the same, for what has a height
# The numbers of each kind, where l is a length and a is an angle. A text in space has its plane before its size.
CONIC, CONIC_IN_SPACE = "llllaaa", "lllllaaaaaa"
FORMS = {
    POINT: "ll", LINE: "llll", CIRCLE: CONIC, ARC: CONIC, ELLIPSE: CONIC, ELLIPSE_ARC: CONIC, TEXT: "llllaa",
    SOLID: "l" * 8, SPACE + POINT: "lll", SPACE + LINE: "l" * 6, SPACE + CIRCLE: CONIC_IN_SPACE,
    SPACE + ARC: CONIC_IN_SPACE, SPACE + ELLIPSE: CONIC_IN_SPACE, SPACE + ELLIPSE_ARC: CONIC_IN_SPACE,
    SPACE + TEXT: "lllaaallaa", SPACE + SOLID: "l" * 12,
}  # fmt: skip
CURVES = SPLINE, BEZIER, SPACE + SPLINE, SPACE + BEZIER
TEXTS = TEXT, SPACE + TEXT
# How many numbers something in space has for each of the four views, which are what it looks like there.
SEEN = {SPACE + POINT: 2, SPACE + LINE: 4} | dict.fromkeys((103, 104, 106, 107), 7)
VIEWS = 4
# The kind again, layer, colour, style, weight, flags, the views that it's left out of and the ones that it's in. Then
# there's the group, and two bytes that are left from the memory of the program.
LOOKS = struct.Struct(">8B2xH"), struct.Struct(">8BH2x")  # on the Atari, and on the Amiga
SHOWN, MASKED = 0x80, 0x40
FLAT = 1  # what an object in a sheet has in the place of the views that it's in
END = b"\xff\xff"
FURTHEST = 1e12
MOST_CORNERS = 1000


@dataclass
class Entity:
    """An object, with its lengths in the unit of the drawing."""

    kind: int
    numbers: tuple
    layer: int = 0
    colour: int = 1
    style: int = 0
    weight: int = 0
    group: int = 0
    masked: bool = False  # it doesn't show
    left_out: int = 0  # a bit for each view that it doesn't show in
    words: str = ""
    font: str = ""
    spacing: tuple = (0, 0.0)  # how letters are spaced, and how much more there is between them
    long: float = 0.0  # how long a text is, from the first line in it to the last, if the file says
    data: object = b""  # the record, or the lines of text that it was

    @property
    def in_space(self):
        return self.kind > SPACE

    @property
    def points(self):
        size = 3 if self.in_space else 2
        return [tuple(self.numbers[at : at + size]) for at in range(0, len(self.numbers) - size + 1, size)]


@dataclass(frozen=True)
class Layout:
    """Where the program for a computer puts things."""

    head: bytes
    links: int  # bytes that are left from the memory of the program
    text_first: bool  # the font of a text comes before its box
    encoding: str
    after_text: int  # bytes
    look: struct.Struct
    group: int  # where that is in the look


def decode(data, encoding):
    """Letters as the Atari or the Amiga has them."""
    return atari.decode(data) if encoding == "atarist" else data.decode(encoding)


def encode(text, encoding):
    return bytes(atari.encode(text)) if encoding == "atarist" else text.encode(encoding, "replace")


ATARI = Layout(b"DYNACADD2.0".ljust(35, b"\0"), 8, True, "atarist", 0, LOOKS[0], 10)
AMIGA = Layout(b"DYNACADD200".ljust(36, b"\0"), 0, False, "latin-1", 1, LOOKS[1], 8)


def layout_of(data):
    return next((each for each in (ATARI, AMIGA) if data[:11] == each.head[:11]), None)


def accepts(data):
    return bool(layout_of(data)) and len(data) > 36


def clean(value):
    """A number without what was lost when it became inches."""
    return float(f"{value:.13g}")


@dataclass
class Objects:
    """A `.PRT`, `.DPT` or `.FIG`, which all have the same inside."""

    layout: Layout
    head: bytes
    entities: list = field(default_factory=list)
    problem: str = ""

    @classmethod
    def parse(cls, data, inch=1, tolerant=False):
        """Read it, where an inch is `inch` of the drawing's own unit."""
        layout = layout_of(data)
        if not layout:
            raise FormatError("It isn't from DynaCADD 2")
        new, at = cls(layout, data[: len(layout.head)]), len(layout.head)
        try:
            while data[at : at + 2] != END:
                entity, at = _entity(data, at, layout, inch)
                new.entities.append(entity)
        except (FormatError, struct.error) as error:
            new.problem = str(error) if isinstance(error, FormatError) else "It ends in the middle of an object"
            if not tolerant:
                raise FormatError(new.problem) from error
        return new

    def to_bytes(self, inch=1):
        records = (entity.data or packed(entity, self.layout, inch) for entity in self.entities)
        return self.head + b"".join(records) + END


def _entity(data, start, layout, inch):
    (kind,), at, count = struct.unpack_from(">H", data, start), start + 2, 0
    if kind in CURVES + TEXTS:
        (count,), at = struct.unpack_from(">H", data, at), at + 2
    elif kind not in FORMS:
        raise FormatError(f"It has an object of kind {kind}, which isn't known")
    at += layout.links
    again, layer, colour, style, weight, flags, left_out, _, group = layout.look.unpack_from(data, at)
    if again != kind & 0xFF:
        raise FormatError("An object doesn't start with its kind")
    at += layout.look.size
    words, font, spacing, long = "", "", (0, 0.0), 0.0
    if kind in CURVES:
        if not 2 < count <= MOST_CORNERS:
            raise FormatError("A curve has no points")
        across = 3 if kind > SPACE else 2
        form = "l" * across * (count - 1)
        numbers = struct.unpack_from(f">{len(form)}d", data, at + 2)
        at += 2 + 8 * across * count + (16 * VIEWS * count if kind > SPACE else 0)
    else:
        form = FORMS[kind]
        numbers = struct.unpack_from(f">{len(form)}d", data, at)
        at += 8 * len(form) + 8 * VIEWS * SEEN.get(kind, 0)
    if kind in TEXTS:
        corners = 96 if kind > SPACE else 64
        if layout.text_first:
            how, more = struct.unpack_from(">Hd", data, at)
            name, box = data[at + 12 : at + 22], at + 22
        else:
            more, how = struct.unpack_from(">dH", data, at + corners)
            name, box = data[at + corners + 12 : at + corners + 22], at
        ends = struct.unpack_from(f">{corners // 16}d", data, box)
        long = math.dist(ends[: len(ends) // 2], ends[len(ends) // 2 :]) * inch
        long = clean(long) if long < FURTHEST else 0.0
        at += corners + 24
        letters = data[at : at + count]
        if len(letters) < count:
            raise FormatError("A text is longer than the file")
        words, font = decode(letters.split(b"\0")[0], layout.encoding), name.split(b"\0")[0].decode("latin-1")
        spacing = (how, clean(more * inch) if abs(more) < FURTHEST else 0.0)
        at += 2 * count + layout.after_text
    if at > len(data):
        raise FormatError("It ends in the middle of an object")
    if not all(abs(number) < FURTHEST for number in numbers):
        raise FormatError("An object is too far away")
    numbers = tuple(clean(value * inch) if sort == "l" else value for value, sort in zip(numbers, form, strict=True))
    hidden = bool(flags & MASKED)
    looks = layer, colour, style, weight, group, hidden, left_out, words, font, spacing, long
    return Entity(kind, numbers, *looks, data[start:at]), at


def packed(entity, layout, inch):
    """The record of a new object."""
    kind, head = entity.kind, struct.pack(">H", entity.kind)
    form = "l" * len(entity.numbers) if kind in CURVES else FORMS[kind]
    numbers = [value / inch if sort == "l" else value for value, sort in zip(entity.numbers, form, strict=True)]
    body = struct.pack(f">{len(numbers)}d", *numbers)
    if kind in CURVES:
        points = replace_lengths(entity.points, inch)
        long = sum(math.dist(a[:2], b[:2]) for a, b in itertools.pairwise(points))
        across = 3 if entity.in_space else 2
        count = struct.pack(">H", len(points) + 1)
        head += count
        body = count + body + struct.pack(f">{across}d", long, *[0] * (across - 1))
        body += bytes(16 * VIEWS * (len(points) + 1) if entity.in_space else 0)
    body += bytes(8 * VIEWS * SEEN.get(kind, 0))
    if kind in TEXTS:
        letters = encode(entity.words, layout.encoding) + b"\0"
        count = struct.pack(">H", len(letters))
        head += count
        how, more = entity.spacing
        box = _box(entity, inch)
        name = entity.font.encode("latin-1", "replace")[:9].ljust(10, b"\0")
        if layout.text_first:
            body += struct.pack(">Hd2x", how, more / inch) + name + box
        else:
            body += box + struct.pack(">dH2x", more / inch, how) + name
        body += count + letters + b"d" * (len(letters) - 1) + bytes(1 + layout.after_text)
    flags = SHOWN | (MASKED if entity.masked else 0)
    shown = 0x1E if entity.in_space else FLAT
    look = entity.layer, entity.colour, entity.style, entity.weight, flags, entity.left_out, shown, entity.group
    return head + bytes(layout.links) + layout.look.pack(kind & 0xFF, *look) + body


def replace_lengths(points, inch):
    return [tuple(value / inch for value in point) for point in points]


def _box(entity, inch):
    """The corners round a text, which the program works out again when it opens it."""
    from oldcad.formats.dynacadd import letters  # it needs what's in here too

    return struct.pack(f">{12 if entity.in_space else 8}d", *(value / inch for value in letters.box(entity)))
