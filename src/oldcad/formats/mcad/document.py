"""What's in an mCAD file, which is text.

Each object is the points of one line, with a pair of numbers to a row. Then there can be `*L` with the number of a
line style, `*>` if the next object is in the same group, and `*C` with the number of a pen. An empty row ends it, and
so does one with words, which the program passes over.
"""

import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError

SOLID, USUAL_PEN = 0, 4
MOST_DATA = 1000000  # points in a file, which is far more than an Amiga had room for
FURTHEST = 9e18  # is as big as the program's numbers get
LONGEST = 200  # letters in a row that belongs to a drawing, with a comment

_NUMBER = rb"-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d{1,3})?"
_POINT = re.compile(rb"[ \t]*(%b)[ \t]+(%b)(?=\s|$)" % (_NUMBER, _NUMBER))
_SETTING = re.compile(rb"\*([CL])[ \t]*(\d{1,4})(?=\s|$)")
_WORDS = re.compile(rb"[A-Za-z;#!/(\"'][\t -~]*\r?\n?")
_JOINED = re.compile(rb"\*>(?=\s|$)")


@dataclass
class Record:
    """One object, with the rows that it was read from if it came from a file."""

    points: list
    style: int = SOLID
    pen: int = USUAL_PEN
    joined: bool = False  # to the next one, in a group
    rows: bytes = field(default=b"", compare=False, repr=False)

    def to_bytes(self):
        if self.rows:
            return self.rows
        found = [f"{x:.5f} {y:.5f}" for x, y in self.points]
        if self.style != SOLID:
            found.append(f"*L {self.style}")
        if self.joined:
            found.append("*>")
        return "\n".join([*found, f"*C {self.pen}", "", ""]).encode()


@dataclass
class Document:
    records: list
    end: bytes = field(default=b"", compare=False, repr=False)  # whatever comes after the last object
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        """Everything in a file. A damaged one raises FormatError, or a tolerant read skips what's wrong with it."""
        return _Parser(data, tolerant).run()

    def to_bytes(self):
        return b"".join(record.to_bytes() for record in self.records) + self.end


def accepts(data):
    """Whether it starts with an object that has a pen, as each of the program's own does.

    An empty drawing is an empty file, which could be anything's.
    """
    points, looks = 0, set()
    start = 0
    while start < len(data):
        end = data.find(b"\n", start, start + LONGEST)
        if end < 0 and len(data) - start > LONGEST:
            return False
        row = data[start:] if end < 0 else data[start:end]
        start = len(data) if end < 0 else end + 1
        if not row.strip():
            if points:
                break
        elif _POINT.match(row):
            if looks:
                break
            points += 1
        elif points and (setting := _SETTING.match(row) or _JOINED.match(row)):
            if setting[0][:2] in looks:
                return False
            looks.add(setting[0][:2])
        else:
            return False
    return b"*C" in looks


class _Parser:
    def __init__(self, data, tolerant):
        self.data, self.tolerant = data, tolerant
        self.records, self.problem = [], ""
        self.record, self.marked = Record([]), False
        self.start, self.place = 0, 0  # of the rows of this object, and of the next one
        self.count = 0

    def run(self):
        data = self.data
        ended = False  # something has come after the object that isn't part of it
        while self.place < len(data):
            end = data.find(b"\n", self.place) + 1 or len(data)
            row = data[self.place : end]
            point = _POINT.match(row)
            blank = not row.strip()
            if ended and not blank:
                self.finish()
                ended = False
            if point:
                self.point(point)
            elif blank or _WORDS.fullmatch(row):
                ended = bool(self.record.points)
            elif self.record.points and row.startswith(b"*"):
                self.setting(row)
            else:
                self.wrong("There's a row in it that isn't part of a drawing")
            self.place = end
        if self.record.points:
            if not self.marked and not data.endswith(b"\n"):
                self.wrong("The file is cut short")
            self.finish()
        return Document(self.records, data[self.start :], self.problem)

    def finish(self):
        self.record.rows = self.data[self.start : self.place]
        self.records.append(self.record)
        self.start = self.place
        self.record, self.marked = Record([]), False

    def wrong(self, problem):
        if not self.tolerant:
            raise FormatError(problem)
        self.problem = self.problem or problem

    def point(self, found):
        place = float(found[1]), float(found[2])
        if max(map(abs, place)) > FURTHEST:
            self.wrong("A number in it is too big")
            return
        self.count += 1
        if self.count > MOST_DATA:
            raise FormatError("There are too many points in the file")
        self.record.points.append(place)

    def setting(self, row):
        # The program passes over any that it doesn't know.
        self.marked = True
        if _JOINED.match(row):
            self.record.joined = True
        elif found := _SETTING.match(row):
            if found[1] == b"C":
                self.record.pen = int(found[2])
            else:
                self.record.style = int(found[2])
