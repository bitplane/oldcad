"""The letters of ARCADE's texts, which are made of lines, from pictures of its screen."""

from oldcad.formats.arcade.tables import DOT
from oldcad.formats.gem.tables import decode
from oldcad.shared.lettering import KNOWN, Lettering, strokes

FONT = "ARCADE"
TALL = 8  # steps of the grid in the height of a text, where a capital has 6
_LETTERS = """
! 0,2 0,7/0,0 0,0
" 0,4 0,6/2,4 2,6
# 1,0 1,6/3,0 3,6/0,2 4,2/0,4 4,4
$ 4,5 3,6 1,6 0,5 0,4 1,3 3,3 4,2 4,1 3,0 1,0 0,1/2,0 2,6
% 0,1 5,6/0,6 1,6 1,7 0,7 0,6/4,0 5,0 5,1 4,1 4,0
& 4,3 3,2 2,3 1,3 0,4 0,5 1,6 2,6 3,5 3,4 2,3/1,3 0,2 0,1 1,0 2,0 3,1 4,0/3,1 3,2
' 1,7 1,5 0,4
( 2,6 0,4 0,2 2,0
) 0,6 2,4 2,2 0,0
* 0,1 4,5/0,5 4,1/2,1 2,5/0,3 4,3
+ 2,1 2,5/0,3 4,3
, 0,-2 2,0 2,1 1,1 1,0 2,0
- 0,3 4,3
. 0,0 1,0 1,1 0,1 0,0
/ 0,0 4,4
0 1,0 3,0 4,1 4,5 3,6 1,6 0,5 0,1 1,0
1 0,5 1,6 1,0/0,0 2,0
2 0,5 1,6 3,6 4,5 4,4 0,0 4,0
3 0,5 1,6 3,6 4,5 4,4 3,3 4,2 4,1 3,0 1,0 0,1/2,3 3,3
4 3,0 3,6 0,3 4,3
5 4,6 0,6 0,3 2,4 3,4 4,3 4,1 3,0 1,0 0,1
6 4,6 2,5 0,3 3,3 4,2 4,1 3,0 1,0 0,1 0,3
7 0,6 4,6 4,5 0,1 0,0
8 1,0 3,0 4,1 4,2 3,3 4,4 4,5 3,6 1,6 0,5 0,4 1,3 0,2 0,1 1,0/1,3 3,3
9 0,1 1,0 3,0 4,1 4,5 3,6 1,6 0,5 0,4 1,3 4,3
: 0,0 1,0 1,1 0,1 0,0/0,3 1,3 1,4 0,4 0,3
; 0,-1 1,0 1,1 0,1 0,0 1,0/0,3 1,3 1,4 0,4 0,3
< 3,6 0,3 3,0
= 0,2 4,2/0,4 4,4
> 0,6 3,3 0,0
? 0,5 1,6 3,6 4,5 4,4 2,2/2,0 2,0
@ 4,0 1,0 0,1 0,5 1,6 3,6 4,5 4,3 3,2 2,2 2,3 3,3 3,2
A 0,0 0,4 2,6 4,4 4,0/0,3 4,3
B 0,0 0,6 3,6 4,5 4,4 3,3 4,2 4,1 3,0 0,0/0,3 3,3
C 4,5 3,6 1,6 0,5 0,1 1,0 3,0 4,1
D 0,0 0,6 3,6 4,5 4,1 3,0 0,0
E 4,0 0,0 0,6 4,6/0,3 2,3
F 0,0 0,6 4,6/0,3 2,3
G 4,5 3,6 1,6 0,5 0,1 1,0 3,0 4,1 4,3 2,3
H 0,0 0,6/4,0 4,6/0,3 4,3
I 0,0 2,0/0,6 2,6/1,0 1,6
J 2,6 4,6/3,6 3,1 2,0 1,0 0,1
K 0,0 0,6/0,2 4,6/1,3 4,0
L 0,6 0,0 4,0
M 0,0 0,6 2,4 4,6 4,0
N 0,0 0,6 4,0 4,6
O 1,0 3,0 4,1 4,5 3,6 1,6 0,5 0,1 1,0
P 0,0 0,6 3,6 4,5 4,3 3,2 0,2
Q 1,0 3,0 4,1 4,5 3,6 1,6 0,5 0,1 1,0/2,2 4,0
R 0,0 0,6 3,6 4,5 4,3 3,2 0,2/2,2 4,0
S 4,5 3,6 1,6 0,5 0,4 1,3 3,3 4,2 4,1 3,0 1,0 0,1
T 0,6 4,6/2,6 2,0
U 0,6 0,1 1,0 3,0 4,1 4,6
V 0,6 0,2 2,0 4,2 4,6
W 0,6 0,0 2,2 4,0 4,6
X 0,0 4,6/0,6 4,0
Y 0,6 0,5 2,3 4,5 4,6/2,3 2,0
Z 0,6 4,6 4,5 0,1 0,0 4,0
[ 2,6 0,6 0,0 2,0
\\ 0,4 4,0
] 0,6 2,6 2,0 0,0
^ 0,3 2,5 4,3
_ 0,-1 4,-1
` 0,5 2,3
a 1,4 3,4 4,3 4,0 1,0 0,1 1,2 4,2
b 0,6 0,0 3,0 4,1 4,3 3,4 0,4
c 4,4 1,4 0,3 0,1 1,0 4,0
d 4,6 4,0 1,0 0,1 0,3 1,4 4,4
e 0,2 4,2 4,3 3,4 1,4 0,3 0,1 1,0 3,0
f 1,0 1,5 2,6/0,3 2,3
g 4,0 1,0 0,1 0,3 1,4 4,4 4,-1 3,-2 2,-2
h 0,0 0,6/0,3 1,4 3,4 4,3 4,0
i 0,4 1,4 1,0/0,0 2,0/1,6 1,6
j 2,4 2,-1 1,-2 0,-2/2,6 2,6
k 0,0 0,6/3,4 0,2 3,0
l 0,6 1,6 1,0/0,0 2,0
m 0,0 0,4 1,4 2,3 3,4 4,3 4,0/2,3 2,0
n 0,0 0,4 3,4 4,3 4,0
o 1,0 3,0 4,1 4,3 3,4 1,4 0,3 0,1 1,0
p 0,-2 0,4 3,4 4,3 4,1 3,0 0,0
q 4,-2 4,4 1,4 0,3 0,1 1,0 4,0
r 0,0 0,4/0,2 2,4 3,4
s 4,4 1,4 0,3 1,2 3,2 4,1 3,0 0,0
t 1,5 1,1 2,0/0,4 2,4
u 0,4 0,1 1,0 4,0 4,4
v 0,4 2,0 4,4
w 0,4 0,1 1,0 2,1 3,0 4,1 4,4
x 0,0 4,4/0,4 4,0
y 0,4 0,1 1,0 4,0/4,4 4,-1 3,-2 2,-2
z 0,4 4,4 0,0 4,0
{ 3,6 2,6 1,5 1,4 0,3 1,2 1,1 2,0 3,0
| 0,-1 0,5
} 0,6 1,6 2,5 2,4 3,3 2,2 2,1 1,0 0,0
~ 0,2 1,3 3,3 4,4
"""
_STEPS = {"!": 3, **dict.fromkeys("'|", 4), **dict.fromkeys('"().1:;>I[]filt{', 5)}  # the others have 6
STEP = 6


def _font():
    found = {line[0]: strokes(line[2:]) for line in _LETTERS.strip().splitlines()}
    # The Atari's other letters have room, but nothing is drawn there.
    steps = {letter: _STEPS.get(letter, STEP) for letter in (" ", *found, *decode(range(128, 256)))}
    return Lettering(found, height=6, width=4, step=STEP, under=1, over=0, steps=steps)


KNOWN[FONT] = _font()


def length_of(text):
    """How far it is from the start of a text to where another one could go on from it, in steps of the grid."""
    return sum(KNOWN[FONT].steps.get(letter, STEP) for letter in text)


def length_on_screen(text, height):
    """The same in units, for letters of a height in units. The program only goes on by whole dots."""
    return sum(length_of(letter) * height // (TALL * DOT) * DOT for letter in text)


def goes_below(text):
    """Whether any of the letters go under the line."""
    found = KNOWN[FONT].letters
    return any(y < 0 for letter in text for line in found.get(letter, ()) for _, y in line)


def reach_of(text):
    """How far the last line in a text goes."""
    return KNOWN[FONT].starts(text)[1]


def is_shown(letter):
    return letter == " " or letter in KNOWN[FONT].letters
