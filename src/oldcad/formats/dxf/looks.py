"""The styles of dimensions, as their table has them."""

from oldcad.formats.dxf import text as lettering
from oldcad.model.shapes import DimensionStyle, Numbers

DECIMAL, FEET, FRACTIONS = (1, 2, 6), (3, 4), (5,)  # ways to write a length
ARCHITECTS = ("_ARCHTICK", "_OBLIQUE", "ARCHTICK", "OBLIQUE", "_ARCHTICK1")
SIGNS = {"DOT": "dot", "DOTSMALL": "dot", "DOTBLANK": "circle", "OPEN": "open", "OPEN30": "open", "OPEN90": "open",
         "NONE": "", "ORIGIN": "circle"}  # fmt: skip
PARTS = 64  # of an inch, at most


def style(entity, setting):
    """A `DimensionStyle` from a row of the table. Its sizes are in the drawing's unit."""
    size = entity.number(40, 1) or 1
    ticks = entity.number(142)
    names = [entity.text(code).upper() for code in ((6, 7) if entity.whole(173) else (5, 5))]
    arrows = tuple(_sign(name) for name in names)
    before, found, after = lettering.plain(entity.text(3))[0].partition("<>")
    before, after = (before, after) if found else ("", before)
    way, places = entity.whole(277, int(setting("$LUNITS", 2))), entity.whole(271, int(setting("$LUPREC", 4)))
    places = min(max(places, 0), 8)
    parts = min(2**places, PARTS) if way in (4, *FRACTIONS) else 0
    off = bool(entity.whole(71) or entity.whole(72))
    return DimensionStyle(
        name=lettering.letters(entity.text(2)),
        arrows=("slash", "slash") if ticks > 0 else arrows,
        arrow_size=(ticks if ticks > 0 else entity.number(41, 0.18)) * size,
        height=entity.number(140, 0.18) * size,
        text={0: "in line", 4: "below"}.get(entity.whole(77), "above"),
        level=bool(entity.whole(73, 1)),
        gap=abs(entity.number(147, 0.09)) * size,
        offset=entity.number(42, 0.0625) * size,
        past=entity.number(44, 0.18) * size,
        sides=(not entity.whole(75), not entity.whole(76)),
        on_paper=False,
        numbers=Numbers(
            unit="ft in" if way in FEET else "",
            decimals=None if parts else places,
            zeros=not entity.whole(78) & 8,
            fraction=parts,
            point=chr(entity.whole(278)) if entity.whole(278) in (44, 46) else ".",
            before=before,
            after=after,
            more=entity.number(47) if off else 0,
            less=entity.number(48) if off else 0,
            times=entity.number(144, 1) or 1,
        ),
    )


def _sign(name):
    if name in ARCHITECTS:
        return "slash"
    return SIGNS.get(name.lstrip("_"), "arrow")


def tags(name, height, style, old):
    """A row of the table, for dimensions whose letters are so tall."""
    found = [(2, name), (70, 0)]
    numbers = style and style.numbers or Numbers()
    slashes = bool(style) and set(style.arrows) == {"slash"}
    post = f"{numbers.before}<>{numbers.after}" if numbers.before or numbers.after else ""
    if old:
        found += [(3, post), (4, ""), (5, ""), (6, ""), (7, "")]
    elif post:
        found.append((3, post))
    size = height / style.height if style and style.height else 1
    arrow, offset, past, gap = (
        (style.arrow_size * size, style.offset * size, style.past * size, style.gap * size)
        if style
        else (height, height / 4, height / 2, height / 4)
    )
    found += [(40, 1.0), (41, arrow or height), (42, offset), (43, height * 1.5), (44, past), (140, height), (141, 0.0)]
    found += [(142, arrow)] if slashes else []
    found += [(144, float(numbers.times)), (147, gap)]
    if numbers.more or numbers.less:
        found += [(47, float(numbers.more)), (48, float(numbers.less)), (71, 1)]
    level, beside = (style.level, style.text) if style else (False, "above")
    found += [(73, int(level)), (74, int(level)), (77, {"in line": 0, "below": 4}.get(beside, 1))]
    for code, side in zip((75, 76), style.sides if style else (), strict=False):
        found += [] if side else [(code, 1)]
    found.append((78, 0 if numbers.zeros else 8))
    if style and not old:
        parts = numbers.fraction
        places = parts.bit_length() - 1 if parts else 4 if numbers.decimals is None else numbers.decimals
        found += [(271, places), (277, 4 if numbers.unit == "ft in" else 5 if parts else 2), (278, ord(numbers.point))]
    return found
