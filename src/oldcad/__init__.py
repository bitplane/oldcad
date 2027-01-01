"""Reads drawings from old CAD programs, and writes them."""

from pathlib import Path

from oldcad.errors import CannotWrite, DamagedFile, FormatError, UnknownFormat
from oldcad.format import Format, listed
from oldcad.formats import FORMATS, SHARED_EXTENSIONS
from oldcad.shared import beside as files

__all__ = [
    "FORMATS",
    "CannotWrite",
    "DamagedFile",
    "Format",
    "FormatError",
    "UnknownFormat",
    "identify",
    "read",
    "write",
    "writer",
]


def identify(source):
    """The formats that a file could be in, going by what's in it. There's hardly ever more than one."""
    data, _ = _load(source)
    return [format for format in FORMATS.values() if format.accepts(data)]


def read(source, *, format=None, tolerant=False, beside=None):
    """Read a drawing from a path, a binary file or bytes, as an `oldcad.model.drawing.Drawing`.

    What's in the file says which program it's from, unless there's the name of a format.

    A damaged file raises DamagedFile. A tolerant read gives what's there before the damage.

    Some programs kept parts of a drawing in other files. They're found beside the drawing if it has a path. For one
    from anywhere else, such as a zip, `beside` is given their names and gives their bytes, or None. What the names
    look like is in `oldcad.shared.beside`.
    """
    data, path = _load(source)
    if beside is None and path:
        beside = files.beside(path)
    if format is not None:
        return _named(format, FORMATS).read(data, tolerant, beside)
    extension = extension_of(path) if path else ""
    problem = UnknownFormat("Not a drawing from any program that oldcad reads")
    # The likeliest are first, so that the others don't have to be loaded.
    for likely in sorted(FORMATS.values(), key=lambda each: extension not in each.extensions):
        if likely.accepts(data):
            try:
                return likely.read(data, tolerant, beside)
            except FormatError as error:
                problem = error
    raise problem


def writer(path, format=None):
    """The format to save a file in, given its name or the format's own, or None if nothing writes files like that.

    If several programs use the same extension, it can't be told which of them is meant. That raises
    UnknownFormat until it's given the format's name.
    """
    writers = {format.name: format for format in FORMATS.values() if format.writes}
    if format is not None:
        return _named(format, writers)
    extension = extension_of(path)
    found = {name: format for name, format in writers.items() if extension in format.writes}
    if len(found) > 1 or found and extension in SHARED_EXTENSIONS:
        raise UnknownFormat(f"Several programs use {extension}, so it needs the name of the format: {listed(found)}")
    return next(iter(found.values()), None)


def write(drawing, path, format=None, version=None):
    """Save a drawing, and give a list of notes on what the format couldn't hold.

    The format is the one that the file's name says, or the one that's named, such as "draftchoice".
    Some formats have several versions, and `version` picks one, such as "2007" for a DXF. The
    end of the file's name does too, if there's a version called that.

    A few programs keep a drawing in several files that only have different endings. All of them are saved.
    """
    format, extension = writer(path, format), extension_of(path)
    if not format:
        raise UnknownFormat(f"There's nothing here that writes {extension or 'files without an extension'}")
    if version is None and extension[1:] in format.versions:
        version = extension[1:]
    parts, notes = format.write_files(drawing, version)
    _save(parts, Path(path))
    return notes


def extension_of(path):
    """What the end of a name says a file is. RISC OS has a type for that, which is after a comma elsewhere."""
    name, comma, kind = Path(path).name.lower().rpartition(",")
    if name and len(kind) == 3 and set(kind) <= set("0123456789abcdef"):
        return comma + kind
    return Path(path).suffix.lower()


def _load(source):
    """What's in a file, and where it is if that's known."""
    if isinstance(source, (bytes, bytearray, memoryview)):
        return bytes(source), None
    if not hasattr(source, "read"):
        return Path(source).read_bytes(), Path(source)
    name = getattr(source, "name", None)  # which is a number for some
    return source.read(), Path(name) if isinstance(name, str) else None


def _named(format, known):
    if isinstance(format, Format):
        format = format.name
    if format.lower() not in known:
        raise UnknownFormat(f"There's no format called {format} here. There's {listed(known)}")
    return known[format.lower()]


def _save(parts, path):
    """Save the files of a drawing, the first with the name that was asked for. The others have capitals if that does."""
    (_, first), *others = parts.items()
    path.write_bytes(first)
    for ending, data in others:
        path.with_suffix(ending.upper() if path.suffix.isupper() else ending).write_bytes(data)
