"""DynaCADD's exchange files, which are text with a word or a number on each line.

They have all of a drawing in one file: how it's set up, the types of line, the layers, the colours and the views, and
then the objects. A few words change what comes after them, such as the layer and the colour, and the angles are in
degrees. Everything is in the unit of the drawing.
"""

import itertools
import math
from dataclasses import dataclass, field

from oldcad.errors import FormatError
from oldcad.formats.dynacadd import document as raw
from oldcad.formats.dynacadd.document import Entity
from oldcad.formats.dynacadd.settings import Layer, Settings, Style, Window
from oldcad.shared import atari

START = b"*** DynaCADD Exchange File"
VERSION = 300
NAMES = {
    "point": raw.POINT, "line": raw.LINE, "circle": raw.CIRCLE, "arc": raw.ARC, "ellipse": raw.ELLIPSE,
    "ell_arc": raw.ELLIPSE_ARC, "text": raw.TEXT, "bspline": raw.SPLINE, "bezier": raw.BEZIER, "solid": raw.SOLID,
}  # fmt: skip
KINDS = {f"2d_{name}": kind for name, kind in NAMES.items()}
KINDS |= {f"3d_{name}": kind + raw.SPACE for name, kind in NAMES.items()}
KINDS["3d_face"] = KINDS.pop("3d_solid")
WORDS = {kind: "_".join(part if part[1:] == "D" else part.capitalize() for part in name.upper().split("_"))
         for name, kind in KINDS.items()}  # fmt: skip
TABLES = {
    "line_style": 4, "layer_definition": 7, "color_definition": 4, "view_definition": 15, "gcp_definition": 8,
    "image_definition": 6,
}  # fmt: skip
PLAIN = "scale", "width", "height", "line_scale", "origin_x", "origin_y"
FLAGS = "color_by_layer", "style_by_layer", "weight_by_layer"
NOW = "layer", "color", "style", "weight", "viewmask"
SIGNS = {"%%c": "ø", "%%d": "°", "%%p": "±"}
MOST_LINES = 1 << 22


def accepts(data):
    """Whether it's one of these, which can be written by hand too and then only has the words."""
    start = data[:4096].lstrip()
    if start.startswith(START):
        return True
    words = [line.strip().lower() for line in start.split(b"\n") if line.strip() and not line.startswith(b"***")]
    return words[:1] == [b"version"] and words[1:2] in ([b"300"], [b"200"]) and b"units" in words


def number(text):
    try:
        value = float(text)
    except ValueError as error:
        raise FormatError(f"There should be a number, and not {text[:20]}") from error
    if not abs(value) < raw.FURTHEST:
        raise FormatError("There's a number that's too big")
    return value


def whole(text, most=255):
    value = number(text)
    if not 0 <= value <= most:
        raise FormatError("There's a number that's too big")
    return int(value)


