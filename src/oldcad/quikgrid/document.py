"""What's in QuikGrid's files, which are all text.

- A `.qg` is its own grid: how many columns and rows there are, a number that was added to every height, where each
  column and row is, and the heights. Those go up the first column, then up the next.
- A `.grd` is the text kind of grid from Surfer, which QuikGrid exports. It only has the first and last place each way,
  and its heights go along the bottom row, then along the next.
- An `.xyz` has a point in each line, which can have a comment after it.
"""

import itertools
import math
import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError

GRID, SURFER, POINTS = "qg", "grd", "xyz"
MAGIC = b"DSAA"
DEGREES = "LatLonData"  # after the numbers in the first line of a grid, if its places are longitudes and latitudes
MISSING = -99999.0  # the height of a node that has none
SURFER_MISSING = 1.7e38  # and in Surfer's own files, which have a number that's a bit more than this
MOST_NODES = 250000  # in a grid, which is far more than the program draws in a useful time
MOST_POINTS = 250000
PER_ROW = 10  # numbers in each line that the program writes
NEAR = 1e-6  # of the heights, for how well the lowest and highest are written
LONGEST = 1000  # letters in a line of points
_NUMBER = re.compile(rb"[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?")
_DEGREES = re.compile(r"([NSEW])(\d+)(\d\d(?:\.\d*)?)")


@dataclass
class Document:
    kind: str
    across: list = field(default_factory=list)  # where each column is
    up: list = field(default_factory=list)  # and each row
    columns: list = field(default_factory=list)  # the heights in each column from the bottom, with None for a gap
    added: float = 0  # to every height in the file, so that the lowest is 0
    degrees: bool = False  # the places are a longitude and a latitude
    points: list = field(default_factory=list)  # pairs of a place and its comment
    problem: str = ""
    data: bytes = field(default=b"", compare=False, repr=False)  # the whole file

    @classmethod
    def parse(cls, data, tolerant=False):
        """Everything in a file. A damaged one raises FormatError, or a tolerant read gives what there is."""
        data = bytes(data)
        if data.startswith(MAGIC):
            return _surfer(data, tolerant)
        if accepts(data) or _looks_damaged(data):
            return _grid(data, tolerant)
        return _points(data, tolerant)

    def to_bytes(self):
        """A grid as the program writes it, whatever kind of file this was read from."""
        lines = [f"{len(self.across)} {len(self.up)} {_written(self.added)}"]
        if self.degrees:
            lines[0] += f" {DEGREES} "
        heights = [
            _written(MISSING if height is None else max(0, height + self.added))
            for column in self.columns
            for height in column
        ]
        for numbers in (map(_written, self.across), map(_written, self.up), heights):
            numbers = list(numbers)
            rows = (numbers[place : place + PER_ROW] for place in range(0, len(numbers), PER_ROW))
            lines += [" ".join(row) + " " for row in rows]
        return "".join(line + "\r\n" for line in lines).encode("ascii")


def _written(value):
    return f"{value + 0.0:.12g}"  # which never has a minus before a 0


def accepts(data):
    """Whether it's a grid. The numbers have to go with each other, as a `.qg` has nothing else to know it by.

    One that's cut short needs the places of all its columns and rows, and half of its heights.
    """
    data = bytes(data)
    if data.startswith(MAGIC):
        sizes = _sizes(data)
        return bool(sizes) and _could_be(*sizes)
    header = _header(data)
    if not header:
        return False
    columns, rows, _, _, start = header
    places, heights = columns + rows, columns * rows
    numbers, _ = _numbers(data, start, places + heights + 1)
    if not places + heights / 2 <= len(numbers) <= places + heights:
        return False
    return _rises(numbers[:columns]) and _rises(numbers[columns:places])


def _looks_damaged(data):
    """Whether it starts like a grid. The first of some points can too, but their lines are usually shorter."""
    header = _header(data)
    words = data[header[-1] : header[-1] + LONGEST].split(b"\n")[0].split() if header else []
    return len(words) >= 4 and all(_number(word) is not None for word in words)


def _could_be(columns, rows):
    return columns >= 2 and rows >= 2 and columns * rows <= MOST_NODES


def _header(data):
    """How many columns and rows a `.qg` has, what was added to its heights, whether it's in degrees, and its length."""
    line, end, _ = data[:200].partition(b"\n")
    words = line.split()
    if not end or not 2 <= len(words) <= 4 or not all(word.isdigit() and len(word) < 7 for word in words[:2]):
        return None
    if len(words) == 4 and words[3].lower() != DEGREES.lower().encode():
        return None
    added = _number(words[2]) if len(words) > 2 else 0
    columns, rows = int(words[0]), int(words[1])
    if added is None or not _could_be(columns, rows):
        return None
    return columns, rows, added, len(words) == 4, len(line) + 1


def _sizes(data):
    words = data[len(MAGIC) : 200].split(maxsplit=2)
    if not data[len(MAGIC) : len(MAGIC) + 1].isspace() or len(words) < 3:
        return None
    if not all(word.isdigit() and len(word) < 7 for word in words[:2]):
        return None
    return int(words[0]), int(words[1])


