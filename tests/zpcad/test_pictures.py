"""Our pictures against the program's screen."""

from pathlib import Path

from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad import raster
from oldcad.zpcad import document as raw

DATA = Path(__file__).parents[1] / "data" / "zpcad-atari"
WIDE, TOP, LOW = 574, 17, 383  # the part of the screen that has the drawing
SCREEN = WIDE, 400
POINTER = 545, 353, WIDE, LOW


def dark(picture):
    found = ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128)).crop((0, 0, *SCREEN))
    found.paste(0, (0, 0, WIDE, TOP))
    found.paste(0, (0, LOW - 1, *SCREEN))
    found.paste(0, POINTER)
    return found


def ours_and_theirs(path, screen):
    drawing = oldcad.read(path)
    left, bottom, height = drawing.source.setting(raw.AREA, 3)
    dot = height * 1.568306 / WIDE
    frame = raster.frame(drawing)
    frame.box = left, bottom + height - (SCREEN[1] - TOP) * dot, left + WIDE * dot, bottom + height + TOP * dot
    with Image.open(screen) as picture:
        return dark(raster.render(drawing, SCREEN, (1 / dot,) * 2, dot, frame)), dark(picture)


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


def differences(path, screen):
    ours, theirs = ours_and_theirs(path, screen)
    assert ours.getbbox()
    return alone(ours, theirs), alone(theirs, ours)
