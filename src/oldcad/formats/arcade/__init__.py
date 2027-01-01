"""Reads and writes layers, drawings and files of symbols from ARCADE 1.2, for the Atari ST."""

from dataclasses import replace

from oldcad.formats.arcade.convert import convert
from oldcad.formats.arcade.document import DRAWING, LAYER, LAYERS, Document, accepts, kind_of
from oldcad.formats.arcade.write import LIMITS, write
from oldcad.shared.beside import nothing, stays

__all__ = [
    "LIMITS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file.

    A drawing only has the names of its layers. Those are in other files: with it, or in a folder beside that one
    with the name that the drawing says.
    """
    document = Document.parse(data, tolerant)
    if document.kind == DRAWING:
        for number, link in enumerate(document.links[:LAYERS], 1):
            places = (link.title, f"../{link.place}/{link.title}") if stays(link.title) else ()
            found = next(filter(None, (_layer(beside(place), tolerant) for place in places)), None)
            if found:
                document.layers[number] = found
    return convert(document)


def _layer(data, tolerant):
    if not data or kind_of(data) != LAYER:
        return None
    found = Document.parse(data, tolerant)
    return replace(found.layers[1], problem=found.problem)
