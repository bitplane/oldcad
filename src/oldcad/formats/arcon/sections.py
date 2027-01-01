"""An ArCon project as the parts that it's made of, to change some of them and put it together again."""

import struct

from oldcad.errors import FormatError
from oldcad.formats.arcon import document as raw
from oldcad.formats.arcon.document import EXTRA, PLACE, TABLE

SETTINGS = 12  # a table of its own, for what comes before the other sections
EMPTY = struct.pack("<3I", 12, 0, 0)
MOST_BYTES = 1 << 31
STOREYS = raw.STOREYS << 16


class Sections:
    """What each place in the table has, by the number there, which is its building and kind."""

    def __init__(self, data):
        count = struct.unpack_from("<I", data, 28)[0] + EXTRA
        self.head, self.places = data[:TABLE], []  # the number of each, and its bytes or storeys
        found = []
        for place in range(count):
            number, start, size, _ = struct.unpack_from("<4I", data, TABLE + PLACE * place)
            section = data[start : start + size] if start else None
            if start:
                found.append((start, size, place))
            if start and number & ~0xFFFF == STOREYS:
                storeys, end = [], start + size
                for index in range(struct.unpack_from("<I", section)[0]):
                    at, size = struct.unpack_from("<2I", section, 8 + PLACE * index)
                    if at != end:
                        raise FormatError("The storeys of a project aren't where they usually are")
                    storeys.append(data[at : at + size])
                    end = at + size
                found[-1] = start, end - start, place
                section = storeys
            self.places.append([number, section])
        self.order, self.loose = [], {}  # the places as they are in the file, and the bytes before some of them
        self.base = end = TABLE + PLACE * count
        for start, size, place in sorted(found):
            if start > end:
                self.loose[place] = data[end:start]
            self.order.append(place)
            end = start + size

    def to_bytes(self):
        base = TABLE + PLACE * len(self.places)
        body, starts = bytearray(), {}
        moved = base - self.base
        for place in self.order:
            number, section = self.places[place]
            if place in self.loose:
                body += self.loose[place]
            starts[place] = base + len(body)
            if isinstance(section, list):
                at = starts[place] + 4 + PLACE * len(section)
                table = struct.pack("<I", len(section))
                for index, storey in enumerate(section):
                    table += struct.pack("<4I", index, at, len(storey), _sum(storey))
                    at += len(storey)
                body += table + b"".join(section)
            else:
                if number == SETTINGS << 16 and moved:
                    section = _moved(section, moved)
                body += section
        if base + len(body) > MOST_BYTES:
            raise FormatError("That's too much for ArCon+")
        table = b""
        for place, (number, section) in enumerate(self.places):
            at = starts.get(place, 0)
            if isinstance(section, list):
                section = bytes(body[at - base : at - base + 4 + PLACE * len(section)])
            elif at:
                section = bytes(body[at - base : at - base + len(section)])
            table += struct.pack("<4I", number, at, len(section or b""), _sum(section or b""))
        head = self.head[:20] + struct.pack("<I", base + len(body)) + self.head[24:28]
        return head + struct.pack("<2I", len(self.places) - EXTRA, sum(table)) + table + bytes(body)

    def __getitem__(self, number):
        return next((section for found, section in self.places if found == number and section is not None), None)

    def __setitem__(self, number, section):
        """Change a section, or put a new one in a place that's free. Without any bytes, it goes."""
        for place, (found, old) in enumerate(self.places):
            if found == number and old is not None:
                self.places[place] = [number, section] if section else [0, None]
                if not section:
                    self.order.remove(place)
                return
        if section:
            place = max(place for place, (_, old) in enumerate(self.places) if old is None)
            self.places[place] = [number, section]
            self.order.append(place)

    def add_building(self, storeys):
        """A building without anything in it, like the first one, and the number of its storeys."""
        first = next(place for place, (number, _) in enumerate(self.places) if number == STOREYS)
        several = [number for number, section in self.places if number & ~0xFFFF == STOREYS and section is not None]
        more = raw.BUILDING * len(several)
        for number, section in self.places[first : first + (len(self.places) - first) // len(several)]:
            place = len(self.places)
            if section is None:
                self.places.append([0, None])
                continue
            if isinstance(section, list):
                section = storeys
            elif number != raw.OBJECTS << 16:
                section = EMPTY
            self.places.append([number + more, section])
            self.order.append(place)
        return STOREYS + more


def _sum(data):
    return sum(data) & 0xFFFFFFFF


def _moved(section, by):
    """The table of the settings when they've moved."""
    data = bytearray(section)
    for place in range(4, len(data) - PLACE + 1, PLACE):
        start = struct.unpack_from("<I", data, place + 4)[0]
        if start:
            struct.pack_into("<I", data, place + 4, start + by)
    return bytes(data)