@dataclass
class Exchange:
    """A file, as how it's set up and its objects. `head` is the text before the first object."""

    settings: Settings = field(default_factory=Settings)
    entities: list = field(default_factory=list)
    encoding: str = "atarist"
    head: bytes = b""
    problem: str = ""
    data: bytes = field(default=b"", repr=False)

    @classmethod
    def parse(cls, data, tolerant=False):
        new = cls(encoding="atarist" if b"\r\n" in data[:200] else "latin-1", data=data)
        reader = _Reader(new, data)
        try:
            reader.run()
        except FormatError as error:
            if not tolerant:
                raise
            new.problem = str(error)
        return new

    def to_bytes(self):
        head = self.head or self.packed_head()
        return head + _packed(self.entities, self.encoding, self.end) + self.end.encode().join((b"EOF", b""))

    @property
    def end(self):
        return "\r\n" if self.encoding == "atarist" else "\n"

    def packed_head(self):
        """Everything before the objects, in the order that the program has it."""
        plan, rows = self.settings, [START.decode() + f" Version {VERSION / 100:.2f}", "***", "Version", VERSION]
        rows += ["Scale", plan.scale, "Units", plan.unit, "Width", plan.width, "Height", plan.height]
        rows += ["Line_Scale", plan.line_scale, "Origin_X", plan.origin[0], "Origin_Y", plan.origin[1]]
        for name, flag in zip(("Color", "Style", "Weight"), plan.by_layer, strict=True):
            rows += [f"{name}_By_Layer", int(flag)]
        rows += ["Layer", 0, "Color", 1, "Weight", 0, "Style", 0]
        for index, style in sorted(plan.styles.items()):
            rows += ["Line_Style", index, style.name, style.scale, style.pattern, "End"]
        for index, layer in sorted(plan.layers.items()):
            rows += ["Layer_Definition", index, layer.name, int(layer.locked), int(layer.shown)]
            rows += [layer.colour, layer.style, layer.weight, "End"]
        for index, colour in sorted(plan.colours.items()):
            rows += ["Color_Definition", index, *colour, "End"]
        for index, window in enumerate(plan.windows):
            if window:
                rows += ["View_Definition", index, window.plane, *map(float, window.box), *map(float, window.origin)]
                rows += [window.zoom, *map(math.degrees, window.angles), window.scale, *window.scroll, "End"]
        for index, name, angles, move in plan.planes:
            rows += ["GCP_Definition", index, name, *map(math.degrees, angles), *move, "End"]
        for index, name, box in plan.images:
            rows += ["Image_Definition", index, name, *box, "End"]
        return b"".join(_line(row, self.encoding, self.end) for row in rows)


def said(value):
    """A number or a word as it is on a line."""
    return f"{value + 0.0:.8f}" if isinstance(value, float) else str(value)


def _line(row, encoding, end):
    return raw.encode(said(row), encoding) + end.encode()


