"""The parts of a file, and the lists of a group."""

import random

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import microcadam
from oldcad.formats.microcadam import document as raw
from oldcad.formats.microcadam import group
from oldcad.formats.microcadam.build import Builder
from oldcad.formats.microcadam.document import Document
from tests.microcadam.files import DATA, FILES, FINE, NAMES, label


@pytest.mark.parametrize("path", FILES, ids=label)
def test_comes_back_the_same(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data


@pytest.mark.parametrize("path", FILES, ids=label)
def test_can_be_put_together_again(path):
    """The rings and the lists that a changed file gets are the ones that the program made."""
    before = Document.parse(path.read_bytes())
    builder = Builder(before.copy())
    builder.finish()
    after = Document.parse(builder.document.to_bytes())
    assert after.elements.keys() == before.elements.keys()
    for number, element in before.elements.items():
        new = after.elements[number]
        assert (new.kind, new.data, new.flags, new.owner) == (element.kind, element.data, element.flags, element.owner)


def test_new_one_is_as_empty_as_the_program_makes_it():
    builder = Builder.new(1)
    builder.finish()
    ours, theirs = builder.document, Document.parse(NAMES["empty"].read_bytes())
    assert [(e.number, e.kind, e.flags, e.owner) for e in ours.elements.values()] == [
        (e.number, e.kind, e.flags, e.owner)
        for e in list(theirs.elements.values())[:-1]  # which is a point
    ]


def test_is_known_by_what_is_in_it():
    data = NAMES["line"].read_bytes()
    assert oldcad.identify(data)[0] is oldcad.FORMATS["microcadam"]
    assert not microcadam.accepts((DATA / "DEMO00.XXX").read_bytes())
    assert not microcadam.accepts(b"")
    assert not microcadam.accepts(data[:2])


def test_lists_have_the_names():
    for folder in {path.parent for path in FILES}:
        known = group.names(folder)
        for path in folder.glob("MC*.XXX"):
            assert known[path.name] == Document.parse(path.read_bytes()).name


def test_damaged_files_are_refused_or_read_in_part():
    chance = random.Random(1)
    for name in ("mixed", "dim-chain", "ditto-nested", "view-aux", "group-set", "ellipse", "sy-special-hatch"):
        data = NAMES[name].read_bytes()
        damaged = [data[: chance.randrange(len(data))] for _ in range(15)]
        for _ in range(40):
            broken = bytearray(data)
            for _ in range(chance.choice((1, 3, 30))):
                broken[chance.randrange(0x40, len(data))] = chance.choice((0, 1, 127, 128, 255))
            damaged.append(bytes(broken))
        for broken in damaged:
            for tolerant in (False, True):
                try:
                    drawing = microcadam.read(broken, tolerant)
                    assert len(list(drawing.walk())) < 10000
                except FormatError:
                    pass


def test_most_of_a_cut_off_file_can_be_read():
    data = NAMES["many-lines"].read_bytes()
    with pytest.raises(FormatError):
        microcadam.read(data[: len(data) * 3 // 4])
    drawing = microcadam.read(data[: len(data) * 3 // 4], tolerant=True)
    assert len([item for item in drawing.objects if item.word == "line"]) > 50
    assert drawing.source.problem
    drawing.objects.pop()
    with pytest.raises(FormatError, match="damaged"):
        microcadam.write(drawing)


def test_group_lists_what_is_added(tmp_path):
    line, circle = (NAMES[name].read_bytes() for name in ("line", "circle"))
    first = group.add(tmp_path, line, "Bracket")
    second = group.add(tmp_path, circle, "WHEEL,2")
    third = group.add(tmp_path, circle, "WHEEL,2", user="GAZ")
    assert [path.name for path in (first, second, third)] == ["MC010001.XXX", "MC010002.XXX", "MC020001.XXX"]
    assert group.users((tmp_path / "GROUPCTL.XXX").read_bytes()) == ["DATA", "GAZ"]
    assert group.names(tmp_path) == {first.name: "BRACKET,1", second.name: "WHEEL,2", third.name: "WHEEL,2"}
    assert Document.parse(second.read_bytes()).name == "WHEEL,2"
    # Another one of the same name goes in its place.
    assert group.add(tmp_path, line, "wheel,2") == second
    assert len(group.names(tmp_path)) == 3
    assert oldcad.read(second).objects[-1].word == "line"


def test_group_that_the_program_made_can_have_more(tmp_path):
    folder = FINE / "drawings" / "PART"
    for path in folder.iterdir():
        (tmp_path / path.name).write_bytes(path.read_bytes())
    before = group.names(tmp_path)
    path = group.add(tmp_path, NAMES["line"].read_bytes(), "NEW ONE,1")
    assert path.name not in before
    assert group.names(tmp_path) == before | {path.name: "NEW ONE,1"}


@pytest.mark.parametrize("name", ["", "A" * 17, "A,12345", "ÆON"])
def test_group_refuses_names_that_do_not_fit(tmp_path, name):
    with pytest.raises(FormatError):
        group.add(tmp_path, NAMES["line"].read_bytes(), name)
    with pytest.raises(FormatError):
        group.add(tmp_path, b"not a drawing", "NAME")
    with pytest.raises(FormatError):
        group.add(tmp_path, NAMES["line"].read_bytes(), "NAME", user="TOO LONG")


def test_kinds_have_names():
    assert Document.parse(NAMES["circle"].read_bytes()).kind(raw.CIRCLE)[0].reals(0, 3) == (0, 0, 1)
