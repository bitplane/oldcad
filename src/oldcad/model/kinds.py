"""What an object is, in a few words that are the same for every program."""

from oldcad.model.buildings import Roof, Room, Storey, Wall
from oldcad.model.shapes import (
    Area,
    Dimension,
    Guide,
    Hatch,
    Line,
    Lines,
    Marker,
    Outline,
    Picture,
    Reference,
    Table,
    Text,
)
from oldcad.model.solids import SOLIDS

TRADES = {Wall: "wall", Room: "room", Storey: "storey", Roof: "roof"}

# What programs call the things that their shapes alone don't tell, in small letters.
WORDS = {
    "building": ("building", "house", "garage", "gazebo"),
    "storey": ("storey",),
    "room": ("room",),
    "wall": ("wall", "walls", "virtual wall"),
    "door": ("door", "garage door"),
    "window": ("window",),
    "opening": ("opening", "cutout"),
    "roof": ("roof", "dormer"),
    "floor": ("floor", "slab"),
    "stairs": ("stairs", "spiral stairs", "steps"),
    "column": ("column",),
    "fence": ("fence", "gate"),
    "furniture": ("furniture", "furnitureset", "cabinet"),
    "fixture": ("fixture",),
    "plant": ("plant", "tree", "bush", "hedge", "vine"),
}
NAMED = {word: kind for kind, words in WORDS.items() for word in words}
SHAPES = {
    Text: "text",
    Dimension: "dimension",
    Table: "table",
    Marker: "point",
    Guide: "guide",
    Reference: "symbol",
    Picture: "picture",
}
KINDS = ("line", "curve", "area", "solid", *SHAPES.values(), "group", *WORDS)


def of_shape(shape):
    """The kind of one shape. Anything that's only straight is a line, whether it's closed or not."""
    if isinstance(shape, Outline):
        return "curve" if any(of_shape(part) == "curve" for part in shape.parts) else "line"
    if isinstance(shape, (Line, Lines, list)):
        return "line"
    if isinstance(shape, (Area, Hatch)):
        return "area"
    if isinstance(shape, SOLIDS):
        return "solid"
    return SHAPES.get(type(shape), "curve")


def of_object(item):
    """The kind of an object, or nothing if it's empty."""
    if kind := TRADES.get(type(item.trade)) or NAMED.get(item.word.lower()):
        return kind
    found = {of_shape(shape) for shape in item.shapes or item.drawn or ()}
    if item.children or len(found) > 1:
        return "dimension" if "dimension" in found else "group"
    return found.pop() if found else ""
