"""Makes the records of walls, with their doors and windows, from the ones of a drawing."""

import math
import struct

from oldcad.formats.floorplan3d import document as raw
from oldcad.formats.floorplan3d import openings, template
from oldcad.shared.walls import pieces_of

DOUBLE = 1300  # millimetres of a door that has two leaves
OPENED = 15  # percent of a quarter turn, which is how far the program has a new door
ALL = math.pi / 2  # and all of one
PLASTER, BRICK, WHITE, WOOD, GLASS = (227, 207, 172), (190, 149, 103), (164, 128, 66), (194, 173, 146), (255, 255, 255)
PARTS = "Interior", "Exterior", "Baseboard", "Trim", "Wainscot", "Chair rail"

PLAIN = "building-changed: Doors and windows are all of one plain kind, in the right sizes"
STYLES = {"folding": openings.FOLDING, "sliding": openings.GLAZED, "garage": openings.ROLLED}
NAMES = {"folding": "Folding door", "sliding": "Sliding door", "garage": "Garage door"}


# Their records


def _kind(number, kind):
    return struct.pack("<IHH", number, *kind)


def _reference(number, kind):
    return _kind(number, kind) if number else bytes(4)


def _name(text):
    data = text.encode("cp1252", "replace")
    return struct.pack("<I", len(data)) + data


def _materials(parts):
    found = [struct.pack("<I", len(parts))]
    for name, rgb in parts:
        found.append(template.MATERIAL_HEAD + name.encode()[:16].ljust(17, b"\0") + bytes(rgb) + bytes(9))
    return b"".join(found)


