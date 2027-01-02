"""Turns what's in a CAD-3D file into the general model."""

from oldcad.formats.cad3d import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import Area, Colour, Fill, Lines, Pen, Place
from oldcad.model.solids import Mesh
from oldcad.shared import atari

PROGRAM = "CAD-3D"
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
LEVEL = 34  # for each of the 7 steps that the computer has
SHADES = 7  # of each of the two colours
# The file doesn't say which two colours they are. The program starts with red and blue.
PALETTE = [(LEVEL * shade, 0, 0) for shade in range(1, SHADES + 1)]
PALETTE += [(0, 0, LEVEL * shade) for shade in range(1, SHADES + 1)]
FAR = 450  # how far from the middle the camera is when a file's opened, measured on the screen
LAYER = VIEW = 1
CAMERA = Place(x=(0, 0, 1), y=(1, 0, 0), z=(0, 1, 0), eye=(0, 0, FAR))  # which looks at the right side
PEN = Pen(colour=Colour(rgb=BLACK))
SIDES = 4, 2, 1  # from the first point to the second, to the third, and back


def convert(document):
    """The drawing in a file. Each object has a mesh for each of its colours."""
    # Of the two papers that the program has, black lines only show on the white one.
    new = drawing.Drawing(PROGRAM, [], paper=WHITE, problem=document.problem, source=document)
    new.layers[LAYER] = drawing.Layer(LAYER, Colour(rgb=PALETTE[SHADES - 1]))
    if isinstance(document, raw.Film):
        return _film(document, new)
    new.views[VIEW] = drawing.View("Camera", turn=CAMERA)
    for number, solid in enumerate(document.solids, 1):
        shapes = [_mesh(solid, colour, places) for colour, places in looks(solid).items()]
        name = name_of(solid)
        new.objects.append(drawing.Object(number, "object", LAYER, VIEW, shapes=shapes, name=name, source=solid))
    return new


def name_of(solid):
    return atari.decode(solid.name.split(b"\0")[0])


def looks(solid):
    """The places of the triangles that have each colour."""
    found = {}
    for place, face in enumerate(solid.faces):
        found.setdefault(face[4], []).append(place)
    return found


def _mesh(solid, colour, places):
    numbers = {}
    faces = [[numbers.setdefault(point, len(numbers)) for point in solid.faces[place][:3]] for place in places]
    # An object from before the program had these, where none of them show, gets them all.
    old = not any(face[3] for face in solid.faces)
    hidden = [[not (old or solid.faces[place][3] & side) for side in SIDES] for place in places]
    rgb = PALETTE[colour - 1] if 0 < colour <= len(PALETTE) else WHITE if colour else BLACK
    mesh = Mesh([solid.points[point] for point in numbers], faces, PEN, Fill(Colour(rgb=rgb)))
    mesh.hidden = hidden if any(map(any, hidden)) else []
    return mesh


def _film(document, new):
    """Only the first picture shows, as the others are in the same place."""
    coloured = document.screen == 0
    high = 200 if coloured else 400
    if coloured:
        new.paper = BLACK
    wires = Pen(colour=Colour(rgb=WHITE if coloured else BLACK))
    for number, picture in enumerate(document.pictures, 1):
        shapes = []
        for sides, colour, corners in picture:
            points = [(x, high - y) for x, y in corners[:3]]
            ends = [[points[place], points[(place + 1) % 3]] for place, side in enumerate(SIDES) if sides & side]
            if document.way != raw.WIRES:
                rgb = new.paper
                if document.way != raw.HIDDEN:
                    rgb = _level(document.colours[colour]) if coloured else (255 * (16 - colour) // 16,) * 3
                shapes.append(Area([points], Fill(Colour(rgb=rgb)), None))
            if document.way != raw.SOLID and ends:
                shapes.append(Lines(ends, PEN if document.way == raw.OUTLINED else wires))
        new.objects.append(drawing.Object(number, "picture", LAYER, shapes=shapes, visible=number == 1, source=picture))
    if len(document.pictures) > 1:
        new.note(
            f"picture-lost: It's an animation with {len(document.pictures)} pictures, and only the first one shows"
        )
    return new


def _level(colour):
    """What one of the computer's colours looks like."""
    return tuple((colour >> shift & 7) * LEVEL for shift in (8, 4, 0))
