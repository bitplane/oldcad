"""Turns text into what a DXF file has for it, and back."""

import re
from dataclasses import dataclass

from oldcad.formats.dxf import tables

SIGNS = {"°": "%%d", "±": "%%p", "Ø": "%%c", "⌀": "%%c"}
_PERCENT = re.compile(r"%%(\d{3}|.)", re.DOTALL)
_ESCAPE = re.compile(r"\\U\+([0-9A-Fa-f]{4})|\\M\+([1-5])([0-9A-Fa-f]{4})")
_LOOKS_ESCAPED = re.compile(r"\\(?=[UuMm]\+)")
_STACK = re.compile(r"([^/#^]*)[/#^](.*)", re.DOTALL)


def letters(value):
    """What a string in a file stands for, with its odd letters and controls in place."""

    def letter(match):
        if match[1]:
            return chr(int(match[1], 16))
        return bytes.fromhex(match[3]).decode(tables.MULTIBYTE[match[2]], "replace")

    if "\\" in value:
        # A letter with a number that's too big for four digits is in two halves.
        value = _ESCAPE.sub(letter, value).encode("utf-16-le", "surrogatepass").decode("utf-16-le", "replace")
    if "^" in value:
        value = re.sub(r"\^(.)", lambda match: " " if "@" <= match[1] <= "_" else "^" + match[1].strip(" "), value)
    return value


def plain(value):
    """A line of text without its codes, and whether it's underlined."""
    underlined = False

    def sign(match):
        nonlocal underlined
        code = match[1].lower()
        if code.isdigit() and len(code) == 3:
            return bytes([int(code) & 255]).decode("cp1252", "replace")
        if code == "u":
            underlined = True
        return {"d": "°", "p": "±", "c": "Ø", "%": "%", "u": "", "o": "", "k": ""}.get(code, match[0])

    return _PERCENT.sub(sign, letters(value)), underlined


def coded(text, page, underlined=False):
    """A line of text for a file in a code page, where letters that it lacks have their numbers."""
    text = "".join(" " if letter < " " or "\x7f" <= letter < "\xa0" else letter for letter in text)
    text = _LOOKS_ESCAPED.sub(r"\\U+005C", text).replace("^", "^ ")
    # A % is only a problem next to another one.
    text = re.sub("%%+", lambda match: "%%%" * len(match[0]), text)
    if page != "utf-8":
        text = "".join(SIGNS.get(letter, letter) for letter in text)
    return ("%%u" if underlined else "") + numbered(text, page)


def numbered(text, page):
    """Text for a file in a code page, where each letter that it lacks is in \\U+ and its number."""
    found = []
    for letter in text:
        try:
            letter.encode(page)
        except UnicodeEncodeError:
            units = letter.encode("utf-16-be", "replace")
            letter = "".join(f"\\U+{units[at : at + 2].hex().upper()}" for at in range(0, len(units), 2))
        found.append(letter)
    return "".join(found)


@dataclass
class Paragraphs:
    text: str
    underlined: bool = False
    height: float = 0  # if it's set inside
    font: str = ""
    bold: bool = False  # with that font from its start


def paragraphs(value):
    """What's in a text with several lines, without the codes for how its parts look."""
    found, result, place = [], Paragraphs(""), 0
    while place < len(value):
        letter = value[place]
        place += 1
        if letter in "{}":
            continue
        if letter != "\\" or place >= len(value):
            found.append(letter)
            continue
        code = value[place]
        if code in "UuM" and _ESCAPE.match(value, place - 1):
            end = _ESCAPE.match(value, place - 1).end()
            found.append(value[place - 1 : end])
            place = end
            continue
        place += 1
        if code in "\\{}":
            found.append(code if code != "\\" else "\\\\")
        elif code in "PNX":
            found.append("\n")
        elif code == "~":
            found.append(" ")
        elif code in "LlOoKk":
            result.underlined |= code == "L"
        elif code in "fFHWQTACcpS":
            end = value.find(";", place)
            end = len(value) if end < 0 else end
            inside, place = value[place:end], end + 1
            if code == "S":
                top, bottom = match.groups() if (match := _STACK.match(inside)) else (inside, "")
                found.append(f"{top}/{bottom}".strip("/ ") if top.strip() else bottom)
            elif code == "H" and not found:
                result.height = _number(inside)
            elif code in "fF" and not result.font:
                result.font, *looks = inside.split("|")
                result.bold = "b1" in looks and not found
        else:
            found.append(code)
    lines = "".join(found).split("\n")
    result.text = "\n".join(plain(line)[0].replace("\\\\", "\\") for line in lines)
    return result


def _number(text):
    try:
        return float(text)
    except ValueError:
        return 0
