"""Opens drawings with Pillow. Importing this registers every format."""

import math

from PIL import Image, ImageFile

import oldcad
from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared import looking, raster
from oldcad.shared.beside import beside


class DrawingImageFile(ImageFile.ImageFile):
    """A drawing from any of the programs. The size in pixels is up to whoever loads it."""

    reader = None  # the format

    def _open(self):
        try:
            data = self.fp.read()
            if not self.reader.accepts(data):
                raise UnknownFormat(f"It isn't a {self.reader.description}")
            self.drawing = self.reader.read(
                data, ImageFile.LOAD_TRUNCATED_IMAGES, beside(self.filename) if self.filename else None
            )
            self._shown = self.drawing
            self._frame = raster.frame(self.drawing)
            missing = raster.missing_parts(self.drawing, self._frame)
        except FormatError as error:
            raise SyntaxError(str(error)) from error
        self._mode = "RGB"
        self._drawn = False
        dpi = raster.usual_dpi(self._frame.millimetres)
        self._dpi = (dpi, dpi)
        # A dot is a pixel at the size that the drawing opens at, and grows with it.
        self._dot = 25.4 / dpi
        self._size = raster.size_at(self._frame.millimetres, self._dpi)
        self.info["dpi"] = self._dpi
        if self.drawing.problem:
            self.info["problem"] = self.drawing.problem
        if self.drawing.notes:
            self.info["notes"] = [str(note) for note in self.drawing.notes]
        if missing:
            self.info["missing"] = missing

    def load(self, *, size=None, dpi=None, show=None):
        """Draw it, given a size in pixels or a DPI for the size that the paper is.

        `show` is what to draw of it, as `oldcad.write` says. It stays that way until it's given another.
        """
        if size is not None and dpi is not None:
            raise ValueError("Specify size or dpi, not both")
        if show is not None:
            self._shown, aim = looking.at(self.drawing, show)
            self._frame = raster.frame(self._shown, aim)
            usual = raster.usual_dpi(self._frame.millimetres)
            self._dpi, self._dot = (usual, usual), 25.4 / usual
        if size is None and dpi is None:
            if self._drawn and show is None:
                return Image.Image.load(self)
            dpi = self._dpi
        lengths = self._frame.millimetres
        if size is not None:
            size = tuple(size)
        else:
            dpi = tuple(dpi) if isinstance(dpi, (tuple, list)) else (dpi, dpi)
            if len(dpi) != 2 or any(not math.isfinite(value) or value <= 0 for value in dpi):
                raise ValueError("DPI must be one or two positive numbers")
            size = raster.size_at(lengths, dpi)
        if len(size) != 2 or any(not isinstance(value, int) or value <= 0 for value in size):
            raise ValueError("Size must be two positive integers")
        Image._decompression_bomb_check(size)
        # A sheet is rarely a whole number of pixels, and isn't stretched to be one.
        scale = tuple(
            pixels / length if dpi is None else density / 25.4
            for pixels, length, density in zip(size, lengths, dpi or size, strict=True)
        )
        self.im = raster.render(self._shown, size, scale, self._dot, self._frame).im
        self._drawn = True
        self._size = size
        if dpi is None:
            self.info.pop("dpi", None)
        else:
            self.info["dpi"] = dpi
        return Image.Image.load(self)


def register(reader):
    """Let Pillow open one of the formats. There's deliberately no save handler: the files hold shapes, not pixels."""
    about = {"format": reader.pillow, "format_description": reader.description, "reader": reader}
    plugin = type(f"{reader.pillow}ImageFile", (DrawingImageFile,), about)
    # Pillow would only show it the first 16 bytes, and most of these programs' files need more of a look than that.
    Image.register_open(plugin.format, plugin)
    Image.register_extensions(plugin.format, list(filter(None, reader.extensions)))


Image.preinit()  # so that Pillow tries the commonest pictures before any of ours
for _reader in oldcad.FORMATS.values():
    if _reader.reads:
        register(_reader)
