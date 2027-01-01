"""What's the same in every Drafix 1 drawing, and isn't in the file: line styles, markers and the widths of letters."""

import math

from oldcad.model.shapes import Arc, Line, Place

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
# The Atari's screen is black and white, and pen 0 is the white one. The numbers also say which pen a plotter takes.
PENS = (WHITE, *[BLACK] * 15)
PIXEL = 25.4 / 28.35  # millimetres on paper, when the whole of a sheet is on the screen
# The lengths of the dashes and gaps, in the screen's pixels.
STYLES = (
    (),
    (2, 6),
    (12, 4),
    (8, 3, 2, 3),
    (4, 2, 3, 2, 3, 2),
    (1, 3),
    (5, 3, 2, 2, 1, 3),
    (4, 2, 4, 2, 2, 2),
)
DASHES = tuple(tuple(length * PIXEL for length in style) for style in STYLES)
UNITS = "in", "ft", "ft", "m", "cm", "mm", "in", "ft", "ft"  # by the number of how lengths are shown

NARROW = 0.6 / 63  # how wide each unit of the letters is, in heights
LETTER = 58 * NARROW  # one of the plainest font's, which are all the same
LINE_SPACING = 1.5  # heights
SLANT = math.atan(8 * 0.6 / 63)  # of the font called Slant
FONTS = (
    "Block",
    "Slant",
    "Santura Bold",
    "Century Bold",
    "Century Bold I",
    "Cursive Bold",
    "Greek / Math",
    "Gothic Bold",
    "Santura",
    "Century",
    "Century Italic",
    "Special",
)
# How wide the letters of each font are, from the space on.
_ROWS = """
3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a
3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a00003a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a00
3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3f3a3a3a3a3a
3a3a3a3a3a403a3a3a3a3a3a3a3a3a00003a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a00
3c1b332a3630481827272d451b451b45392739393c39393939361b1b2d452d36333c393c3c36363c3c152d3c33423c3f
393f3939333c3c4e3939391e301b24000036393336332a36361818331557363639362d3021363045333033183f1b3000
4c1b332a39304b1824272d451b451b45393339393c39393939391b1b2d452d36333f3f393f39394548243042394e483f
3f3f42393c483f4b3f45391e301b2400003f39333f332d3945241e4224664539393f30303045394b3c3933183f1b3000
36243f2a3f304e21362d3345154515513c333c3c3c3f3c3f3c3c1e1e2d452d3f333645423f42424554303f4e395a513f
453f4545485148574b4e451e301b2400004536334533393c45272d3f27694b393f3939332d4b3957424239183f1b3000
3321392a3f304e1e33273348124812543c303c3c3c3f3c3f3c3c1b1b2d482d3f333f453c3f393f3f4e33334e3c57573c
423c4b423f4545514848451e301b2400002d2a212d21272d2d152d2a184b3627392d2a24182d2a3c302d2a18001b3000
2e402c30301e18161a182a302400102c262226262826262626262c302c302c1a292a2a302826282600162a2c40322e2a
302a2b2826262e2a2a2e261a00181e30302c262824222a2826184028282e28222c28222a28260e2a202c261630182e00
2e21332a39304b1824272d451b451e453c303c363f3c3c3c3c3c1e1e2d452d33334845453f4248454536394842544b4b
3f4b48454548454b45453c1e301b24000033362d2d2a2736361e1e30214e363636362d2d2136364e36363318001b3000
40182a3c39304b1227242d4818481842392739393c393939393618182d482d333339393c3936363c3c122a3930423c3f
393f3939333c39483939391e301b2400003333333333273333151b3012543336333327302733303f303030183f1b3000
3815242a2a3033121e1b1e331533142d272427272a272727272714152d332d2733302d2a30272733331b24332739302d
2a2d302a2d333039302d271e301b2400002d2a2430242124331b18331b4b33272a2d24241e332d392d2d24183f1b3000
3115242a2a3033121e1b1e331533142d272427272a272727272714152d332d27332d2a2a2a2d2d2d39212a39243f362a
2d2a30303339363f36332d1e301b2400003027243021272a30211e241b4b36242a2a27271b33273c302d2a183f1b3000
4c1828004872632336363000223218466c2e48494e4e4e44484e18220000004600705068604f4e6c5f2c485c4e806a6c
50745948505e6e8f5e5f46000000004c005e5d525d542e5e5a2e24542e855c545e5e363c2e5c5e7e565c3c0000000000
"""
WIDTHS = [bytes.fromhex("".join(pair)) for pair in zip(*[iter(_ROWS.split())] * 2, strict=True)]