class _Reader:
    def __init__(self, new, data):
        self.new, self.at, self.length = new, 0, len(data)
        self.lines = data.split(b"\n")
        if len(self.lines) > MOST_LINES:
            raise FormatError("It has too many lines")
        self.now = dict.fromkeys(NOW, 0) | {"color": 1}
        self.masked, self.group, self.groups = False, 0, 0

    def line(self):
        """The next line that isn't a remark, which has to be there."""
        while self.at < len(self.lines):
            text = raw.decode(self.lines[self.at].rstrip(b"\r"), self.new.encoding)
            self.at += 1
            if not text.startswith("***"):
                return text
        raise FormatError("It ends in the middle of something")

    def words(self, count=None):
        """The lines up to the one that says it's the end."""
        found = []
        while (text := self.line()).strip().lower() != "end":
            found.append(text)
            if len(found) > 4 * raw.MOST_CORNERS:
                raise FormatError("Something in it has no end")
        if count is not None and len(found) < count:
            raise FormatError("Something in it has too few numbers")
        return found

    def run(self):
        plan, first = self.new.settings, None
        sizes = {}
        while self.at < len(self.lines):
            start = self.at
            text = self.lines[start].strip().decode("latin-1")
            word = text.lower()
            self.at += 1
            if not word or word.startswith("***"):
                continue
            if word == "eof":
                break
            if first is None and (word in KINDS or word in ("group", "mask")):
                first = start
            if word in KINDS:
                self.entity(KINDS[word], start)
            elif word in TABLES:
                self.table(word, self.words(TABLES[word]))
            elif word in NOW:
                self.now[word] = whole(self.line())
            elif word == "group":
                self.groups += 1
                self.group = self.groups
            elif word == "groupend":
                self.group = 0
            elif word in ("mask", "unmask"):
                self.masked = word == "mask"
            elif word in PLAIN:
                sizes[word] = number(self.line())
            elif word in FLAGS:
                flags = list(plan.by_layer)
                flags[FLAGS.index(word)] = bool(whole(self.line()))
                plan.by_layer = tuple(flags)
            elif word == "units":
                plan.unit = whole(self.line())
            elif word == "version":
                if whole(self.line(), 9999) // 100 not in (2, 3):
                    raise FormatError("It's from a version that isn't known")
            elif word[:3] in ("2d_", "3d_"):
                self.words()
                self.new.problem = self.new.problem or ""
                plan.unknown += 1
            # Anything else is a word from some other version, and the number after it is passed over the same way.
        else:
            self.finish(sizes, first)
        self.finish(sizes, first)

    def finish(self, sizes, first):
        plan = self.new.settings
        plan.scale = sizes.get("scale", 1.0) or 1.0
        plan.line_scale = sizes.get("line_scale", 1.0) or 1.0
        plan.width, plan.height = sizes.get("width", 0.0), sizes.get("height", 0.0)
        plan.origin = sizes.get("origin_x", 0.0), sizes.get("origin_y", 0.0)
        self.new.head = b"".join(line + b"\n" for line in self.lines[: self.at - 1 if first is None else first])

    def table(self, word, rows):
        plan = self.new.settings
        index = whole(rows[0])
        if word == "line_style":
            plan.styles[index] = Style(rows[1].strip(), number(rows[2]), rows[3])
        elif word == "layer_definition":
            locked, shown, *look = (whole(row) for row in rows[2:7])
            plan.layers[index] = Layer(rows[1].strip(), bool(locked), bool(shown), *look)
        elif word == "color_definition":
            plan.colours[index] = tuple(whole(row, 1000) for row in rows[1:4])
        elif word == "view_definition":
            if index >= raw.VIEWS:
                return
            a, b, c, d, x, y, zoom, *angles, scale, across, up = map(number, rows[2:15])
            angles = tuple(map(math.radians, angles))
            plan.windows[index] = Window(whole(rows[1]), (a, b, c, d), (x, y), zoom, angles, scale, (across, up))
        elif word == "gcp_definition":
            values = [number(row) for row in rows[2:8]]
            plan.planes.append((index, rows[1].strip(), tuple(map(math.radians, values[:3])), tuple(values[3:])))
        else:
            plan.images.append((index, rows[1].strip(), tuple(number(row) for row in rows[2:6])))

    def entity(self, kind, start):
        rows = self.words()
        words, font, spacing = "", "", (0, 0.0)
        if kind in raw.TEXTS:
            count = len(raw.FORMS[kind])
            if len(rows) < count + 3:
                raise FormatError("A text has too few lines")
            rows, (how, more, font, *rest) = rows[:count], rows[count:]
            words, font, spacing = spoken("".join(rest[:1])), font.strip(), (whole(how), number(more))
        values = [number(row) for row in rows]
        if kind in raw.CURVES:
            across = 3 if kind > raw.SPACE else 2
            if len(values) % across or not across < len(values) <= across * raw.MOST_CORNERS:
                raise FormatError("A curve has the wrong number of points")
        else:
            values = _filled(kind, values)
        lines = self.lines[start : self.at]
        now = self.now
        looks = now["layer"], now["color"], now["style"], now["weight"], self.group, self.masked, now["viewmask"]
        data = b"".join(line + b"\n" for line in lines)
        self.new.entities.append(Entity(kind, tuple(values), *looks, words, font, spacing, data=data))


