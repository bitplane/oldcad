"""BeckerCAD's letters, traced from its screen, and where the program puts each one.

They're on a grid whose steps are a 14th of the height of a capital, and a letter is usually 14 of those from the last.
"""

from dataclasses import dataclass

from oldcad.shared.atari import decode, encode
from oldcad.shared.lettering import KNOWN, Lettering, nearest, strokes

HEIGHT, WIDTH, STEP = 14, 10, 14
LEFT, BASE = 1, 15  # from the place of a letter to its left edge, and down to the line that it stands on
GAP = 3  # between letters that are only as wide as they need to be
SPACE = 14  # from one to the next if there's a space between, which has nothing on its left
SLANT = 0.2867  # the lean of its italics, in radians
UNDER = 5  # from the line that they stand on down to where they don't move when they lean
NARROW = " Proportional"  # after the name of a font, for letters like that
STANDARD = "BeckerCAD Standard"
FILES = {
    STANDARD: "STANDARD",
    "BeckerCAD Antiqua": "ANTIQUA",
    "BeckerCAD Draft": "DRAFT",
    "BeckerCAD Script": "SCRIPT",
    "BeckerCAD Greek": "GREEK",
}
SIGNS = {127: "△", 130: "ø", 131: "⧄", 133: "°"}  # the program has these in the places of some accented letters
CODES = {sign: code for code, sign in SIGNS.items()} | {"Ø": 130, "⌀": 130}

