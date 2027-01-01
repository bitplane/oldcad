"""The figures of furniture, windows and so on, which are in files that come with the program.

A drawing only has the page and the number of each one. The program has a file for every page, in a folder called
Figures beside its own drawings.
"""

from dataclasses import dataclass, field
from pathlib import Path

from oldcad.formats.homeplan import document as raw

FOLDER = "figures"
BIGGEST = 5_000_000  # bytes, which is over ten times the biggest of them
FILES = dict(
    enumerate(
        (
            *("Furniture.fg", "Kitchen Appliances.fg", "Cabinets.fg", "Bath Fixtures.fg", "EuroBath.fg"),
            *("Yard & Garden.fg", "Office.fg", "Utilities and Tools.fg", "Plumbing.fg", "Electrical.fg"),
            *("IndustrialElectric.fg", "HVAC.fg", "Alarm1.fg", "Alarm2.fg", "FireFigs.fg", "MiscSymbols.fg"),
            *("PitchFig.fg", "Window1.fg", "Window2.fg", "Window3.fg", "MetWin1.fg", "MetWin2.fg", "MetWin3.fg"),
            *("ItalianWin.fg", "page 25", "Doors.fg", "TheaterLib.fg", "Lovered_elev.fg", "Bifold_plan_view.fg"),
            "Cafe_elev.fg",
        ),
        1,
    )
)
PAGES = {name: page for page, name in FILES.items()}


@dataclass(frozen=True)
class Figure:
    """One of them, whose records are in steps from its top left corner."""

    page: int
    number: int  # its place on the page
    section: str
    name: str
    size: tuple
    records: list = field(repr=False, compare=False)


def file_of(page):
    """The name of the file that a page is in, or of the page if the program has no file for it."""
    return FILES.get(page, f"page {page}")


def name_of(page, number):
    """What a figure is called if its file isn't there."""
    return f"{file_of(page)}/{number}"


def numbers_of(name):
    """The page and number in a name like that, or None if it's something else."""
    file, _, number = name.rpartition("/")
    page = PAGES.get(file, file.removeprefix("page "))
    try:
        found = int(page), int(number)
    except ValueError:
        return None
    return found if name_of(*found) == name and max(map(abs, found)) < 2**31 else None


def parse(data):
    """The figures in one of the program's files, by their page and number."""
    found, figure, section, count = {}, None, None, 0
    for place in range(0, len(data) - raw.SIZE + 1, raw.SIZE):
        record = raw.Record(data[place : place + raw.SIZE])
        if record.kind != raw.HEADER:
            if figure:
                figure.records.append(record)
            continue
        name = record.words(raw.CAPTION, raw.MOST_WORDS).decode("cp1252", "replace")
        page, _, wide, high = record.numbers(1, 4)
        if section is None:
            section = name  # the first is only for the title of the page
        elif wide or high or figure is None or any(figure.size):
            # Where there are two empty ones in a row, the program only counts one.
            figure = found[page, count] = Figure(page, count, section, name, (wide, high), [])
            count += 1
    return found


def load(folder, pages):
    """The figures on some pages, from the files that are with a drawing or in a Figures folder there or beside it."""
    found = {}
    for page in sorted({*pages} & {*FILES}):
        try:
            path = _find(Path(folder).absolute(), FILES[page].lower())
            if path and path.stat().st_size <= BIGGEST:
                found |= {key: figure for key, figure in parse(path.read_bytes()).items() if key[0] == page}
        except OSError:
            continue
    return found


def _find(folder, name):
    """A file, whatever capitals it has, or None."""
    beside = [path for path in (*_inside(folder), *_inside(folder.parent)) if path.name.lower() == FOLDER]
    for place in (folder, *beside):
        for path in _inside(place):
            if path.name.lower() == name and path.is_file():
                return path
    return None


def _inside(folder):
    return sorted(folder.iterdir()) if folder.is_dir() else []
