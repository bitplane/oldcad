"""Saves drawings as pictures, such as PNG files."""

import io

from PIL import Image

from oldcad.errors import CannotWrite
from oldcad.model.drawing import Note
from oldcad.shared import raster

# What's said about something that a picture lacks, by the first word of what `raster.missing_parts` says.
MISSING = {
    "font": "font-changed: The letters aren't the right ones, as oldcad doesn't have the {}",
    "symbol": "symbol-lost: The {} isn't in the file",
    "picture": "picture-lost: There's only a frame where the {} goes, as it isn't here or oldcad can't show it",
    "texture": "picture-lost: There's a plain colour where the {} goes, as it isn't here or oldcad can't show it",
    "dimensions": "dimension-changed: The dimensions may look different in the program",
    "pattern": "fill-changed: The {} isn't in the file, so it's plain",
    "line": "dash-changed: The {} isn't in the file, so its lines are plain",
}


def extensions():
    """What the names of pictures can end in."""
    Image.init()
    return {extension for extension, format in Image.registered_extensions().items() if format in Image.SAVE}


def write(drawing, extension, size=None, show=None, guides=False):
    """The bytes of a picture that fits in a size in pixels, and notes on what it lacks."""
    image, missing = raster.draw(drawing, (size, size) if isinstance(size, int) else size, show=show, guides=guides)
    file = io.BytesIO()
    try:
        image.save(file, Image.registered_extensions()[extension])
    except (OSError, ValueError, KeyError) as error:
        raise CannotWrite(f"Pillow can't make a {extension} file of it: {error}") from error
    notes = []
    for part in missing:
        words = MISSING.get(part.split()[0], "object-lost: There are {}")
        notes.append(Note(words.format(part)))
    return file.getvalue(), notes
