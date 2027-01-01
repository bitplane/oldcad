"""Reads drawings from old CAD programs."""

from pathlib import Path

from oldcad import (
    allycad,
    anim8or,
    arcade,
    arcon,
    autosketch,
    autosketch2,
    caddraw,
    cadgem,
    cadintosh,
    cadm,
    cadprofessional,
    cadvantage,
    clariscad,
    cobra,
    deltacad,
    desi,
    designcad,
    designworkshop,
    drafix,
    draftchoice,
    dxf,
    easycad,
    easymodel,
    epanet,
    fastcad,
    felixcad,
    firstcadd,
    floorplan3d,
    floorplanplus,
    gem,
    gigacad,
    gltf,
    homearchitect,
    homebuilders,
    homeplan,
    homeplandos,
    justcad,
    jwcad,
    keycad,
    landscape,
    macdraft,
    magnificad,
    malzkassner,
    mastercad,
    mcad,
    microcad,
    microcadam,
    minicad,
    minidraft,
    mtcad,
    multicad,
    northcad,
    pcdraftcad,
    powercadd,
    protocad,
    quikgrid,
    radcad,
    risccad,
    stcad,
    studentcad,
    sunsetcad,
    supercad,
    svg,
    tcady,
    technobox,
    thinking2d,
    tigercad,
    turbocad,
    turbodraw,
    versacadmac,
    visualcadd,
    winrail,
    xcad,
    xtrkcad,
    zpcad,
)
from oldcad.errors import FormatError

FORMATS = (
    xcad,
    draftchoice,
    minicad,
    clariscad,
    deltacad,
    powercadd,
    protocad,
    macdraft,
    allycad,
    autosketch,
    felixcad,
    tigercad,
    technobox,
    turbocad,
    risccad,
    autosketch2,
    microcadam,
    drafix,
    gem,
    magnificad,
    malzkassner,
    versacadmac,
    microcad,
    justcad,
    keycad,
    homeplan,
    homeplandos,
    turbodraw,
    multicad,
    minidraft,
    studentcad,
    cadprofessional,
    stcad,
    anim8or,
    thinking2d,
    northcad,
    mcad,
    jwcad,
    mtcad,
    visualcadd,
    winrail,
    cadintosh,
    fastcad,
    easycad,
    designcad,
    designworkshop,
    radcad,
    firstcadd,
    caddraw,
    floorplan3d,
    floorplanplus,
    landscape,
    cadvantage,
    pcdraftcad,
    desi,
    arcade,
    supercad,
    mastercad,
    sunsetcad,
    arcon,
    zpcad,
    easymodel,
    cobra,
    cadgem,
    cadm,
    gigacad,
    epanet,
    xtrkcad,
    homearchitect,
    tcady,
    quikgrid,
    homebuilders,
    dxf,
)
# Each of these belongs to many programs, whose files have nothing else in common.
SHARED_EXTENSIONS = (".cad", ".drw", ".dwg", ".mpg", ".obj", ".pln")

__all__ = ["FORMATS", "FormatError", "identify", "name_of", "read", "write", "writer"]


def _load(source):
    if isinstance(source, (bytes, bytearray, memoryview)):
        return bytes(source)
    return source.read() if hasattr(source, "read") else Path(source).read_bytes()


def identify(source):
    """The modules for the formats that a file could be in, going by what's in it. There's hardly ever more than one."""
    data = _load(source)
    return [reader for reader in FORMATS if reader.accepts(data)]


def read(source, tolerant=False):
    """Read a drawing from a path, a binary file or bytes, as an `oldcad.drawing.Drawing`.

    A damaged file raises FormatError. A tolerant read gives what's there before the damage.
    """
    data = _load(source)
    problem = FormatError("Not a drawing from any program that oldcad reads")
    for reader in identify(data):
        try:
            return read_as(reader, data, tolerant, source)
        except FormatError as error:
            problem = error
    raise problem


def read_as(reader, data, tolerant=False, source=None):
    """Read a drawing with the module for its format. If that needs other files, they're found from the drawing's path."""
    if source and isinstance(source, (str, Path)) and getattr(reader, "USES_FOLDER", False):
        return reader.read(data, tolerant, folder=Path(source).parent)
    if source and isinstance(source, (str, Path)) and getattr(reader, "USES_PATH", False):
        return reader.read(data, tolerant, path=Path(source))
    return reader.read(data, tolerant)


def name_of(format):
    """The short name of a format, such as "draftchoice"."""
    return format.__name__.rpartition(".")[2]


def writer(path, name=None):
    """The module that writes a format, given its name or the name of a file, or None if nothing writes files like that.

    A file's name has the first of the format's extensions. If other programs use that one too, it can't
    be told which of them is meant, so it raises FormatError until it's given the format's name.
    """
    writers = {name_of(format): format for format in (*FORMATS, svg, gltf) if hasattr(format, "write")}
    if name is not None:
        if name.lower() not in writers:
            raise FormatError(f"There's no format called {name} to write. There's {_listed(writers)}")
        return writers[name.lower()]
    extension = extension_of(path)
    found = {name: format for name, format in writers.items() if extension in _written(format)}
    if len(found) > 1 or found and extension in SHARED_EXTENSIONS:
        raise FormatError(f"Several programs use {extension}, so it needs the name of the format: {_listed(found)}")
    return next(iter(found.values()), None)


def _written(format):
    """The extensions that a format's new files can have, which is only the first unless it says."""
    return getattr(format, "WRITES", format.EXTENSIONS[:1])


def extension_of(path):
    """What the end of a name says a file is. RISC OS has a type for that, which is after a comma elsewhere."""
    name, comma, kind = Path(path).name.lower().rpartition(",")
    if name and len(kind) == 3 and set(kind) <= set("0123456789abcdef"):
        return comma + kind
    return Path(path).suffix.lower()


def _listed(names):
    *most, last = sorted(names)
    return f"{', '.join(most)} or {last}" if most else last


def write(drawing, path, format=None, version=None):
    """Save a drawing, and give a list of notes on what the format couldn't hold.

    The format is the one that the file's name says, or the one that's named, such as "draftchoice".
    Some formats have several versions, and `version` picks one, such as "2007" for a DXF. The
    end of the file's name does too, if there's a version called that.

    A few programs keep a drawing in several files that only have different endings. All of them are saved.
    """
    module = writer(path, format)
    if not module:
        raise FormatError(f"There's nothing here that writes {extension_of(path) or 'files without an extension'}")
    versions = getattr(module, "VERSIONS", {})
    if version is not None and version.lower() not in versions:
        there = f" There's {_listed(versions)}" if versions else ""
        raise FormatError(f"{module.NAME} files don't have a version called {version} to write.{there}")
    if version is None and extension_of(path)[1:] in versions:
        version = extension_of(path)[1:]
    if hasattr(module, "write_files"):
        files, notes = module.write_files(drawing)
        return _save_files(files, Path(path), notes)
    data, notes = module.write(drawing, version.lower()) if version else module.write(drawing)
    Path(path).write_bytes(data)
    return notes


def _save_files(files, path, notes):
    """Save the files of a drawing, the first with the name that was asked for. The others have capitals if that does."""
    (_, first), *others = files.items()
    path.write_bytes(first)
    for ending, data in others:
        path.with_suffix(ending.upper() if path.suffix.isupper() else ending).write_bytes(data)
    return notes
