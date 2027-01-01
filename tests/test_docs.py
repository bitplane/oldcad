"""The index pages have everything that they should."""

import re
from pathlib import Path

import pytest

import oldcad

DOCS = Path(__file__).parents[1] / "docs"
INDEXES = {"formats", "index", "library", "programs"}


def links(page):
    return re.findall(r"\]\(([\w.-]+)\.md\)", (DOCS / page).read_text())


def test_every_format_is_listed():
    page = (DOCS / "formats.md").read_text()
    names = re.findall(r"^\|[^|]*\| `(\w+)` \|", page, re.MULTILINE)
    assert sorted(names) == sorted(map(oldcad.name_of, (*oldcad.FORMATS, *oldcad.formats.EXPORTS)))


def test_every_manual_is_listed():
    assert sorted(links("programs.md")) == sorted({page.stem for page in DOCS.glob("*.md")} - INDEXES | {"formats"})


@pytest.mark.parametrize("page", sorted(INDEXES))
def test_links(page):
    assert all((DOCS / f"{name}.md").exists() for name in links(f"{page}.md"))
