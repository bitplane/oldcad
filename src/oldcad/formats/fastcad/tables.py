"""What the numbers in a FastCAD drawing stand for."""

from oldcad.formats.deltacad.tables import width as width_of  # of the letters of Arial

# The program's own colours, read from its screen.
COLOURS = """
000000 00ff00 e00000 0000ff ffff00 00ffff ff00ff af00ff ff6700 6888ff f89858 a84800 888838 006838 606060 ffffff
f5f5f5 000000 a6a6a6 fff8e0 008080 e87640 678096 509e65 b1403d a84a79 408080 4393be 8080c0 fff0bd 56abab 56abab
25160b 372110 492c15 5b371a 6d421f 7f4d24 915829 a3632e ad7445 b7855c c19673 cba78a d5b8a1 dfc9b8 e9dacf f3ebe6
080a3b 0b0b57 0e0c73 110d8f 140eab 170fc7 1a10e3 1d11ff 362bff 4f45ff 685fff 8179ff 9a93ff b3adff ccc7ff e5e1ff
03373b 044f57 056773 067f8f 0797ab 08afc7 09c7e3 0adfff 25e2ff 40e5ff 5be8ff 76ebff 91eeff acf1ff c7f4ff e2f7ff
062e17 084422 0a5a2d 0c7038 0e8643 109c4e 12b259 14c864 2ece75 48d486 62da97 7ce0a8 96e6b9 b0ecca caf2db e4f8ec
0a3907 0f5509 14710b 198d0d 1ea90f 23c511 28e113 2dfd15 44fd2f 5bfd49 72fd63 89fd7d a0fd97 b7fdb1 cefdcb e5fde5
2d3a0c 43560f 597212 6f8e15 85aa18 9bc61b b1e21e c7fe21 cdfe39 d3fe51 d9fe69 dffe81 e5fe99 ebfeb1 f1fec9 f7fee1
3b3709 57500c 73690f 8f8212 ab9b15 c7b418 e3cd1b ffe61e ffe837 ffea50 ffec69 ffee82 fff09b fff2b4 fff4cd fff6e6
3a1d04 562806 723308 8e3e0a aa490c c6540e e25f10 fe6a12 fe7a2c fe8a46 fe9a60 feaa7a feba94 fecaae fedac8 feeae3
3a0303 560403 720503 8e0603 aa0703 c60803 e20903 fe0a03 fe251f fe403b fe5b57 fe7673 fe918f feacab fec7c7 fee2e3
3a071d 560729 720735 8e0741 aa074d c60759 e20765 fe0771 fe2280 fe3d8f fe589e fe73ad fe8ebc fea9cb fec4da fedfe9
3a042b 56063f 720853 8e0a67 aa0c7b c60e8f e210a3 fe12b7 fe2cbf fe46c7 fe60cf fe7ad7 fe94df feaee7 fec8ef fee2f7
34063b 4a0757 600873 76098f 8c0aab a70bc7 b80ce3 ce0dff d327ff d841ff dd5bff e275ff e78fff eca9ff f1c3ff f6ddff
24063b 360657 480673 5a068f 6c06ab 7e06c7 9006e3 a206ff ac21ff b63cff c057ff ca72ff d48dff dea8ff e8c3ff ffdef2
1c1c1c 282828 343434 404040 4c4c4c 585858 646464 707070 7f7f7f 8e8e8e 9d9d9d acacac bbbbbb cacaca d9d9d9 e8e8e8
"""
PALETTE = tuple(tuple(bytes.fromhex(colour)) for colour in COLOURS.split())
SAME = 31  # the colour of whatever was drawn before, or of the copy for the first things in a symbol

HOLLOW, SOLID = 0, 1  # the numbers of fills that every drawing has

# The height of a text is the font's own idea of it, and a capital of Arial goes this far up from the line it stands on.
CAPITAL, COURIER_CAPITAL = 0.93, 0.76
LETTER = 0.61  # the width of an average letter of Arial, in heights
ITALIC = 0.21  # how far those letters lean, in radians
WIDE = 1.167  # how many heights wide the em of Arial is
COURIER, STEP = "Courier New", 0.7375  # how far it is from one of its letters to the next, in heights
BETWEEN = 0.2  # the part of that which is only space
LINE = 1.5  # how far apart lines are, in heights
ABOVE = 1.376  # how far under its point a text goes that has a gap there


def length_of(text, font="Arial"):
    """How long a line of text is, in heights."""
    return len(text) * STEP if font == COURIER else width_of(text) * WIDE