class Builder:
    """Gives the functions that write some walls, and makes the types that they need."""

    def __init__(self, number_of, types):
        self.number, self.types = number_of, types  # a function that gives the next number, and a list to add to
        self.known = {}

    def type(self, kind, name, head, parts, data):
        """The number of a type with some sizes. There's one of each, however many use it."""
        key = kind, name, data
        if key not in self.known:
            number = self.known[key] = self.number()
            label = name.encode("cp1252", "replace")[: raw.NAME - 1].ljust(raw.NAME, b"\0")

            def write(body):
                body.add(_kind(number, kind), head, label, template.TYPE_SIZES, _materials(parts), data)
                body.mark()

            self.types.append(write)
        return self.known[key]

    def wall_type(self, thickness):
        half = round(thickness, 2) / 2  # as the same one can come out a little different each time
        parts = [*zip(PARTS, (PLASTER, BRICK, *[WHITE] * 4), strict=True)]
        data = template.WALL + struct.pack("<2d", -half, half)
        return self.type(raw.WALL_TYPE, f"Wall {thickness:.0f}", template.WALL_HEAD, parts, data)

    def door_type(self, hole):
        """A door, or only its hole. Its leaves go to the right of where it starts."""
        frame = min(template.FRAME, hole.width / 8, hole.height / 8) if hole.kind == "door" else 0
        wide, high, leaves = hole.width - 2 * frame, hole.height - frame, int(hole.kind == "door")
        hinges = hole.swing.hinges if hole.swing else ()
        both = leaves and hole.opens not in ("sliding", "garage") and (len(hinges) > 1 if hinges else wide > DOUBLE)
        # One that opens to the left is turned round, so it starts at its far end.
        last = bool(hinges) and hinges[0] == hole.swing.right
        hand = openings.BOTH if both else openings.RIGHT if last else openings.LEFT
        data = bytearray(template.DOOR)
        struct.pack_into("<3I", data, 8, STYLES.get(hole.opens, openings.HINGED), leaves, hand)
        struct.pack_into("<2d", data, 40, wide, high)
        struct.pack_into("<2d", data, 64, frame, wide / 2)
        name = NAMES.get(hole.opens, "Double door" if both else "Door") if leaves else "Opening"
        name = f"{name}{' double' if both and hole.opens == 'folding' else ''} {hole.width:.0f} x {hole.height:.0f}"
        name += " right" if leaves and hand == openings.RIGHT else ""
        parts = ("Door", WOOD), ("Frame", WOOD), ("Glass", GLASS)
        return self.type(template.HINGED, name, template.FITTING_HEAD, parts, bytes(data)), parts

    def window_type(self, hole):
        data = bytearray(template.WINDOW)
        struct.pack_into("<2d", data, 10, hole.width, hole.height)
        name = f"Window {hole.width:.0f} x {hole.height:.0f}"
        parts = [*((part, WOOD) for part in ("Frame", "Sash", "Mullion", "Muntin Bar")), ("Glass", GLASS)]
        return self.type(template.SASHED, name, template.FITTING_HEAD, parts, bytes(data)), parts

    def add(self, walls, floor, graph):
        """What writes some walls on a storey, and what writes the places where they meet, which come later."""
        pieces, count = pieces_of({name: planned.wall for name, planned in walls.items()})
        numbers = [self.number() for _ in range(count)]
        members = [[] for _ in range(count)]
        for piece in pieces:
            piece.number = self.number()
            for end, place in enumerate(piece.nodes):
                members[place].append((piece.number, end))
        written = []
        for name, planned in walls.items():
            mine = [piece for piece in pieces if piece.wall == name]
            written.append(self.wall(planned, mine, numbers, floor, graph))
        return written, [_node(number, found) for number, found in zip(numbers, members, strict=True)]

    def wall(self, planned, pieces, nodes, floor, graph):
        wall, number, kind = planned.wall, self.number(), self.wall_type(planned.wall.thickness)
        angle = math.atan2(wall.end[1] - wall.start[1], wall.end[0] - wall.start[0])
        bottom = planned.level - floor.level
        colours = [planned.colour] * 2 if planned.colour else [PLASTER, BRICK]
        openings = [(self.number(), hole, *self.fitting(hole)) for hole in wall.openings]

        def write(body):
            body.add(_kind(number, raw.WALL), struct.pack("<4IB", graph, 1, 0, 0, 1), struct.pack("<IB", 0, 1))
            body.add(_materials([*zip(PARTS, (*colours, *[WHITE] * 4), strict=True)]), bytes(20))
            body.add(_kind(kind, raw.WALL_TYPE), struct.pack("<4d3I", *wall.start, 0, angle, 0, 0, 1))
            for place, piece in enumerate(pieces):
                following = pieces[place + 1].number if place + 1 < len(pieces) else 0
                if not place:
                    body.add(_kind(piece.number, template.PIECE))
                body.add(template.PIECE_HEAD, struct.pack("<3IB", 0, 0, 0, 0), _kind(number, raw.WALL))
                body.add(_reference(following, template.PIECE))
                for end, (node, sides) in enumerate(zip(piece.nodes, piece.sides, strict=True)):
                    body.add(_kind(nodes[node], raw.NODE), (_kind(piece.number, template.PIECE) + bytes([end])) * 2)
                    body.add(struct.pack("<4d", *sides))
                body.add(struct.pack("<2d", bottom, bottom + wall.height), bytes(24))
            body.words(len(openings))
            for own, *_ in openings:
                body.add(_kind(own, raw.OPENING))
            for own, hole, type_kind, type_number, parts in openings:
                self.opening(body, own, number, wall, bottom, hole, type_kind, type_number, parts)
            body.words(0)
            body.mark()

        return write

    def fitting(self, hole):
        if hole.kind == "window":
            number, parts = self.window_type(hole)
            return template.SASHED, number, parts
        number, parts = self.door_type(hole)
        return template.HINGED, number, parts

    def opening(self, body, own, number, wall, bottom, hole, kind, type_number, parts):
        across = 0 if kind == template.SASHED else -wall.thickness / 2
        along, angle, opened, swing = hole.along, 0, OPENED, hole.swing
        if swing and not swing.right:
            along, across, angle = hole.along + hole.width, -across, 180
        if swing and swing.opened is not None:
            opened = round(100 * min(max(swing.opened / ALL, 0), 1))
        body.add(_kind(own, raw.OPENING), struct.pack("<IHIH", 6, 0, opened, 1), _kind(type_number, kind))
        body.add(struct.pack("<4d", along, across, bottom + hole.sill, angle), _kind(number, raw.WALL), bytes(12))
        body.add(_materials(parts))
        body.mark()


def _node(number, members):
    def write(body):
        body.add(_kind(number, raw.NODE), struct.pack("<2I", 1, len(members)))
        for piece, end in members:
            body.add(_kind(piece, template.PIECE), bytes([end]))
        body.mark()

    return write
