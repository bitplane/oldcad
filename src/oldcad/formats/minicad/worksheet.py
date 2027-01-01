"""The cells of a worksheet, and the formulas in them."""

import itertools
import struct

from oldcad.errors import FormatError
from oldcad.formats.minicad import document as raw
from oldcad.formats.minicad import tables
from oldcad.model.shapes import Cell
from oldcad.shared.parts import cell_name

TABLE = 50  # where the ends of the cells are listed
USUAL_WIDTH = 80  # points across a column that doesn't say
SMALLEST = 32  # bytes in a cell that has something in it
WORDS, FORMULA, NUMBER = 0, 1, 2
REAL, TRUTH = 0, 1

FULL_STOP, MINUS, END = 0x31, 0x18, 0x0B
WHOLE, DECIMAL, PLACE, FUNCTION, LOOK_FOR, QUOTED = 0x0E, 0x0F, 0x10, 0x14, 0x15, 0x16
SPACE = 0x0C
FIRST_SIGN = 0x17
SIGNS = """
+ - * / ÷ div mod ** ^ = ≠ < ≤ <= > ≥ >= and & or | not ¬ ( ) , . : ' true false pi π e sin cos tan asin acos atan
log ln exp sqrt √ sum average int round d2r r2d min max
"""
FUNCTIONS = """
width height depth xcenter ycenter topbound leftbound botbound rightbound area perim length angle volume srfcarea count
"""
CRITERIA = """
class name foreColor backColor fPattern layerName lineWeight lineStyle kind symName symField1 symField2 symField3
symField4
"""


SIGNS, FUNCTIONS, CRITERIA = SIGNS.split(), FUNCTIONS.split(), CRITERIA.split()


def widths(data, columns):
    """How wide the columns are, in points."""
    found = []
    ends = _ends(data)
    for start, end in itertools.islice(itertools.pairwise(ends), columns):
        found.append(struct.unpack_from(">H", data, start)[0] if end - start >= 2 else USUAL_WIDTH)
    return found + [USUAL_WIDTH] * (columns - len(found))


def cells(data, columns, rows):
    """What's in the cells that have something, by row and column."""
    found = {}
    for place, (start, end) in enumerate(itertools.pairwise(_ends(data))):
        # The headings of the columns and the rows are before the cells.
        row, column = divmod(place - columns - rows, max(1, columns))
        if 0 <= row < rows and end - start >= SMALLEST:
            found[row, column] = _cell(data[start:end], row, column)
    return found


def is_cut_short(data, columns, rows):
    return len(_ends(data)) < 1 + columns + rows + columns * rows


def _ends(data):
    """Where each part of the worksheet ends. The first is a corner with nothing in it."""
    first = struct.unpack_from(">I", data, TABLE)[0]
    count = max(0, (min(first, len(data)) - TABLE) // 4)
    return struct.unpack_from(f">{count}I", data, TABLE)


def _cell(data, row, column):
    kind = data[28]
    if kind == WORDS:
        return Cell(raw.letters(data, 32) if len(data) > 32 else "")
    if len(data) < 43:
        raise FormatError("a cell of a worksheet is cut short")
    text = "=" + formula(data[43 : 43 + data[42]], row, column) if kind == FORMULA else ""
    if data[30] == TRUTH:
        return Cell("true" if data[31] else "false", text)
    if data[30] != REAL:
        return Cell(None, text, tables.PROBLEMS.get(data[31], f"error {data[31]}"))
    if data[32] & 0x7F == 0x7F and data[33] == 0xFF:
        return Cell(None, text, "NAN")
    return Cell(raw.extended(data, 32), text)


def formula(codes, row, column):
    """What was typed, given the cell that it's in. Others are kept by how far away they are."""
    found, place = "", 0

    def rest():
        """The codes up to the end of a number or some letters."""
        nonlocal place
        start = place
        while place < len(codes) and codes[place] != END:
            place += 1
        place += 1
        return codes[start : place - 1]

    while place < len(codes):
        code = codes[place]
        place += 1
        if code == SPACE:
            found += " "
        elif FIRST_SIGN <= code < FIRST_SIGN + len(SIGNS):
            found += SIGNS[code - FIRST_SIGN]
        elif code in (WHOLE, DECIMAL):
            found += "".join({FULL_STOP: ".", MINUS: "-"}.get(digit, str(digit)) for digit in rest())
        elif code == QUOTED:
            found += rest().decode("mac_roman")
        elif code == PLACE and place + 4 <= len(codes):
            across, down = struct.unpack_from(">2h", codes, place)
            place += 4
            if row + down < 0 or column + across < 0:
                raise FormatError("a formula is about a cell that there isn't")
            found += cell_name(row + down, column + across)
        elif code in (FUNCTION, LOOK_FOR) and place < len(codes):
            names, number = FUNCTIONS if code == FUNCTION else CRITERIA, codes[place]
            place += 1
            found += names[number - 1] if 0 < number <= len(names) else f"?{number}"
        else:
            found += "?"
    return found
