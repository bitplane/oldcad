"""Reads the program's own exports, which are MiniPascal programs that make the same drawing again."""

import re

NUMBER = re.compile(r"""(-?)(?:(\d+)')?-?(?:(\d+)(?: |(?=")))?(?:(\d+)/(\d+))?"?$""")
PLAIN = re.compile(r"(-?[\d.]+)(?:mm|cm|m|M|\")?$")
CALL = re.compile(r"(\w+)(?:\((.*)\))?;$", re.DOTALL)
SHAPES = """
Rect Oval RRect Arc Poly Poly3D Line Locus Text DimText DimArcText Symbol SprdSheet
BeginFolder BeginGroup BeginMesh BeginXtrd BeginMXtrd BeginSweep BeginSym
"""


def length(text):
    """A length as the program writes it, such as -2'-3 591/1024" or 25.4000mm."""
    text = text.strip()
    if text.startswith("#"):
        return int(re.match(r"-?\d+", text[1:])[0])
    found = NUMBER.match(text)
    if not found or not any(found.groups()[1:]):
        return float(PLAIN.match(text)[1])
    sign, feet, whole, top, bottom = found.groups()
    size = 12 * int(feet or 0) + int(whole or 0) + (int(top) / int(bottom) if top else 0)
    return -size if sign else size


def calls(text):
    """Each thing that it does, with what's in its brackets."""
    text = re.sub(r"^\{.*\}$", "", text, flags=re.MULTILINE)
    for name, string, values in re.findall(
        r"^(?:(\w+)|('.*?'))(\(.*?\))?(?:;|\n(?=EndText))", text, re.DOTALL | re.MULTILINE
    ):
        yield (name, values[1:-1]) if name else ("string", string[1:-1].replace("''", "'"))


def steps(path):
    """The things that it makes, in order, each with its numbers and how it looks."""
    text = path.read_bytes().decode("mac_roman").replace("\r", "\n")
    look, found, start, name = {}, [], None, ""
    for call, values in calls(text):
        if call == "MoveTo":
            start = [length(value) for value in values.split(",")]
        elif call == "LineTo":
            found.append(("Line", start + [length(value) for value in values.split(",")], dict(look)))
        elif call == "TextOrigin":
            start = [length(value) for value in values.split(",")]
        elif call == "string":
            found.append(("Text", [*start, values], dict(look)))
        elif call == "NameObject":
            name = values.strip("'")
        elif call in SHAPES.split():
            parts = values.split(",") if values else []
            numbers = [part.strip("' \n") if part.strip().startswith("'") else length(part) for part in parts]
            found.append((call, numbers, dict(look, name=name)))
            name = ""
        elif call in ("OpenPoly", "ClosePoly"):
            look["closed"] = call == "ClosePoly"
        elif call == "LoadCell":
            row, column, typed = values.split(",", 2)
            found[-1][2].setdefault("cells", {})[int(row) - 1, int(column) - 1] = typed[1:-1].replace("''", "'")
        else:
            look[call] = values
    return found
