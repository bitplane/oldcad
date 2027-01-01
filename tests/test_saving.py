"""Saving a drawing in any kind of file, and the notes that say what it lost."""

import io

import pytest
from PIL import Image

import oldcad
from oldcad.model.drawing import Attribute, Drawing, Note
from oldcad.model.shapes import Line, Text


@pytest.fixture
def drawing():
    made = Drawing(unit="mm")
    made.add(Line([(0, 0), (100, 50)]), layer=made.layer("Walls", (0, 0, 0)))
    made.add(Text((10, 10), "Hi", "Nobody's font", height=5))
    return made


def test_a_picture(tmp_path, drawing):
    for name in ("plan.png", "plan.JPG"):
        [note] = oldcad.write(drawing, tmp_path / name, size=(300, 200))
        assert (note.code, "Nobody's font" in note.text) == ("font-changed", True)
        with Image.open(tmp_path / name) as image:
            assert image.size[0] == 300 or image.size[1] == 200


def test_open_files(tmp_path, drawing):
    with (tmp_path / "plan.dch").open("wb") as file:
        oldcad.write(drawing, file)
    assert oldcad.read(tmp_path / "plan.dch").format == "draftchoice"
    file = io.BytesIO()
    oldcad.write(drawing, file, "png")
    assert file.getvalue().startswith(b"\x89PNG")
    with pytest.raises(oldcad.UnknownFormat, match="name of its format"):
        oldcad.write(drawing, io.BytesIO())


def test_bytes(drawing):
    assert oldcad.read(oldcad.dumps(drawing, "dxf", "2007")).format == "dxf"
    assert oldcad.dumps(drawing, "draftchoice") == oldcad.FORMATS["draftchoice"].write(drawing)[0]
    assert oldcad.dumps(drawing, "PNG", size=(50, 50)).startswith(b"\x89PNG")
    assert oldcad.dumps(drawing, "PNG", size=50) == oldcad.dumps(drawing, "PNG", size=(50, 50))
    with pytest.raises(oldcad.UnknownFormat, match="writes .nothing files"):
        oldcad.dumps(drawing, "nothing")
    with pytest.raises(oldcad.CannotWrite, match="files, and not one"):
        oldcad.dumps(drawing, "homebuilders")


def test_refusing_to_lose_anything(tmp_path, drawing):
    out = tmp_path / "plan.dch"
    oldcad.write(drawing, out, strict=True)
    out.unlink()
    drawing.objects[0].attributes["price"] = Attribute(5)
    with pytest.raises(oldcad.CannotWrite, match="would be lost: Things written about an object"):
        oldcad.write(drawing, out, strict=True)
    assert not out.exists()
    assert [note.code for note in oldcad.write(drawing, out) if note.level == "lost"] == ["object-lost"]


def test_what_a_note_says():
    note = Note("text-lost: Some letters were left out: ABC", 2)
    assert (note.code, note.about, note.level) == ("text-lost", "text", "lost")
    assert str(note) == "Some letters were left out: ABC (2 times)"
    assert Note("It's odd: nobody knows").code == ""
    drawing, other = Drawing(), Drawing()
    for error in (0, 3):
        drawing.note("line-changed: A line moved", error)
    other.note(drawing.notes[0])
    other.note("line-changed: A line moved")
    assert (drawing.notes, other.notes) == (
        [Note("line-changed: A line moved", 2, 3)],
        [Note("line-changed: A line moved", 3, 3)],
    )