# Each letter and the lines in it, from the left edge and up from the line that it stands on.
CODE = {
    STANDARD: r"""
!4,14_5,14_5,5_4,5_4,14/4,2_5,2_5,1_4,1_4,2 "1,14_2,14_2,11_1,11_1,14/6,14_7,14_7,11_6,11_6,14
#0,10_10,10/0,4_10,4/2,12_2,2/8,12_8,2 $0,2_2,0_8,0_10,2_10,5_8,7_2,7_0,9_0,12_2,14_8,14_10,12/4,15_4,-1/6,15_6,-1
%0,14_4,14_4,10_0,10_0,14/0,0_10,14/6,4_10,4_10,0_6,0_6,4 &4,7_2,10_2,12_4,14_6,14_8,12_8,10_5,7_4,7_4,6_5,6_5,7/4,6
  _1,3_1,2_3,0_8,0_10,2_10,4/5,6_9,1_10,0 '1,14_1,11 (5,14_3,14_1,12_1,2_3,0_5,0 )5,14_7,14_9,12_9,2_7,0_5,0
*0,7_10,7/1,11_9,3/1,3_9,11/5,12_5,2 +0,7_10,7/5,12_5,2 ,3,0_4,0_5,1_5,3_4,3_4,1_3,0 -0,7_10,7 .4,2_5,2_5,1_4,1_4,2
/0,0_10,14 00,12_0,2_2,0_8,0_10,2_10,12_8,14_2,14_0,12 10,9_5,14_5,0/0,0_10,0 20,12_2,14_8,14_10,12_10,9_0,0_10,0
30,12_2,14_8,14_10,12_10,9_8,7_10,5_10,2_8,0_2,0_0,2/3,7_8,7 410,4_0,4_0,6_8,14_8,0 50,2_2,0_8,0_10,2_10,5_8,7_0,7
  _0,14_10,14 60,7_8,7_10,5_10,2_8,0_2,0_0,2_0,12_2,14_8,14_10,12 70,12_2,14_8,14_10,12_4,0/4,6_10,6
82,7_0,5_0,2_2,0_8,0_10,2_10,5_8,7/8,7_2,7_0,9_0,12_2,14_8,14_10,12_10,9_8,7 90,2_2,0_9,0_10,2_10,12_8,14_2,14_0,12
  _0,9_2,7_10,7 :4,8_5,8_5,7_4,7_4,8/4,2_5,2_5,1_4,1_4,2 ;4,0_5,0_6,2_6,8_5,8_5,2_4,0/5,11_6,11_6,10_5,10_5,11
<8,11_2,6_8,1 =0,10_10,10/0,5_10,5 >2,11_8,6_2,1 ?1,13_2,14_8,14_9,13_9,11_4,7_4,5_5,5/4,2_5,2_5,1_4,1_4,2
@7,9_2,9_2,6_9,6_9,10_7,13_2,13_0,10_0,3_3,0_7,0_10,3 A0,5_10,5/0,0_0,9_5,14_10,9_10,0 B4,7_8,7_10,5_10,2_8,0_0,0
  _0,14_8,14_10,12_10,9_8,7 C10,12_8,14_2,14_0,12_0,2_2,0_8,0_10,2 D0,14_7,14_10,11_10,3_7,0_0,0_0,14
E0,7_10,7/10,0_0,0_0,14_10,14 F0,7_10,7/0,0_0,14_10,14 G5,6_10,6_10,2_8,0_2,0_0,2_0,12_2,14_8,14_10,12_10,10
H0,14_0,0/0,7_10,7/10,14_10,0 I0,14_10,14/0,0_10,0/5,14_5,0 J0,6_0,2_2,0_8,0_10,2_10,14 K0,14_0,0/10,14_0,7_10,0
L0,14_0,0_10,0 M0,0_0,14_5,9_10,14_10,0 N0,0_0,14_0,13_10,0_10,14 O0,12_0,2_2,0_8,0_10,2_10,12_8,14_2,14_0,12
P0,7_8,7_10,9_10,12_8,14_0,14_0,0 Q7,3_10,0/8,0_10,2_10,12_8,14_2,14_0,12_0,2_2,0_8,0 R0,0_0,14_8,14_10,12_10,9_8,7
  _0,7_10,0 S0,2_2,0_8,0_10,2_10,5_8,7_2,7_0,9_0,12_2,14_8,14_10,12 T0,14_10,14/5,14_5,0 U0,14_0,2_2,0_8,0_10,2_10,14
V0,14_5,0_10,14 W0,14_0,0_5,5_10,0_10,14 X0,14_10,0/0,0_10,14 Y0,14_5,9_5,0/5,9_10,14 Z0,14_10,14_0,0_10,0
[3,14_0,14_0,0_3,0 \1,14_9,0 ]7,14_10,14_10,0_7,0 ^0,9_5,14_10,9 _-1,0_12,0 `0,14_3,11 a0,8_9,8_10,5_1,5_0,4_0,1_1,0
  _9,0_10,1_10,5 b0,14_0,0_9,0_10,1_10,7_9,8_0,8 c10,7_9,8_1,8_0,7_0,1_1,0_9,0_10,1 d10,14_10,0_1,0_0,1_0,7_1,8_10,8
e0,3_10,3_10,7_9,8_1,8_0,7_0,1_1,0_10,0 f0,8_10,8/5,0_5,13_6,14_10,14 g0,-1_9,-1_10,0_10,7_9,8_1,8_0,7_0,3_1,2_10,2
h0,14_0,0/0,7_1,8_9,8_10,7_10,0 i0,0_10,0/5,11_6,11_6,10_5,10_5,11/5,8_6,8_6,0 j0,0_1,-1_5,-1_6,0_6,7_5,7/5,11_6,11
  _6,10_5,10_5,11 k1,14_1,0/6,13_1,8_9,0 l1,0_9,0/3,14_5,14_5,0 m0,0_0,7_1,8_4,8_5,7_5,0/5,7_6,8_9,8_10,7_10,0
n2,0_2,7_3,8_7,8_8,7_8,0 o0,7_0,1_1,0_9,0_10,1_10,7_9,8_1,8_0,7 p0,2_9,2_10,3_10,7_9,8_0,8_0,-1
q10,2_1,2_0,3_0,7_1,8_10,8_10,-1 r2,8_2,0/2,7_3,8_7,8_8,7 s0,1_1,0_9,0_10,1_10,3_9,4_1,4_0,5_0,7_1,8_9,8_10,7
t0,8_10,8/5,14_5,1_6,0_9,0_10,1 u0,8_0,1_1,0_9,0_10,1_10,8 v0,8_5,0_10,8 w0,8_0,0_5,5_10,0_10,8 x0,8_10,0/0,0_10,8
y0,8_0,2_1,1_9,1_10,2/9,-2_10,-1_10,8 z0,8_10,8_0,0_10,0 {2,14_1,12_2,8_0,7_2,6_1,2_2,0 |5,14_5,0
}8,14_9,12_8,8_10,7_8,6_9,2_8,0 ~0,6_3,10_7,2_10,6 △0,0_10,0_5,10_0,0 Ç3,-3_6,-1_6,0/10,2_8,0_2,0_0,2_0,12_2,14_8,14
  _10,12 ü0,11_1,11_1,10_0,10_0,11/0,8_0,1_1,0_9,0_10,1_10,8/9,11_10,11_10,10_9,10_9,11 ø0,2_10,12/8,10_6,12_4,12
  _2,11_1,10_0,8_0,6_1,3_2,3_4,2_6,2_8,3_9,4_10,6_10,8_9,10_8,10 ⧄0,2_10,12/8,10_2,10_2,4_8,4_8,10
ä0,11_1,11_1,10_0,10_0,11/0,8_9,8_10,5_1,5_0,4_0,1_1,0_9,0_10,1_10,5/9,11_10,11_10,10_9,10_9,11
°0,12_0,10_2,8_4,8_6,10_6,12_4,14_2,14_0,12 ì2,0_8,0/4,13_7,9/4,7_8,7/6,7_6,0 Ä0,14_1,14_1,13_0,13_0,14/0,6_10,6/0,0
  _0,9_5,14_10,9_10,0/9,14_10,14_10,13_9,13_9,14 Å0,5_10,5/0,0_0,7_5,11_10,7_10,0/4,14_6,14_6,12_4,12_4,14
É0,5_10,5/3,11_7,14/10,0_0,0_0,10_10,10 æ0,10_5,10_5,1_4,0_1,0_0,1_0,4_1,5_9,5_10,6_10,9_9,10_6,10_6,0_10,0
Æ0,7_10,7/0,0_0,11_5,14_5,0_10,0/5,14_10,14 ô0,7_0,1_1,0_9,0_10,1_10,7_9,8_1,8_0,7/2,11_5,14_8,11
ö0,11_1,11_1,10_0,10_0,11/0,7_0,1_1,0_9,0_10,1_10,7_9,8_1,8_0,7/9,11_10,11_10,10_9,10_9,11 ò0,7_0,1_1,0_9,0_10,1_10,7
  _9,8_1,8_0,7/3,14_7,11 û0,8_0,1_1,0_9,0_10,1_10,8/2,11_5,14_8,11 ù0,8_0,1_1,0_9,0_10,1_10,8/3,14_7,11
ÿ0,8_0,2_1,1_9,1_10,2/2,13_4,13_4,11_2,11_2,13/6,13_8,13_8,11_6,11_6,13/9,-2_10,-1_10,8 Ö0,14_1,14_1,13_0,13_0,14
  /0,10_0,2_2,0_8,0_10,2_10,10_8,12_2,12_0,10/9,14_10,14_10,13_9,13_9,14 Ü0,14_1,14_1,13_0,13_0,14/0,11_0,2_2,0_8,0
  _10,2_10,11/9,14_10,14_10,13_9,13_9,14 ¢4,11_6,10_6,8/4,-2_6,-1_6,1/10,7_9,8_1,8_0,7_0,2_1,1_9,1_10,2
£0,8_7,8/10,0_0,0_2,1_2,12_5,14_10,14 ¥0,14_5,9_5,0/1,7_9,7/5,9_10,14 ß0,-1_1,0_1,12_3,14_8,14_10,12_10,10_8,8_3,8
  /3,0_8,0_10,2_10,6_8,8 ƒ0,14_1,14_1,13_0,13_0,14/0,11_0,2_2,0_8,0_10,2_10,11/9,14_10,14_10,13_9,13_9,14
""",
}


