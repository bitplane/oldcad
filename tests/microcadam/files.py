"""The drawings that the tests read."""

from dataclasses import replace
from pathlib import Path

import oldcad
from oldcad.formats.microcadam.document import Document

DATA = Path(__file__).parents[1] / "data" / "micro-cadam"
FINE = DATA / "fine"
FILES = sorted(DATA.rglob("MC[0-9]*.XXX"))
NAMES = {Document.parse(path.read_bytes()).name.split(",")[0].lower(): path for path in sorted(FINE.rglob("MC*.XXX"))}


def fine(name):
    return oldcad.read(NAMES[name])


def label(path):
    return "-".join(path.relative_to(DATA).with_suffix("").parts)


def drop_sources(items):
    """Objects without the parts of the file that they came from."""
    return [replace(item, source=None, children=drop_sources(item.children)) for item in items]
