"""Looks into the picture files that are in drawings or beside them.

What kind they are and how big doesn't need Pillow, but their pixels do.
"""

import importlib.util
import io
import math
import struct
import warnings
from functools import lru_cache

MOST = 1 << 26  # pixels, as a small file can say that it's enormous
# What Pillow may take a file to be. It knows others that start programs, or need the whole system to help.
KINDS = ("BMP", "DIB", "GIF", "ICO", "JPEG", "PCX", "PNG", "PPM", "TGA", "TIFF")
SIGNS = {b"\x89PNG\r\n\x1a\n": "png", b"\xff\xd8\xff": "jpeg", b"GIF8": "gif", b"BM": "bmp"}
PLAIN_JPEG = 0xC4, 0xC8, 0xCC  # the parts that look like they start a picture, but don't


def kind_of(data):
    """Which kind of file it is, in small letters, or "" if it's none of the usual ones."""
    return next((kind for sign, kind in SIGNS.items() if data.startswith(sign)), "")


def size_of(data):
    """How many pixels wide and high a picture is, or None if nobody can tell."""
    found = None
    try:
        kind = kind_of(data)
        if kind == "png":
            found = struct.unpack_from(">2I", data, 16)
        elif kind == "gif":
            found = struct.unpack_from("<2H", data, 6)
        elif kind == "bmp":
            old = struct.unpack_from("<I", data, 14)[0] == 12
            found = tuple(map(abs, struct.unpack_from("<2H" if old else "<2i", data, 18)))
        elif kind == "jpeg":
            found = _jpeg(data)
        elif image := opened(data):
            found = image.size
    except struct.error:
        return None
    return found if found and all(found) else None


def _jpeg(data):
    at = 2
    while True:
        mark, kind, length = struct.unpack_from(">2BH", data, at)
        if mark != 0xFF:
            return None
        if 0xC0 <= kind <= 0xCF and kind not in PLAIN_JPEG:
            return struct.unpack_from(">2H", data, at + 5)[::-1]
        at += 2 + length


def _has_pillow():
    return importlib.util.find_spec("PIL") is not None


@lru_cache(4)
def opened(data):
    """A picture with its see-through pixels, as Pillow has it, or None if there isn't one or it can't be read."""
    if not data:
        return None
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            with Image.open(io.BytesIO(data), formats=KINDS) as image:
                if image.width * image.height > MOST:
                    return None
                return image.convert("RGBA")
    except Exception:  # noqa: BLE001, as a damaged picture can go wrong in any way
        return None


@lru_cache(64)
def average(data):
    """The red, green and blue that a picture looks like from far away, or None if it can't be read."""
    image = opened(data)
    if not image:
        return None
    from PIL import ImageStat

    # What can't be seen doesn't count.
    seen = image.getchannel("A").point(lambda level: 255 * (level > 127)).convert("1")
    found = ImageStat.Stat(image.convert("RGB"), seen)
    return tuple(map(round, found.mean)) if found.count[0] else None


def has_gaps(data):
    """Whether what's behind a picture shows through any of it."""
    image = opened(data)
    return bool(image) and image.getextrema()[3][0] < 255


@lru_cache(16)
def in_colour(data, rgb):
    """A picture that's been tinted, as a PNG. In white it's the same one."""
    image = opened(data)
    if not image or tuple(rgb) == (255, 255, 255):
        return data
    levels = [round(level * own / 255) for own in rgb for level in range(256)]
    file = io.BytesIO()
    image.point([*levels, *range(256)]).save(file, "PNG")
    return file.getvalue()


@lru_cache(16)
def as_one_of(data, kinds):
    """The same picture as a kind of file that something can read, and which kind, or None if it can't be one.

    One that has to be made is of the first kind. See-through pixels are white in a BMP.
    """
    image = opened(data)
    if (kind := kind_of(data)) in kinds and (image or not _has_pillow()):
        return data, kind
    if not image:
        return None
    if kinds[0] == "bmp":
        from PIL import Image

        image = Image.alpha_composite(Image.new("RGBA", image.size, "white"), image)
    file = io.BytesIO()
    (image if kinds[0] == "png" and has_gaps(data) else image.convert("RGB")).save(file, kinds[0].upper())
    return file.getvalue(), kinds[0]


def is_upright(picture):
    """Whether a shape's place only moves and stretches it, which is all that most old programs can do."""
    place = picture.place
    return place.flat and place.square and not place.mirrored and abs(math.remainder(place.angle, math.tau)) < 1e-6
