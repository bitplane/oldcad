"""Unpacks what PKWARE's Data Compression Library has packed, which it calls imploding."""

from oldcad.errors import FormatError

# How many bits the codes of the letters, lengths and distances have. The low half of each byte is a number of bits,
# and the high half is how many more in a row have the same.
LETTERS = bytes.fromhex(
    "0b7c08071c07bc0d4c040a080c0a0c0a08170809070607080706370817180c0b07090b0c060716050718060b09060716"
    "070b26070908190b080b090c080c05260526050b07050615060a350807180a1b2cfdfdfdfcfcfc0d0c2d0c2d0c3d0c2d2cad"
)
LENGTHS = bytes([2, 35, 36, 53, 38, 23])
DISTANCES = bytes([2, 20, 53, 230, 247, 151, 248])
SHORTEST = 3, 2, 4, 5, 6, 7, 8, 9, 10, 12, 16, 24, 40, 72, 136, 264  # for each code of a length
MORE_BITS = 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8  # to add to that
END = 519  # the length that comes after everything
LONGEST = 13  # bits in a code


def _codes(sizes):
    """What each of the next bits can stand for, with how many of them it takes."""
    lengths = [size & 15 for size in sizes for _ in range((size >> 4) + 1)]
    table = [None] * (1 << LONGEST)
    code = 0
    for size in range(1, LONGEST + 1):
        code <<= 1
        for symbol, length in enumerate(lengths):
            if length != size:
                continue
            # The first bit is the highest one, and they're all the wrong way round.
            bits = int(f"{code ^ ((1 << size) - 1):0{size}b}"[::-1], 2)
            for place in range(bits, 1 << LONGEST, 1 << size):
                table[place] = symbol, size
            code += 1
    return table


_LETTERS, _LENGTHS, _DISTANCES = map(_codes, (LETTERS, LENGTHS, DISTANCES))


class _Bits:
    def __init__(self, data):
        self.data = data
        self.place = 0
        self.held = self.count = 0

    def fill(self):
        """Have enough for a code or a number."""
        if self.count < 16:
            self.held |= int.from_bytes(self.data[self.place : self.place + 6], "little") << self.count
            self.place += 6
            self.count += 48
            if self.place > len(self.data) + 12:
                raise FormatError("The packed part of the file ends too soon")

    def take(self, count):
        self.fill()
        found = self.held & ((1 << count) - 1)
        self.held >>= count
        self.count -= count
        return found

    def code(self, table):
        self.fill()
        found = table[self.held & ((1 << LONGEST) - 1)]
        if found is None:
            raise FormatError("The packed part of the file is damaged")
        self.held >>= found[1]
        self.count -= found[1]
        return found[0]


def explode(data, most, tolerant=False):
    """What's in some packed data, if it's not more than so many bytes. A tolerant one stops where it's damaged."""
    if len(data) < 3 or data[0] > 1 or not 4 <= data[1] <= 6:
        raise FormatError("The packed part of the file doesn't start as it should")
    coded, near = data[0], data[1]
    bits, found = _Bits(data[2:]), bytearray()
    try:
        while True:
            if not bits.take(1):
                found.append(bits.code(_LETTERS) if coded else bits.take(8))
                continue
            kind = bits.code(_LENGTHS)
            length = SHORTEST[kind] + bits.take(MORE_BITS[kind])
            if length == END:
                return bytes(found)
            low = 2 if length == 2 else near
            back = (bits.code(_DISTANCES) << low) + bits.take(low) + 1
            if back > len(found):
                raise FormatError("The packed part of the file is damaged")
            if len(found) + length > most:
                raise FormatError("There's too much in the packed part of the file")
            piece = found[-back:][:length]
            found += (piece * (length // len(piece) + 1))[:length]
    except FormatError:
        if tolerant:
            return bytes(found)
        raise