def _filled(kind, values):
    """The numbers that the program's own files have, from the ones that are written out."""
    form = raw.FORMS[kind]
    flat = kind % raw.SPACE
    wanted = {raw.CIRCLE: 3, raw.ARC: 5, raw.ELLIPSE: 5, raw.ELLIPSE_ARC: 7}.get(flat, len(form))
    wanted += 4 if kind > raw.SPACE and flat in (raw.CIRCLE, raw.ARC, raw.ELLIPSE, raw.ELLIPSE_ARC) else 0
    if len(values) < wanted:
        raise FormatError("An object has too few numbers")
    if flat in (raw.CIRCLE, raw.ARC, raw.ELLIPSE, raw.ELLIPSE_ARC):
        across = 3 if kind > raw.SPACE else 2
        centre, rest = values[:across], values[across:wanted]
        plane = rest[len(rest) - 3 :] if across == 3 else []
        rest = rest[: len(rest) - len(plane)]
        if flat in (raw.CIRCLE, raw.ARC):
            rest = [rest[0], rest[0], 0, *(rest[1:] or (0, 360))]
        elif flat == raw.ELLIPSE:
            rest += [0, 360]
        values = [*centre, *rest, *plane]
    elif kind == raw.SPACE + raw.TEXT:
        values = [*values[:3], *values[7:10], *values[3:7]]  # its plane comes first in the program's own files
    return [math.radians(value) if sort == "a" else value for value, sort in zip(values, form, strict=False)]


def _emptied(entity):
    """The numbers that are written out for an object, the other way round."""
    kind, flat = entity.kind, entity.kind % raw.SPACE
    if kind in raw.CURVES:
        return list(entity.numbers)
    form = raw.FORMS[kind]
    values = [math.degrees(value) if sort == "a" else value for value, sort in zip(entity.numbers, form, strict=True)]
    if flat in (raw.CIRCLE, raw.ARC, raw.ELLIPSE, raw.ELLIPSE_ARC):
        across = 3 if kind > raw.SPACE else 2
        long, short, turn, start, end, *plane = values[across:]
        rest = {
            raw.CIRCLE: [long], raw.ARC: [long, start, end], raw.ELLIPSE: [long, short, turn],
            raw.ELLIPSE_ARC: [long, short, turn, start, end],
        }[flat]  # fmt: skip
        return [*values[:across], *rest, *plane]
    return [*values[:3], *values[6:10], *values[3:6]] if kind == raw.SPACE + raw.TEXT else values


def spoken(text):
    """A text with its codes as the letters that they stand for."""
    found, at = [], 0
    while at < len(text):
        code = text[at : at + 3].lower()
        if code in SIGNS:
            found.append(SIGNS[code])
            at += 3
        elif (
            code[:2] == "%%"
            and (figures := text[at + 2 : at + 5]).isascii()
            and len(figures) == 3
            and figures.isdigit()
        ):
            found.append(atari.decode([int(figures) % 256]))
            at += 5
        else:
            found.append(text[at])
            at += 1
    return "".join(found)


def written(text):
    """A text with codes for the letters that aren't the same on every computer."""
    return "".join(next((code for code, sign in SIGNS.items() if sign == letter), letter) for letter in text)


def _packed(entities, encoding, end):
    """The objects as text. Each group has to be in one piece, so that's where the first thing in it is."""
    rows = []
    now = dict.fromkeys(("Layer", "Color", "Weight", "Style", "Viewmask"))
    masked, group = False, 0
    places = {}
    for place, entity in enumerate(entities):
        places.setdefault((entity.in_space, entity.group) if entity.group else place, []).append(entity)
    for entity in itertools.chain(*places.values()):
        if entity.group != group:
            rows += ["Groupend"] * bool(group) + ["Group"] * bool(entity.group)
            group = entity.group
        looks = entity.layer, entity.colour, entity.weight, entity.style, entity.left_out
        for name, value in zip(now, looks, strict=True):
            if now[name] != value:
                rows += [name, value]
                now[name] = value
        if entity.masked != masked:
            rows.append("Mask" if entity.masked else "Unmask")
            masked = entity.masked
        if entity.data:
            rows.append(entity.data)
            continue
        rows += [WORDS[entity.kind], *(float(value) for value in _emptied(entity))]
        if entity.kind in raw.TEXTS:
            how, more = entity.spacing
            rows += [how, float(more), entity.font, written(entity.words)]
        rows.append("End")
    rows += ["Groupend"] * bool(group)
    return b"".join(row if isinstance(row, bytes) else _line(row, encoding, end) for row in rows)
