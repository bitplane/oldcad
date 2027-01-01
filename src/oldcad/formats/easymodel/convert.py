"""Turns what's in an Easymodel file into the general model."""

import ntpath

from oldcad.model import drawing
from oldcad.model.shapes import Colour, Fill, Place
from oldcad.model.solids import SMOOTH, Mesh

PROGRAM = "Easymodel"
PAPER = (212, 212, 212)  # behind everything, until somebody changes the settings of the program
SHINES = 0.9, 0.67, 0.54, 0  # for each kind of reflection, measured on the program's screen
FRONT = 1  # the view that it starts with, and makes its own pictures of


def convert(document):
    """The drawing in a file. Each object is a mesh for each of its looks."""
    new = drawing.Drawing(PROGRAM, [], paper=PAPER, up="y", problem=document.problem, source=document)
    new.views[FRONT] = drawing.View("Front", turn=Place())
    for number, faces in objects(document).items():
        shapes = [_mesh(document, [faces[place] for place in places]) for places in looks(faces)]
        new.objects.append(drawing.Object(number + 1, "object", view=FRONT, shapes=shapes, source=faces))
    missing = {face.picture for face in document.faces if face.picture}
    if missing and not document.alone:
        new.note(
            "picture-lost: The pictures on the faces aren't in the file, so they have plain colours", count=len(missing)
        )
    return new


def objects(document):
    """The faces of each object, by its number."""
    found = {}
    for face in document.faces:
        found.setdefault(face.number, []).append(face)
    return found


def looks(faces):
    """The places in a list of the faces that look the same."""
    found = {}
    for place, face in enumerate(faces):
        found.setdefault((face.colour, face.picture, face.smooth, face.light), []).append(place)
    return list(found.values())


def _mesh(document, faces):
    first = faces[0]
    points = {}
    corners = [
        [points.setdefault((x, 0 - y, z), len(points)) for x, y, z in reversed(face.corners)]  # so that there's no -0
        for face in faces
    ]
    name = ""
    if 0 < first.picture <= len(document.pictures):
        name = ntpath.basename(document.pictures[first.picture - 1])
    shine = SHINES[first.light] if 0 <= first.light < len(SHINES) else None
    fill = Fill(Colour(rgb=first.colour), pattern=name, shine=shine)
    return Mesh(list(points), corners, None, fill, SMOOTH if first.smooth else 0)
