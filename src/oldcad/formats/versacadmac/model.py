"""Reads the models from VersaCAD's 3D program, which are written as text.

The lists in it are inside each other, and each starts with what it is. Segments have names, with other
segments or some polygons in them. There's one for each of the four views, and the model is in the first
of those. In that there's one for each drawing that it was made from, with one for each colour.
"""

import math
import re

from oldcad.errors import FormatError, UnknownFormat
from oldcad.model import drawing
from oldcad.model.shapes import Colour, Fill, Pen, Place
from oldcad.model.solids import Mesh
from oldcad.shared.macfile import MacFile, is_wrapped

MAC_TYPE, MAC_CREATOR = b"3D  ", b"VC3D"
START = b";; HMF V1.0 TEXT"
VIEWS = "vauxilary", "vfront", "vtop", "vrside"  # the first can be turned, and is spelled like that
MODEL = "/include library/object"
LOOKED_AT = 1 << 13  # bytes that the first view has to start in
DEEPEST = 100
MOST_VALUES = 100000  # in one list
TOKEN = re.compile(rb'"([^"]*)"|([()])|([^\s()"]+)')
IGNORED = (
    *("Window", "Driver_Options", "Heuristics", "Metafile", "Front", "Segment", "Camera", "Handedness", "Visibility"),
    *("User_Value", "Distant_Light", "Include_Segment", "Color_By_Value", "Polygon"),
)


def accepts(content):
    if is_wrapped(content, (MAC_TYPE,)):
        return content[69:73] == MAC_CREATOR
    if not content.startswith(START[: max(len(content), 1)]):
        return False
    return len(content) <= len(START) or any(f'"{view}"'.encode() in content[:LOOKED_AT] for view in VIEWS)


def read(content, tolerant=False):
    if not accepts(content):
        raise UnknownFormat("Not a VersaCAD model")
    reader = _Reader(MacFile.parse(content, (MAC_TYPE,)).data)
    try:
        reader.run()
    except FormatError as error:
        if not tolerant:
            raise
        reader.new.problem = str(error)
    return reader.finish()


class _Reader:
    def __init__(self, data):
        self.data = data
        self.new = drawing.Drawing("VersaCAD 3D", [])
        self.cameras, self.shows, self.edges = {}, {}, {}  # by the names of the views
        self.segments = []  # the names of the ones that it's in
        self.colours = {}  # for the faces in a segment
        self.meshes = {}  # points and faces, by the names of the drawing and the colour

    def run(self):
        """Go through the lists, which are only kept until they end."""
        lists = []
        for found in TOKEN.finditer(self.data, len(START)):
            text, bracket, word = found.groups()
            if bracket == b"(":
                if len(lists) >= DEEPEST:
                    raise FormatError("There are too many lists inside each other")
                lists.append([None])
            elif bracket:
                if not lists:
                    raise FormatError("There's a bracket too many")
                self.end(lists.pop(), lists)
            elif not lists:
                raise FormatError("There's something outside of the lists")
            elif text is not None:
                text = re.sub(rb"[\r\n]", b"", text).decode("mac_roman")
                lists[-1].append(text)
                if lists[-1][0] == "Segment" and len(lists[-1]) == 2:
                    self.segments.append(text)
            elif lists[-1][0] is None and len(lists[-1]) == 1 and word[:1].isalpha():
                lists[-1][0] = word.decode("mac_roman")
            else:
                lists[-1].append(_number(word))
            if lists and len(lists[-1]) > MOST_VALUES:
                raise FormatError("There's too much in a list")
        if lists:
            raise FormatError("The file is cut short")

    def end(self, values, outside):
        kind, *values = values
        view = self.segments[0] if len(self.segments) == 1 else None
        if kind is None:
            # A point, or a list of points or of anything else. Only the ones in a list with a name matter.
            if outside and values:
                outside[-1] += [tuple(values)] if not isinstance(values[0], tuple) else values
            return
        if kind == "Segment" and values and isinstance(values[0], str):
            self.segments.pop()
        elif kind == "Polygon":
            self.polygon(values)
        elif kind == "Camera" and view:
            self.cameras[view] = _turn(values)
        elif kind == "Visibility" and view:
            self.shows[view] = str(values[:1])
        elif kind == "Color_By_Value" and len(values) == 5 and values[1] == "RGB":
            rgb = tuple(round(255 * min(1, max(0, value))) for value in values[2:] if isinstance(value, float))
            if len(rgb) == 3 and "Edge" in values[0] and view:
                self.edges[view] = rgb
            elif len(rgb) == 3 and "Face" in values[0]:
                self.colours[tuple(self.segments)] = rgb
        elif kind not in IGNORED:
            self.new.note("object-lost: There's a kind of object that oldcad doesn't know")

    def polygon(self, points):
        if any(not isinstance(point, tuple) or len(point) != 3 for point in points) or len(points) < 3:
            raise FormatError("There's a polygon that isn't made of points")
        if any(not isinstance(value, float) for point in points for value in point):
            raise FormatError("There's a polygon that isn't made of points")
        places, faces = self.meshes.setdefault(tuple(self.segments), ({}, []))
        faces.append([places.setdefault(point, len(places)) for point in points])

    def finish(self):
        known = [view for view in VIEWS if view in self.cameras]
        shown = [view for view in known if self.shows.get(view) != "['off']"]
        view = (shown or known or VIEWS)[0]
        faces_shown, edge = "faces=off" not in self.shows.get(view, ""), self.edges.get(view, (0, 0, 0))
        for number, (names, (places, faces)) in enumerate(self.meshes.items(), 1):
            inside = names[names.index(MODEL) + 1 :] if MODEL in names else names
            rgb = self.colours.get(names, (0, 0, 0))
            colour = re.fullmatch(r"seg(\d{1,4})", names[-1]) if names else None
            fill = Fill(Colour(int(colour[1]) if colour else None, rgb)) if faces_shown else None
            mesh = Mesh(list(places), faces, Pen(colour=Colour(rgb=edge)), fill)
            name = inside[0] if inside else ""
            self.new.objects.append(drawing.Object(number, "solid", view=1, shapes=[mesh], name=name))
        self.new.views[1] = drawing.View("model", turn=self.cameras.get(view))
        return self.new


def _number(word):
    try:
        value = float(word)
    except ValueError:
        raise FormatError("There's a number that isn't one") from None
    if not abs(value) < 1e100:
        raise FormatError("There's a number that can't be right")
    return value


def _turn(values):
    """How to turn the model so that it's seen as the camera does, from three points."""
    points = values[:3]
    if len(points) < 3 or any(not isinstance(point, tuple) or len(point) != 3 for point in points):
        return None
    if any(not isinstance(value, float) for point in points for value in point):
        return None
    start, end, up = points  # where it is, what it looks at, and which way is up
    back = _unit([a - b for a, b in zip(start, end, strict=True)])
    right = back and _unit(_cross(up, back))
    if not right:
        return None
    return Place((0, 0, 0), *zip(right, _cross(back, right), back, strict=True))


def _cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def _unit(vector):
    size = math.hypot(*vector)
    return [value / size for value in vector] if size > 1e-12 else None
