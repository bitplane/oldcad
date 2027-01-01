"""The letters of the program's labels, taken from a picture of its screen.

A line has a letter, and then its 8 rows of dots from the top, with the leftmost dot in the highest bit. The screen isn't
square: a dot is taller than it's wide. The ones with accents are made from those.
"""

import unicodedata

from oldcad.shared import accents
from oldcad.shared.lettering import KNOWN, Lettering, strokes_of_dots

FONT = "Topaz 8"
ROWS = r"""
! 1818181818001800
" 6c6c000000000000
# 6c6cfe6cfe6c6c00
$ 183e603c067c1800
% 0066acd8366acc00
& 386c6876dcce7b00
' 1818300000000000
( 0c18303030180c00
) 30180c0c0c183000
* 00663cff3c660000
+ 0018187e18180000
, 0000000000181830
- 0000007e00000000
. 0000000000181800
/ 03060c183060c000
0 3c666e7e76663c00
1 1838781818181800
2 3c66060c18307e00
3 3c66061c06663c00
4 1c3c6cccfe0c0c00
5 7e607c0606663c00
6 1c30607c66663c00
7 7e06060c18181800
8 3c66663c66663c00
9 3c66663e060c3800
: 0018180000181800
; 0018180000181830
< 0006186018060000
= 00007e007e000000
> 0060180618600000
? 3c66060c18001800
@ 7cc6ded6dec07800
A 3c66667e66666600
B 7c66667c66667c00
C 1e30606060301e00
D 786c6666666c7800
E 7e60607860607e00
F 7e60607860606000
G 3c66606e66663e00
H 6666667e66666600
I 3c18181818183c00
J 0606060606663c00
K c6ccd8f0d8ccc600
L 6060606060607e00
M c6eefed6c6c6c600
N c6e6f6decec6c600
O 3c66666666663c00
P 7c66667c60606000
Q 78ccccccccdc7e00
R 7c66667c6c666600
S 3c66703c0e663c00
T 7e18181818181800
U 6666666666663c00
V 666666663c3c1800
W c6c6c6d6feeec600
X c3663c183c66c300
Y c3663c1818181800
Z fe0c183060c0fe00
[ 3c30303030303c00
\ c06030180c060300
] 3c0c0c0c0c0c3c00
^ 10386cc600000000
_ 00000000000000fe
` 18180c0000000000
a 00003c063e663e00
b 60607c6666667c00
c 00003c6060603c00
d 06063e6666663e00
e 00003c667e603c00
f 1c307c3030303000
g 00003e66663e063c
h 60607c6666666600
i 1800181818180c00
j 0c000c0c0c0c0c78
k 6060666c786c6600
l 1818181818180c00
m 0000ecfed6c6c600
n 00007c6666666600
o 00003c6666663c00
p 00007c66667c6060
q 00003e66663e0606
r 00007c6660606000
s 00003c603c067c00
t 30307c3030301c00
u 0000666666663e00
v 00006666663c1800
w 0000c6c6d6fe6c00
x 0000c66c386cc600
y 00006666663c1830
z 00007e0c18307e00
{ 0e18187018180e00
| 1818181818181800
} 7018180e18187000
~ 729c000000000000
"""
STEP = 8  # dots from one letter to the next
WIDTH = 6.0  # of a letter, from the middle of its first dot to the middle of its last
TALL = 6  # the same for a capital
BELOW = 1  # the last row, which is under the line that they stand on


def _known():
    letters = {}
    for line in ROWS.strip("\n").splitlines():
        lines = strokes_of_dots(bytes.fromhex(line[2:]), STEP)
        letters[line[0]] = [[(x, y - BELOW) for x, y in points] for points in lines]
    for letter in map(chr, range(0xC0, 0x100)):
        base, *marks = unicodedata.normalize("NFD", letter)
        if marks and base in letters:
            top = TALL if base.isupper() else max(y for points in letters[base] for _, y in points)
            box = 0, -top, WIDTH, 0
            added = [[(x, -y) for x, y in points] for mark in marks for points in accents.lines(mark, box, TALL)]
            letters[letter] = letters[base] + added
    return Lettering(letters, TALL, WIDTH, STEP, 1, 0)


KNOWN[FONT] = _known()


def length(words):
    """How long a label is, in widths of a letter."""
    return max(0, (len(words) - 1) * STEP + WIDTH) / WIDTH
