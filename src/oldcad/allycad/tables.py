"""AllyCAD's colours, line types and letters."""

# The colours of its pens, from the program. The first is only there to count from, as pen 0 is the layer's.
_PENS = (
    "ff0000ff0000808000ffff0000ff0000800000808000ffff0000ff000080800080ff00ffffffff808080000000c0c0c0"
    "5500007f2d2aaa0800aa5c55bf4c3fdf391fff2600e7a697ff997fffbdaa5515007f422aaa3300aa7155bf6c3fdf691f"
    "ff6600e7b997ffb87fffd3aa552a007f562aaa5d00aa8655bf8c3fdf991fffa500e7cd97ffd87fffe8aa553f007f6d2a"
    "aa8800aa9b55bfac3fdfc81fffe500e7e197fff87ffffdaa5555007c7f2aa1aa00a2aa55b2bf3fc5df1fd8ff00d8e797"
    "e5ff7febffaa3f5500677f2a77aa008daa5592bf3f95df1f99ff00c4e797c5ff7fd5ffaa2a5500527f2a4caa0078aa55"
    "72bf3f66df1f59ff00b0e797a5ff7fc0ffaa1555003c7f2a22aa0063aa5552bf3f36df1f19ff009ce79785ff7fabffaa"
    "0055002a7f2d00aa0855aa5c3fbf4c1fdf3900ff2697e7a67fff99aaffbd0055152a7f4200aa3355aa713fbf6c1fdf69"
    "00ff6697e7b97fffb8aaffd300552a2a7f5700aa5d55aa863fbf8c1fdf9900ffa597e7cd7fffd8aaffe800553f2a7f6d"
    "00aa8855aa9b3fbfac1fdfc800ffe597e7e17ffff8aafffd0055552a7c7f00a1aa55a4aa3fb2bf1fc5df00d8ff97d8e7"
    "7fe5ffaaebff003f552a687f0077aa558daa3f92bf1f95df0099ff97c4e77fc5ffaad5ff002a552a527f004caa5578aa"
    "3f72bf1f66df0059ff97b0e77fa5ffaac0ff0015552a3c7f0022aa5564aa3f52bf1f36df0019ff979ce77f85ffaaabff"
    "0000552d2a7f0800aa5c55aa4c3fbf391fdf2600ffa697e7997fffbdaaff150055422a7f3300aa7155aa6c3fbf691fdf"
    "6600ffb997e7b87fffd3aaff2a0055572a7f5d00aa8655aa8c3fbf991fdfa500ffcd97e7d87fffe8aaff3f00556d2a7f"
    "8800aa9b55aaac3fbfc81fdfe500ffe197e7f87ffffdaaff5500557f2a7caa00a1aa55a2bf3fb2df1fc5ff00d8e797d8"
    "ff7fe5ffaaeb55003f7f2a67aa0077aa558dbf3f92df1f95ff0099e797c4ff7fc5ffaad555002a7f2a52aa004caa5578"
    "bf3f72df1f66ff0059e797b0ff7fa5ffaac05500157f2a3caa0022aa5563bf3f52df1f36ff0019e7979cff7f85ffaaab"
)
PENS = tuple(tuple(bytes.fromhex(_PENS[place : place + 6])) for place in range(0, len(_PENS), 6))
BY_LAYER = 0, 256  # the pens
TYPE_BY_LAYER = 255
CONTINUOUS = 1
SYMBOLS = 240  # the first line type that's made of a block

