"""The lists that VersaCAD's own converters write, and what they say about a drawing."""

import math
from itertools import pairwise

import pytest

from oldcad.model.shapes import Arc, Dimension, Place, Reference, Text

near = pytest.approx


def listing(text):
    """What's written about each object, but for the symbols."""
    found, usual = [], {}
    for block in text.split("\nST:")[1:]:
        kind, *lines = block.split("\n")
        if kind.strip() == "SY":
            break
        if kind.strip() == "PD":
            pairs = (line.split(":", 1) for line in lines if ":" in line)
            facts = {name: value for name, value in reversed(list(pairs))}
            # Anything that's the same as for the object before it is left out.
            usual |= {name: facts[name] for name in ("LV", "SC", "LW") if name in facts}
            found.append(usual | facts)
    return found


def numbers(text):
    return tuple(map(float, text.split()))


def check(made, listed, step, close=1e-9):
    """Whether a drawing has just what's in the list, whose numbers are this close. A step of width is this much."""
    objects = made.objects
    # A dimension has the text after it, which the program keeps on its own.
    objects = [part for item in objects for part in ([item, item] if isinstance(item.source, tuple) else [item])]
    assert len(objects) == len(listed)
    for item, facts in zip(objects, listed, strict=True):
        assert item.layer == (int(facts.get("LV", 0)) or None)
        (x, y), angle = numbers(facts["IN"]), float(facts.get("RT", 0))
        shape = item.shapes[0] if item.shapes else None
        kind = facts["CL"].strip()
        if kind == "WD" and isinstance(shape, Dimension):
            (shape,) = (part for part in item.drawn if isinstance(part, Text))
        if hasattr(shape, "pen") and kind != "WD":
            assert shape.pen.colour.number == int(facts["SC"])
            assert shape.pen.width == near((max(int(facts["LW"]), 1) - 1) * step, abs=close)
        if kind == "LN":
            (one, other), (across, up) = shape.points, numbers(facts["DL"])
            assert (*one, *other) == near((x, y, x + across, y + up), rel=close, abs=close)
        elif kind == "RT":
            wide, high = numbers(facts["DL"])
            corners = [math.dist(a, b) for a, b in pairwise(shape.points)]
            assert shape.points[0] == near((x, y))
            assert corners == near([abs(wide), abs(high), abs(wide)])
        elif kind == "EL" and int(facts["PG"]):
            assert item.word == "polygon" and len(shape.points) == int(facts["SD"])
            assert math.dist(shape.points[0], (x, y)) == near(numbers(facts["AX"])[0])
        elif kind == "EL":
            assert shape.centre == near((x, y))
            radii = (shape.radius, shape.radius) if isinstance(shape, Arc) else shape.radii
            assert radii == near(numbers(facts["AX"]))
            start, end = numbers(facts["AN"])
            if start != end:
                turned = angle if isinstance(shape, Arc) else 0
                assert math.cos(shape.start - turned) == near(math.cos(start), abs=close)
                assert math.sin(shape.end - turned) == near(math.sin(end), abs=close)
                assert (shape.end < shape.start) == bool(int(facts["CK"]))
        elif kind == "WD":
            assert (shape.width, shape.height) == near(numbers(facts["WH"]))
            assert shape.text == facts["NT"] or int(facts["LK"]) and len(shape.text) == int(facts["TL"])
            ends = [Place.at((x, y), angle=angle).point(corner) for corner in ((0, 0), (shape.length, shape.height))]
            # It's the other way up here if the program shows it like that.
            other = math.cos(angle) < -1e-9
            assert shape.position == near(ends[other]) and math.cos(shape.angle - angle) == near(-1 if other else 1)
        elif kind == "SY":
            assert isinstance(shape, Reference) and shape.target
            assert shape.place.origin[:2] == near((x, y))
