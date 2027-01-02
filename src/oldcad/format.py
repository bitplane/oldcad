"""What can be done with a kind of file, whichever program it's from."""

from dataclasses import dataclass
from importlib import import_module

from oldcad.errors import CannotWrite, DamagedFile, FormatError, UnknownFormat
from oldcad.shared.beside import nothing
from oldcad.shared.one_sheet import for_one
from oldcad.shared.redrawn import up_to_date

FIRST = ("",)  # only the first of the format's extensions


@dataclass(frozen=True, repr=False)
class Format:
    """A kind of file. The code that knows about it is only loaded when it's used."""

    name: str  # the short one, such as "draftchoice", which is what its module is called too
    title: str
    description: str
    extensions: tuple  # the one for new files is first, and it's "" if they have none
    writes: tuple = FIRST  # the extensions of new files, or nothing if it can't make any
    versions: tuple = ()  # the names of the ones that a new file can be
    reads: bool = True
    uses_others: bool = False  # some of a drawing can be in other files beside it
    shows: bool = False  # it can be given which part of a drawing to show
    sheets: bool = False  # a file can have several
    pillow: str = ""  # what Pillow calls it, if that's not the short name in capitals

    def __post_init__(self):
        if self.writes == FIRST:
            object.__setattr__(self, "writes", self.extensions[:1])
        if not self.pillow:
            object.__setattr__(self, "pillow", self.name.upper())

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"<Format {self.name}>"

    @property
    def module(self):
        """The code for it."""
        return import_module(f"oldcad.formats.{self.name}")

    @property
    def limits(self):
        """What a drawing is cut down to before it's written, as `oldcad.shared.simplify.Limits`, or None."""
        return getattr(self.module, "LIMITS", None)

    def accepts(self, data):
        """Whether some bytes look like a file of this kind."""
        return self.reads and self.module.accepts(data)

    def read(self, data, tolerant=False, beside=None):
        """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file.

        Some drawings have parts in other files. `beside` is given the name of one, and gives its bytes or None.
        `oldcad.shared.beside` says what the names look like.
        """
        if not self.reads:
            raise UnknownFormat(f"{self} files can only be written")
        others = {"beside": beside or nothing} if self.uses_others else {}
        try:
            drawing = self.module.read(data, tolerant, **others)
        except UnknownFormat:
            raise
        except FormatError as error:
            raise DamagedFile(str(error)) from error
        drawing.format = self.name
        return drawing

    def write(self, drawing, version=None, show=None):
        """The bytes of a new file, and a list of notes on what it couldn't hold."""
        return self._written(self.module.write if self.writes else None, drawing, version, show)

    def write_files(self, drawing, version=None, show=None):
        """The same for a format that needs several files, as a dictionary by what their names end in."""
        if hasattr(self.module, "write_files"):
            return self._written(self.module.write_files, drawing, version, show)
        data, notes = self.write(drawing, version, show)
        return {self.writes[0]: data}, notes

    def _written(self, write, drawing, version, show):
        if not write:
            raise CannotWrite(f"Nothing here writes {self} files")
        if version is not None and version.lower() not in self.versions:
            there = f" There's {listed(self.versions)}" if self.versions else ""
            raise CannotWrite(f"{self} files don't have a version called {version} to write.{there}")
        if show is not None and not self.shows:
            raise CannotWrite(f"Only pictures can show a part of a drawing, and {self} files have all of it")
        more = {"show": show} if show is not None else {}
        drawing = up_to_date(drawing)
        drawing, lost = (drawing, []) if self.sheets or self.shows else for_one(drawing, self.title)
        try:
            made, notes = write(drawing, version.lower(), **more) if version else write(drawing, **more)
            return made, [*lost, *notes]
        except CannotWrite:
            raise
        except FormatError as error:
            raise CannotWrite(str(error)) from error


def listed(names):
    *most, last = sorted(names)
    return f"{', '.join(most)} or {last}" if most else last
