"""Turns a drawing into a picture or another kind of drawing, or says what it is.

It ends with 0 if all went well, 1 if the file isn't a drawing that it can read, 2 if it was
asked for the wrong thing, 3 if the file is damaged but some of it could be read (and was
drawn), and 4 if a file couldn't be opened or saved.
"""

import argparse
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import oldcad
from oldcad.errors import FormatError
from oldcad.shared import looking

FINE, UNREADABLE, WRONG, DAMAGED, NO_FILE = range(5)
MOST_BYTES = 256 << 20


def main(arguments=None):
    parser = argparse.ArgumentParser(
        prog="oldcad", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("drawing", type=Path)
    parser.add_argument("out", type=Path, nargs="?", help="where to save it, such as plan.png, plan.dch or model.glb")
    parser.add_argument("--format", metavar="NAME", help="which program's kind of drawing to save, such as draftchoice")
    parser.add_argument("--file-version", metavar="NAME", help="which version of it to save, such as 2007 for a DXF")
    parser.add_argument("--info", action="store_true", help="say what the drawing is, and what's missing from it")
    parser.add_argument("--size", type=int, nargs=2, metavar=("WIDTH", "HEIGHT"), help="in pixels, to fit it in")
    parser.add_argument(
        "--show",
        metavar="WHAT",
        type=_part,
        help="for a picture: sheet, all, last, model, the name or number of a sheet, the name of a view, or a part such as 0,0,100,50",
    )
    parser.add_argument("--guides", action="store_true", help="put guide lines in a picture too")
    parser.add_argument("--strict", action="store_true", help="don't save it if anything would be lost")
    parser.add_argument("--version", action="version", version=f"oldcad {_version()}")
    options = parser.parse_args(arguments)
    if not options.out and not options.info:
        parser.error("it needs somewhere to save it, or --info")
    if options.size and min(options.size) < 1:
        parser.error("a picture can't be that small")
    if options.format and not options.out:
        parser.error("--format needs somewhere to save the drawing")
    try:
        writer = oldcad.writer(options.out, options.format) if options.out else None
    except FormatError as error:
        parser.error(str(error))
    if options.file_version and options.file_version.lower() not in (writer.versions if writer else ()):
        there = ", ".join(writer.versions if writer else ()) or "only one"
        parser.error(f"there's no version {options.file_version} of that kind of file to save. There's {there}")
    try:
        if options.drawing.stat().st_size > MOST_BYTES:
            raise FormatError("The file is too big to be a drawing")
        drawing = oldcad.read(options.drawing, tolerant=True)
    except FormatError as error:
        print(f"{options.drawing}: {error}", file=sys.stderr)
        return UNREADABLE
    except OSError as error:
        print(error, file=sys.stderr)
        return NO_FILE
    if options.info:
        print(about(drawing))
    if options.out:
        try:
            notes = oldcad.write(
                drawing,
                options.out,
                options.format,
                options.file_version,
                strict=options.strict,
                size=options.size,
                show=options.show,
                guides=options.guides,
            )
        except ImportError:
            print("Pictures need Pillow, from: pip install oldcad[pillow]", file=sys.stderr)
            return WRONG
        except (FormatError, OSError) as error:
            print(f"{options.out}: {error}", file=sys.stderr)
            return NO_FILE
        for note in notes if writer else [*drawing.notes, *notes]:
            print(note, file=sys.stderr)
    if drawing.problem:
        print(f"{options.drawing}: {drawing.problem}", file=sys.stderr)
        return DAMAGED
    return FINE


def _part(text):
    """What to show: four numbers if it's that, or else a name."""
    try:
        return tuple(map(float, text.split(","))) if text.count(",") == 3 else text
    except ValueError:
        return text


def _version():
    try:
        return version("oldcad")
    except PackageNotFoundError:
        return "that isn't installed"


def about(drawing):
    """A few lines on what a drawing is."""
    everything = list(drawing.everything())
    kinds = {}
    for item in everything:
        kind = item.kind or "empty"
        kinds[kind] = kinds.get(kind, 0) + 1
    lines = [f"Program: {drawing.program}", f"Unit: {drawing.unit or 'unknown'}"]
    for sheet in drawing.sheets:
        name = f"{sheet.name}, " if sheet.name and len(drawing.sheets) > 1 else ""
        front = ", in front" if sheet is drawing.front and len(drawing.sheets) > 1 else ""
        lines.append(f"Sheet: {name}{sheet.size[0]:g} x {sheet.size[1]:g} {sheet.unit}{front}")
    if views := looking.view_names(drawing):
        lines.append(f"Views: {', '.join(views)}")
    lines.append(f"Objects: {len(everything)}")
    lines += [f"  {kind}: {count}" for kind, count in sorted(kinds.items())]
    lines += [f"Note: {note}" for note in drawing.notes]
    if drawing.problem:
        lines.append(f"Problem: {drawing.problem}")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.exit(main())
