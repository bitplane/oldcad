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
    "dumps",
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
    found = {name: format for name, format in writers.items() if extension and extension in format.writes}
    if len(found) > 1 or found and extension in SHARED_EXTENSIONS:
        raise UnknownFormat(f"Several programs use {extension}, so it needs the name of the format: {listed(found)}")
    return next(iter(found.values()), None)


def write(drawing, target, format=None, version=None, *, strict=False, size=None, show=None, guides=False):
    """Save a drawing to a path or a binary file, and give a list of notes on what the format couldn't hold.

    Anything lost raises CannotWrite if it's `strict`, and nothing is saved then.

    The format is the one that the file's name says, or the one that's named, such as "draftchoice".
    Some formats have several versions, and `version` picks one, such as "2007" for a DXF. The
    end of the file's name does too, if there's a version called that.

    A few programs keep a drawing in several files that only have different endings. All of them are saved.

    The name can also be of a picture, such as "plan.png", if there's Pillow. `size` is what to fit that in, in pixels:
    a width and a height, or one number for both.

    `show` is what to have in a picture or an SVG: "sheet", "all", "last" for what was on the screen when the drawing
    was saved, "model" for the drawing itself without its sheets, a `Sheet` or a `SavedView`, the name of a sheet or a
    view, the number of a sheet such as "2", or the left, bottom, right and top of a part of it. Those are in the
    drawing's own units, or on the sheet if it has several views there.

    With `guides` a picture has the guide lines too, which aren't a part of the drawing.
    """
    path = _path_of(target)
    parts, notes = _written(drawing, path, format, version, strict, size, show, guides)
    if not hasattr(target, "write"):
        _save(parts, path)
    else:
        target.write(_only(parts))
    return notes


def dumps(drawing, format, version=None, *, strict=False, size=None, show=None, guides=False):
    """The bytes of a file with a drawing in it. The format is the name of one, or of a kind of picture, such as "png"."""
    return _only(_written(drawing, None, format, version, strict, size, show, guides)[0])


def _written(drawing, path, format, version, strict, size, show, guides):
    """What goes in each file, by what its name ends in, and notes."""
    extension = extension_of(path) if path else ""
    if isinstance(format, str) and format.lower() not in FORMATS:
        extension = f".{format.lower()}"
        found = None
    else:
        found = writer(path or "", format)
    if found:
        if version is None and extension[1:] in found.versions:
            version = extension[1:]
        parts, notes = found.write_files(drawing, version, show)
    else:
        from oldcad.shared import pictures

        if extension not in pictures.extensions():
            there = f"{extension} files" if extension else "a file without the name of its format"
            raise UnknownFormat(f"There's nothing here that writes {there}")
        data, notes = pictures.write(drawing, extension, size, show, guides)
        parts = {extension: data}
    lost = [note for note in notes if note.level == "lost"]
    if strict and lost:
        raise CannotWrite(f"Something would be lost: {'. '.join(map(str, lost))}")
    return parts, notes


def _only(parts):
    if len(parts) > 1:
        raise CannotWrite(f"That's {len(parts)} files, and not one: {', '.join(parts)}")
    return next(iter(parts.values()))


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
    return source.read() if hasattr(source, "read") else Path(source).read_bytes(), _path_of(source)


def _path_of(file):
    """Where a path or an open file is, or None if that isn't known."""
    if hasattr(file, "read") or hasattr(file, "write"):
        file = getattr(file, "name", None)
        return Path(file) if isinstance(file, str) else None  # as it's a number for some
    return Path(file)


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