# The number of each line type, its name, how long it is in millimetres on paper and in dots on the screen, and where it
# goes off and on again, in hundredths.
LINE_TYPES = (
    (1, "CONTINUOUS", 30, 32, (100,)),
    (2, "DASHED", 7.5, 32, (66, 100)),
    (3, "DOT", 2.5, 8, (5, 100)),
    (4, "CENTER", 20, 64, (62, 75, 87, 100)),
    (5, "DASHED2", 3.75, 16, (66, 100)),
    (6, "CENTER2", 11, 32, (62, 75, 87, 100)),
    (7, "DOT2", 1.25, 4, (5, 100)),
    (8, "DASHEDX2", 15, 64, (66, 100)),
    (9, "CENTERX2", 40, 128, (62, 75, 87, 100)),
    (10, "DOTX2", 5, 16, (2, 100)),
    (11, "BORDER", 17.5, 64, (29, 43, 71, 85, 86, 100)),
    (12, "BORDER2", 8.75, 32, (29, 43, 71, 85, 86, 100)),
    (13, "BORDERX2", 35, 128, (29, 43, 71, 85, 86, 100)),
    (14, "DASHDOT", 10, 32, (50, 75, 76, 100)),
    (15, "DASHDOT2", 6, 16, (50, 75, 76, 100)),
    (16, "DASHDOTX2", 20, 64, (50, 75, 76, 100)),
    (17, "DIVIDE", 12.5, 64, (40, 60, 61, 80, 81, 100)),
    (18, "DIVIDE2", 6.25, 32, (40, 60, 61, 80, 81, 100)),
    (19, "DIVIDEX2", 25, 128, (40, 60, 61, 80, 81, 100)),
    (20, "HIDDEN", 3.75, 8, (66, 100)),
    (21, "HIDDEN2", 1.875, 4, (66, 100)),
    (22, "HIDDENX2", 7.5, 15, (66, 100)),
    (23, "PHANTOM", 25, 50, (50, 60, 70, 80, 90, 100)),
    (24, "PHANTOM2", 12.5, 25, (50, 60, 70, 80, 90, 100)),
    (25, "PHANTOMX2", 50, 100, (50, 60, 70, 80, 90, 100)),
    (26, "ISO02", 15, 30, (80, 100)),
    (27, "ISO03", 30, 60, (40, 100)),
    (28, "ISO04", 30, 60, (80, 90, 91, 100)),
    (29, "ISO05", 33, 66, (73, 82, 83, 91, 92, 100)),
    (30, "ISO06", 36, 72, (64, 73, 74, 82, 83, 91, 92, 100)),
    (31, "ISO07", 3, 6, (5, 100)),
    (32, "ISO08", 36, 72, (66, 75, 91, 100)),
    (33, "ISO09", 45, 90, (53, 60, 73, 80, 93, 100)),
    (34, "ISO10", 18, 36, (66, 83, 84, 100)),
    (35, "ISO11", 33, 66, (36, 45, 82, 91, 92, 100)),
    (36, "ISO12", 21, 42, (57, 71, 72, 86, 87, 100)),
    (37, "ISO13", 36, 72, (33, 42, 75, 83, 84, 92, 93, 100)),
    (38, "ISO14", 24, 48, (50, 63, 64, 75, 76, 88, 89, 100)),
    (39, "ISO15", 39, 78, (31, 38, 69, 77, 78, 85, 86, 92, 93, 100)),
)

# The widths of the letters from space to ~ in Arial and Times, in thousandths of their size.
_SANS = (
    "278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 "
    "556 278 278 584 584 584 556 1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 667 778 "
    "722 667 611 722 667 944 667 667 611 278 278 278 469 556 333 556 556 500 556 556 278 556 556 222 222 "
    "500 222 833 556 556 556 556 333 500 278 556 500 722 500 500 500 334 260 334 584 "
)
_SERIF = (
    "250 333 408 500 500 833 778 180 333 333 500 564 250 333 250 278 500 500 500 500 500 500 500 500 500 "
    "500 278 278 564 564 564 444 921 722 667 667 722 611 556 722 722 333 389 722 611 889 722 722 556 722 "
    "667 556 611 722 722 944 722 722 611 333 278 333 469 500 333 444 500 444 500 444 333 500 500 278 278 "
    "500 278 778 500 500 500 500 333 389 278 500 500 722 500 500 444 480 200 480 541 "
)
SANS, SERIF = (tuple(map(int, widths.split())) for widths in (_SANS, _SERIF))
SERIFS = "times", "roman", "georgia", "garamond", "palatino"  # in the names of fonts that are like Times
EM = 1  # the size that a font is drawn at, for each unit of its height in the file
CAPITALS = 0.688, 0.655  # how high they are, in Arial and in Times
AVERAGE = 0.585  # the width of the letters that a width in the file is for


def is_serif(font):
    return any(name in font.lower() for name in SERIFS)


def capital(font):
    """How high a capital is, for each unit of the height in the file."""
    return EM * CAPITALS[is_serif(font)]


def length_of(text, font="Arial"):
    """How long a text is, for each unit of its font's size."""
    if "courier" in font.lower():
        return 0.6 * len(text)
    widths = SERIF if is_serif(font) else SANS
    return sum(widths[ord(letter) - 32] if " " <= letter <= "~" else 556 for letter in text) / 1000


def dashes_of(length, places):
    """How long each dash and gap is, or nothing if it doesn't have any."""
    lengths = [(end - start) * length / 100 for start, end in zip((0, *places), places, strict=False)]
    return tuple(lengths) if len(lengths) > 1 and length > 0 and min(lengths) >= 0 else ()
