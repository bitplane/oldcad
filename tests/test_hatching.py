"""Patterns in the words of the programs that have them, and the same ones as rules."""

import math

import pytest

import oldcad
from oldcad.formats import designcad, dxf, turbocad, visualcadd
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Area, Colour, Fill, Line, Lines, Pen, Rule
from oldcad.shared import hatching, ruling
from oldcad.shared.hatching import Family

SQUARE = [(1, 2), (9, 2), (9, 8), (1, 8)]
INK = Pen(colour=Colour(rgb=(255, 0, 0)))
BRICKS = (
    Rule(0.0, 1.0, INK, origin=(1.25, 2.5)),
    Rule(math.pi / 2, 1.0, INK, (1.0, 1.0), 1.0, (1.25, 2.5)),
)
DASHES = (Rule(0.3, 0.8, INK, (0.7, 0.2, 0.1, 0.2), 0.4, (2.0, 3.0)),)


def covered(lines):
    """Lines as something to compare: both ends in order, without those that are only a touch of the edge."""
    ends = [sorted((round(x, 5) + 0.0, round(y, 5) + 0.0) for x, y in (line[0], line[-1])) for line in lines]
    return sorted(pair for pair in ends if math.dist(*pair) > 1e-4)


@pytest.mark.parametrize("apart", [0.9, -0.9])
@pytest.mark.parametrize(
    "dashes", [(), (0.5, -0.25), (-0.25, 0.5), (0.5, -0.2, 0.3), (-0.1, 0.5, -0.2), (0.2, 0.3, -0.4)]
)
def test_a_rule_has_the_lines_of_its_family(dashes, apart):
    family = Family(0.4, (1.5, 2.25), (0.3, apart), dashes)
    rule = hatching.rule_of(family)
    assert len(rule.dashes) % 2 == 0
    theirs = hatching.strokes([SQUARE], [family])
    again = hatching.strokes([SQUARE], [hatching.family_of(rule)])
    ours = ruling.lines([SQUARE], rule, 1)
    length = sum(math.dist(*pair) for pair in covered(theirs))
    assert covered(theirs)
    # Two dashes in a row, or one on each side of where the pattern repeats, are a single one in the rule.
    for lines in (again, ours):
        assert sum(math.dist(*pair) for pair in covered(lines)) == pytest.approx(length, abs=1e-3)
        for a, b in covered(lines):
            middle = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            assert any(_on(middle, pair) for pair in covered(theirs))


def _on(point, pair):
    return abs(math.dist(point, pair[0]) + math.dist(point, pair[1]) - math.dist(*pair)) < 1e-4


@pytest.mark.parametrize("rules", [BRICKS, DASHES], ids=["bricks", "dashes"])
@pytest.mark.parametrize("module", [dxf, turbocad, visualcadd])
def test_patterns_are_kept(module, rules):
    drawing = Drawing(unit="in", layers={1: Layer("A", INK.colour)}, objects=[Object(1, "", 1)])
    drawing.objects[0].shapes = [Area([SQUARE], Fill(INK.colour, rules=rules))]
    newer = {"version": "2007"} if module is dxf else {}  # R12 has no hatches
    found = oldcad.read(module.write(drawing, **newer)[0])
    areas = [shape for item in found.objects for shape in item.shapes if isinstance(shape, Area) and shape.fill.rules]
    kept = [rule for area in areas for rule in area.fill.rules]
    size = {"in": 1, "mm": 25.4}[found.unit or "in"]
    want = [covered(ruling.lines([SQUARE], rule, 1)) for rule in rules]
    square = [(x * size, y * size) for x, y in SQUARE]
    have = [
        covered([[(x / size, y / size) for x, y in line] for line in ruling.lines([square], rule, 1)]) for rule in kept
    ]
    assert len(have) == len(want)
    for ours, theirs in zip(have, want, strict=True):
        assert len(ours) == len(theirs)
        assert all(
            a == pytest.approx(b, abs=1e-3)
            for x, y in zip(ours, theirs, strict=True)
            for a, b in zip(x, y, strict=True)
        )


def test_designcad_has_bricks_of_its_own():
    """Its patterns are the program's, at any size and turn, and any other one is lines."""
    drawing = Drawing(unit="in", layers={1: Layer("A", INK.colour)}, objects=[Object(1, "", 1)])
    for rules, names in ((BRICKS, {"BRICK"}), (DASHES, set())):
        drawing.objects[0].shapes = [Area([SQUARE], Fill(INK.colour, rules=rules))]
        data, notes = designcad.write(drawing)
        found = oldcad.read(data)
        assert {record.text for item in found.objects for record in item.source if record.text} == names
        assert any("became lines" in note.text for note in notes) == (not names)


def test_a_shifted_pattern_is_lines_where_a_hatch_cannot_say_it():
    def kinds(*rules):
        return [type(shape) for shape in ruling.as_hatches(Area([SQUARE], Fill(INK.colour, rules=rules)), [SQUARE])]

    assert kinds(*BRICKS) == [Lines, Lines]
    assert kinds(*DASHES) == [Lines]
    assert kinds(Rule(0, 1, INK)) == kinds(Rule(0, 1, INK, (0.5, 0.5))) == [ruling.Hatch]
    assert Line not in kinds(*BRICKS)