def _letterings(code):
    """A font with its letters the same distance apart, and one with them as close as they can be."""
    letters = {word[0]: strokes(word[1:].replace("_", " ")) for word in code.replace("\n  ", "").split()}
    lefts = {letter: min(x for line in lines for x, _ in line) for letter, lines in letters.items()}
    close = {letter: [[(x - lefts[letter], y) for x, y in line] for line in lines] for letter, lines in letters.items()}
    steps = {letter: max(x for line in lines for x, _ in line) + GAP for letter, lines in close.items()}
    even = Lettering(letters, HEIGHT, WIDTH, STEP, 3, 2)
    return even, Lettering(close, HEIGHT, WIDTH, STEP, 3, 2, steps | {" ": SPACE}), lefts


_LEFTS = {}
for _name, _code in CODE.items():
    KNOWN[_name], KNOWN[_name + NARROW], _LEFTS[_name] = _letterings(_code)


def base_of(name):
    """The name of a font without the word for letters that are close together."""
    return name.removesuffix(NARROW)


def name_of(file):
    """Our name for a font, from that of its file."""
    stem = file.rpartition(".")[0].upper() or file.upper()
    return next((name for name, known in FILES.items() if known == stem), stem.title() or None)


def length_of(text):
    """How long a text is, in widths of a letter."""
    return (len(text) * STEP - STEP + WIDTH) / WIDTH if text else 0


@dataclass(frozen=True)
class Font:
    """Where the letters of a font go, in steps of the grid. One that isn't known is taken to be like the usual one."""

    base: str | None
    proportional: bool = False

    @property
    def name(self):
        return (self.base or STANDARD) + NARROW * self.proportional

    @property
    def _known(self):
        return self.base if self.base in _LEFTS else STANDARD

    def letter(self, code):
        code &= 255
        return SIGNS.get(code) or (decode(bytes([code])) if code >= 32 else "?")

    def code(self, letter):
        return CODES.get(letter) or encode(letter)[0]

    def known(self, text):
        """A text with only the letters that the font has."""
        letters = KNOWN[self._known].letters
        swapped = text.replace("Ø", "ø").replace("⌀", "ø")
        return "".join(nearest(letter, letters) if not letter.isspace() else " " for letter in swapped)

    def left(self, letter):
        """From the place of a letter to its left edge."""
        if not self.proportional:
            return LEFT
        return LEFT + _LEFTS[self._known][letter] if letter in _LEFTS[self._known] else 0

    def _wide(self, letter):
        return KNOWN[self._known + NARROW].steps.get(letter, SPACE)

    def step(self, letter, after):
        """From the place of a letter to that of the next one."""
        if not self.proportional:
            return STEP
        return self.left(letter) + self._wide(letter) - self.left(after)

    def length(self, text):
        """From the left edge of the first letter to the right edge of the last."""
        if not self.proportional:
            return length_of(text) * WIDTH
        return sum(map(self._wide, text)) - GAP