def _number(word):
    """What a word says, or None if it isn't a number."""
    if len(word) > 50 or not _NUMBER.fullmatch(word):
        return None
    value = float(word)
    return value if math.isfinite(value) else None


def _numbers(data, start, most):
    """The numbers up to the first thing that isn't one, and whether that was all."""
    found = []
    for word in re.finditer(rb"\S+", data[start:]):
        value = _number(word.group())
        if value is None:
            return found, False
        found.append(value)
        if len(found) >= most:
            break
    return found, True


def _rises(places):
    return all(a < b for a, b in itertools.pairwise(places))


class _Problem:
    """Raises FormatError for the first thing that's wrong, or remembers it."""

    def __init__(self, tolerant):
        self.tolerant, self.text = tolerant, ""

    def __call__(self, text):
        if not self.tolerant:
            raise FormatError(text)
        self.text = self.text or text


def _grid(data, tolerant):
    wrong = _Problem(tolerant)
    columns, rows, added, degrees, start = _header(data)
    numbers = _checked(data, start, columns + rows, columns * rows, wrong)
    across, up, heights = numbers[:columns], numbers[columns : columns + rows], numbers[columns + rows :]
    if not _rises(across) or not _rises(up):
        raise FormatError("The columns and rows of the grid aren't in order")
    # Anything less than 0 is a gap, whatever it is.
    heights = [None if height is None or height < 0 else height - added for height in heights]
    found = [heights[place : place + rows] for place in range(0, len(heights), rows)]
    return Document(GRID, across, up, found, added, degrees, problem=wrong.text, data=data)


def _checked(data, start, needed, count, wrong):
    """The numbers that a grid can't be without, and its heights, with None for the ones that aren't there."""
    numbers, good = _numbers(data, start, needed + count + 1)
    if len(numbers) < needed:
        raise FormatError("The grid stops before its heights")
    if not good:
        wrong("There's something in the grid that isn't a number")
    elif len(numbers) < needed + count:
        wrong("The file is cut short")
    elif len(numbers) > needed + count:
        wrong("There's something after the end of the grid")
    return [*numbers[: needed + count], *[None] * (needed + count - len(numbers))]


def _surfer(data, tolerant):
    wrong = _Problem(tolerant)
    sizes = _sizes(data)
    if not sizes or not _could_be(*sizes):
        raise FormatError("The size of the grid can't be right")
    columns, rows = sizes
    sides, heights = 6, columns * rows
    numbers = _checked(data, _after(data, 3), sides, heights, wrong)
    left, right, bottom, top, lowest, highest = numbers[:sides]
    if not left < right or not bottom < top:
        raise FormatError("The grid has no size")
    # Somebody can choose the number for a gap, so it's also one if it's outside of what the file says there is.
    spare = NEAR * max(abs(lowest), abs(highest))
    known = lowest <= highest

    def height(value):
        if value is None or value == MISSING or value >= SURFER_MISSING:
            return None
        return None if known and not lowest - spare <= value <= highest + spare else value

    found = [height(value) for value in numbers[sides:]]
    across = [left + (right - left) * place / (columns - 1) for place in range(columns)]
    up = [bottom + (top - bottom) * place / (rows - 1) for place in range(rows)]
    return Document(SURFER, across, up, [found[place::columns] for place in range(columns)], 0, False,
                    problem=wrong.text, data=data)  # fmt: skip


def _after(data, count):
    """Where the words after the first few start."""
    for word in re.finditer(rb"\S+", data):
        count -= 1
        if not count:
            return word.end()
    return len(data)


def _points(data, tolerant):
    wrong = _Problem(tolerant)
    found = []
    degrees = False
    for line in data.split(b"\n"):
        if len(line) > LONGEST:
            raise FormatError("It isn't a list of points")
        words = line.replace(b",", b" ").split(maxsplit=3)
        if not words:
            continue
        place = [_number(word) for word in words[:3]]
        if len(place) == 3 and place[0] is None:
            north, east = (_degrees(word.decode("latin-1")) for word in words[:2])
            place, degrees = [east, north, place[2]], True
        if len(place) < 3 or None in place:
            if not found:
                raise FormatError("It isn't a list of points")
            wrong("A line doesn't have a point in it")
            continue
        if len(found) >= MOST_POINTS:
            wrong("It has too many points")
            break
        comment = words[3].decode("cp1252", "replace").strip() if len(words) > 3 else ""
        found.append((tuple(place), comment))
    if not found:
        raise FormatError("It isn't a list of points")
    return Document(POINTS, degrees=degrees, points=found, problem=wrong.text, data=data)


def _degrees(word):
    """A latitude or a longitude with its minutes in the last two digits before the point.

    The program leaves out the 0 before less than ten minutes, and then nobody can tell what they are.
    """
    found = _DEGREES.fullmatch(word)
    if not found:
        return None
    side, whole, minutes = found.groups()
    if len(whole) != (2 if side in "NS" else 3):
        raise FormatError("Its latitudes and longitudes don't have all their digits, so they could be several places")
    return (int(whole) + float(minutes) / 60) * (-1 if side in "SW" else 1)