def _circle(x=0, y=0, radius=0.5, start=0.0, end=math.tau):
    return x, y, radius, start, end


_BOX = [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5), (-0.5, -0.5)]
_DIAMOND = [(0, -0.5), (0.5, 0), (0, 0.5), (-0.5, 0), (0, -0.5)]
_PLUS = [[(-0.5, 0), (0.5, 0)], [(0, -0.5), (0, 0.5)]]
_CROSS = [[(-0.5, -0.5), (0.5, 0.5)], [(-0.5, 0.5), (0.5, -0.5)]]
_HEXAGON = [(0.5 * math.cos(side * math.pi / 3), 0.5 * math.sin(side * math.pi / 3)) for side in range(7)]


def _arrow(length, half, closed=True):
    points = [(length, half), (0, 0), (length, -half)]
    return [*points, points[0]] if closed else points


# Each marker's name, and its lines and circles for a size of 1. An arrow points to where the marker is.
MARKERS = (
    ("Cross +", _PLUS),
    ("Cross x", _CROSS),
    ("Box", [_BOX]),
    ("Diamond", [_DIAMOND]),
    ("Circle", [_circle()]),
    ("Solid box", [_BOX, *_CROSS]),
    ("Solid diamond", [_DIAMOND, *_PLUS]),
    ("Solid circle", [_circle(), *_PLUS]),
    ("Omega cross", [_circle(0, 0.375, 0.625, -math.asin(0.6), math.pi + math.asin(0.6))]),
    ("Hemi cross", [_circle(0, 0.5, 0.5, 0, math.pi), [(-0.5, 0), (-0.5, 0.5)], [(0.5, 0), (0.5, 0.5)]]),
    ("Break mark", [[(-0.5, 0), (0, 1), (0, -1), (0.5, 0)]]),
    ("Solid arrow", [_arrow(2, 0.5)]),
    ("Solid lg arrow", [_arrow(2, 0.25)]),
    ("Solid sh arrow", [_arrow(0.5, 0.5)]),
    ("Short arrow", [_arrow(0.5, 0.5, closed=False)]),
    ("Crosshair", [_circle(), [(-1, 0), (1, 0)], [(0, -1), (0, 1)]]),
    ("Diamond *", [_DIAMOND]),
    ("Open lg arrow", [_arrow(2, 0.5, closed=False)]),
    ("Slash", [_CROSS[0]]),
    ("Backslash", [_CROSS[1]]),
    ("Hexagon", [_HEXAGON]),
    ("Detail", [_circle(), _PLUS[0]]),
    ("Round", [_circle(), [(-0.25, -0.55), (0.25, 0.55)]]),
)


def marker(number, point, size, angle, pen):
    """The lines and arcs of a marker, where it goes."""
    place = Place.at(point, (size, size), angle)
    found = []
    for part in MARKERS[number][1]:
        if isinstance(part, tuple):
            x, y, radius, start, end = part
            found.append(Arc(place.point((x, y)), radius * size, start + angle, end + angle, pen))
        else:
            closed = part[0] == part[-1]
            found.append(Line([place.point(corner) for corner in (part[:-1] if closed else part)], pen, closed))
    return found


def width(text, font=0):
    """How long a line of text is, in heights."""
    widths = WIDTHS[font]
    return NARROW * sum(widths[ord(letter) - 32] if 32 <= ord(letter) < 128 else widths[33] for letter in text)
