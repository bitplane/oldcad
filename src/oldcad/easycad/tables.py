"""What the numbers in an EasyCAD drawing stand for, read from its screen."""

COLOURS = """
000000 00ff00 ff0000 0000ff ffff00 00ffff ff00ff af00ff ff5000 6888ff f89858 a84800 888838 006838 808080 ffffff
"""
PALETTE = tuple(tuple(bytes.fromhex(colour)) for colour in COLOURS.split())

# Which sixteenths of the length of each line pattern are drawn. The rest of the 32 are solid.
CELLS = 16
LINES = """
ffff 9999 aaaa f5f5 fc9f 9f9f c3c3 8181 fc3f dbdb f9f2 f3f3 fe11 ff07 fc93 8888 8080 ffc1
"""
LINES = tuple(int(line, 16) for line in LINES.split())

# Rows of dots, from the top. The last 26 of the 64 are empty.
FILLS = """
ffffffffffffffff aa55aa55aa55aa55 2255885522558855 2214081422418041 2211884422118844 2244881122448811
2010080402018040 0204081020408001 2418814224188142 ff202020ff020202 4488884422111122 3c24243c00000000
0808ff0808080808 1000005800008500 4444444444444444 000000ff000000ff 0814221408000000 28140a058241a050
2244900944229009 8888ff888888ff88 99066006fa0c0060 02018141211f0804 a2948894a2c1ffc1 0808241208081224
8000800000000000 bea2aaa2be80ff80 aa88ff88aa88ff88 0101f11010101f01 80808f080808f880 0101e01010100e01
8080070808087080 aa00aa00aa00aa00 2200880022008800 14f74141417f1414 417f14f7417f14f7 1422c14141221c14
c1221c22c1221c22 21390909f9003f21
"""
FILLS = tuple(bytes.fromhex(fill) for fill in FILLS.split())


def dashes(line):
    """How long each dash and gap of a line pattern is, until it starts again. The first is a dash."""
    cells = f"{LINES[line]:016b}" if line < len(LINES) else "1"
    size = next(size for size in (1, 2, 4, 8, 16) if cells == cells[:size] * (len(cells) // size))
    found = [0]
    for place, cell in enumerate(cells[:size]):
        if place and cell != cells[place - 1]:
            found.append(0)
        found[-1] += 1 / CELLS
    return tuple(found) if len(found) > 1 else ()


def in_turn(line):
    """The same, but if it ends with a dash that's part of the first one, as they join up."""
    first, *rest = dashes(line) or (0,)
    return (first + rest[-1], *rest[:-1]) if len(rest) % 2 == 0 and rest else (first, *rest) if rest else ()


def dots(fill):
    return FILLS[fill] if fill < len(FILLS) else bytes(8)
