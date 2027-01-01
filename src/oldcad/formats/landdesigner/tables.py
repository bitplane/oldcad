"""What the items of a LandDesigner file look like on its plan, measured on pictures of the program's screen.

The file says which thing of the program's library an item is, and the pictures of those come with the program. A
surface has one colour here, which is what its pattern looks like from further off.
"""

from dataclasses import dataclass

from oldcad.model.shapes import Colour, Fill, Pen

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
SOIL = 231, 219, 198
STONE = 123, 121, 123
ROOF, RIDGE = (132, 65, 0), (66, 65, 66)
WATER = 0, 56, 255  # pipes and sprinklers
LEAVES = 110, 130, 70
ACCESSORY = 184, 184, 192

LINE = Pen(colour=Colour(rgb=BLACK))

WORDS = {
    "BTWFence": "fence",
    "BTWWallExt": "wall",
    "BTWPlant": "plant",
    "BTWSimpleAreaGround": "surface",
    "BTWDeck": "deck",
    "BTWRectangularObject": "accessory",
    "BTWMeasurementObject": "note",
    "BTWMarkerLine": "marker line",
    "BTWPropertyLine": "property line",
    "BTWGrouper": "group",
    "BTWGrouperHouse": "house",
    "BTWHouseBlock": "house block",
    "BTWObject": "mound",
    "BTWSprinklerHead": "sprinkler",
    "BTWSprinklerArea": "sprinkler",
    "BTWCamera": "camera",
    "BTWCompass": "compass",
}


@dataclass(frozen=True)
class Surface:
    """A kind of ground that the program is known to have, and what a file says about one."""

    title: str
    material: str
    rgb: tuple
    height: float = 0.125
    shown: tuple = (256, 12, 0)


SURFACES = (
    Surface(
        "Area/Pavement/Patios/Multi-colored Brick",
        "Materials/Exterior/Surface/Brick/Red Brick and Mortar Basketweave",
        (137, 54, 61),
    ),
    Surface("Area/Pavement/Patios/Brick 2", "Materials/Generic/Concrete/Concrete Interlocking Tile", (160, 157, 160)),
    Surface("Area/Pavement/Paths/Cement", "Materials/Exterior/Surface/Cement", (199, 196, 199), 0.133),
    Surface("Area/Pavement/Road/Asphalt", "Materials/Exterior/Surface/Asphalt", (46, 46, 46), 0.108),
    Surface(
        "Area/Pavement/Ground Fill/Mulch 1",
        "Materials/Exterior/Ground/Brown, Fine Mulch",
        (110, 88, 44),
        0.058,
        (256, 16, 0),
    ),
    Surface(
        "Structures/Exterior/Water Bodies/Editable Pool",
        "Materials/Exterior/Ground/Water",
        (0, 150, 255),
        0.25,
        (2, 17, 0),
    ),
    Surface("Structures/Exterior/Beds Raised/Brick Sided Bed", "", (81, 60, 28), 2),
    Surface("3DLandscape/Porch House Parts/Low Porch", "", (138, 81, 37), 0.667),
)
LINES = {
    "Marker Line/Power Line": (189, 0, 0),
    "Marker Line/Gas Line": (255, 239, 49),
    "Plumbing/Exterior/Water Pipe/Three Quarter Inch": WATER,
    "Fences/Iron Fence": (90, 125, 165),
    "Fences/Iron Fence with Finial": (90, 125, 165),
    "Fences/Wooden Board Fences/Scallop Top Fence": ROOF,
}
PLANTS = {
    "Mounded": (190, 195, 90),
    "Rounded": (200, 150, 120),
    "Basal Rosette": (248, 140, 140),
    "Cascading": (80, 110, 150),
    "Upright": (230, 215, 80),
}
# For what nobody has seen on the plan, by what its name and material have in them.
WORDED = {
    "pool": (0, 150, 255),
    "water": (0, 150, 255),
    "pond": (0, 150, 255),
    "asphalt": (46, 46, 46),
    "grass": (96, 150, 70),
    "lawn": (96, 150, 70),
    "mulch": (110, 88, 44),
    "dirt": (110, 85, 55),
    "wood": (138, 81, 37),
    "brick": (137, 54, 61),
    "deck": (138, 81, 37),
    "porch": (138, 81, 37),
    "gravel": (170, 165, 155),
    "stone": STONE,
    "cement": (199, 196, 199),
    "concrete": (160, 157, 160),
}


def colour(rgb):
    return Colour(rgb=rgb)


def solid(rgb):
    return Fill(colour(rgb))


def rgb_of(item):
    """The colour of an item, or nothing if neither it nor its name says."""
    known = {surface.title: surface.rgb for surface in SURFACES}
    if found := known.get(item.title) or LINES.get(item.title):
        return found
    words = " ".join([item.title, *(name for _, name in item.materials)]).lower()
    return next((rgb for word, rgb in WORDED.items() if word in words), None)
