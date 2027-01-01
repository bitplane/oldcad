"""Reads and writes records from a list of what's in them, with the high byte of every number first."""

import math
import struct

from oldcad.errors import FormatError

FURTHEST = 1e9


class Reader:
    def __init__(self, data, name=""):
        self.data, self.at, self.name = data, 0, name

    @property
    def left(self):
        return len(self.data) - self.at

    def take(self, size):
        if not 0 <= size <= self.left:
            raise FormatError(f"The end of {self.name or 'the file'} is missing")
        self.at += size
        return self.data[self.at - size : self.at]

    def one(self, code):
        """One value: a number, a tuple of them, some letters or a record."""
        if not isinstance(code, str):
            return self.record(code)
        if code == "text":
            return self.take(self.left).partition(b"\0")[0].decode("latin-1")
        found = struct.unpack(f">{code}", self.take(struct.calcsize(f">{code}")))
        if code.endswith("s"):
            return found[0].partition(b"\0")[0].decode("latin-1")
        if any(isinstance(value, float) and not abs(value) < FURTHEST for value in found):
            raise FormatError(f"A number in {self.name} can't be right")
        return found if len(found) > 1 else found[0]

    def record(self, fields):
        """The values in a record by their names, given the name, code and count of each.

        A count is a number, or works one out from the values before it, or is None if there's only one.
        """
        values = {}
        for name, code, count in fields:
            if count is None:
                values[name] = self.one(code)
                continue
            many = count(values) if callable(count) else count
            if many * size_of(code) > self.left:
                raise FormatError(f"There can't be {many} {name} in {self.name}")
            values[name] = [self.one(code) for _ in range(many)]
        return values


def size_of(code):
    """How many bytes something takes at least."""
    if code == "text":
        return 1
    if isinstance(code, str):
        return struct.calcsize(f">{code}")
    return sum(size_of(part) * (1 if count is None else 0 if callable(count) else count) for _, part, count in code)


def build(fields, values):
    """The bytes of a record."""
    data = b""
    for name, code, count in fields:
        for value in [values[name]] if count is None else values[name]:
            data += _build(code, value)
    return data


def _build(code, value):
    if not isinstance(code, str):
        return build(code, value)
    if code == "text":
        return value.encode("latin-1", "replace") + b"\0"
    if code.endswith("s"):
        size = struct.calcsize(code)
        return value.encode("latin-1", "replace")[: size - 1].ljust(size, b"\0")
    found = value if isinstance(value, (tuple, list)) else (value,)
    if not all(math.isfinite(number) and abs(number) < FURTHEST or isinstance(number, int) for number in found):
        raise FormatError("CYCAS can't have a number this big")
    return struct.pack(f">{code}", *found)
