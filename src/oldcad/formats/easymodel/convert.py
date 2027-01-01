"""Turns what's in an Easymodel file into the general model."""

from oldcad.model import drawing
from oldcad.model.shapes import Colour, Fill, Place, Texture
from oldcad.model.solids import SMOOTH, Mesh
from oldcad.shared import pixels, textures
from oldcad.shared.beside import linked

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
    used = {shape.fill.texture for item in new.objects for shape in item.shapes if shape.fill.texture}
    if missing := [texture for texture in used if not texture.data]:
        new.note(textures.NOT_HERE, count=len(missing))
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
    texture, spots = None, []
    if 0 < first.picture <= len(document.pictures):
        name = document.pictures[first.picture - 1]
        texture = Texture(linked(document.beside, name) or b"", name)
        if size := pixels.size_of(texture.data):
            spots = [[(x / size[0], 1 - y / size[1]) for x, y in reversed(face.places)] for face in faces]
    shine = SHINES[first.light] if 0 <= first.light < len(SHINES) else None
    # The colour of a face only shows if its picture doesn't.
    colour = textures.WHITE if spots else Colour(rgb=first.colour)
    fill = Fill(colour, shine=shine, texture=texture)
    return Mesh(list(points), corners, None, fill, SMOOTH if first.smooth else 0, on_texture=spots)
