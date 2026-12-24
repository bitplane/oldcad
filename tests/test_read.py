import io
from pathlib import Path

import pytest

import oldcad

SAMPLE = Path(__file__).parent / "data" / "xcad" / "small.xdr"


@pytest.mark.parametrize("source", [SAMPLE, str(SAMPLE), SAMPLE.read_bytes(), io.BytesIO(SAMPLE.read_bytes())])
def test_read(source):
    drawing = oldcad.read(source)
    assert (drawing.program, drawing.sheet.size, drawing.sheet.unit) == ("X-CAD", (2, 1), "km")


def test_refuses_other_files():
    with pytest.raises(oldcad.FormatError, match="any program"):
        oldcad.read(b"something else")


def test_tolerant():
    data = SAMPLE.read_bytes()[:-4]
    with pytest.raises(oldcad.FormatError):
        oldcad.read(data)
    assert oldcad.read(data, tolerant=True).problem
