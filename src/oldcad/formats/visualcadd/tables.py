"""What the program knows and a file doesn't say: its colours, its fonts and its units."""

import math

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
SPACE = 500  # how wide one is
OTHER = 600  # and a letter that isn't in the table below
MARKS = {"°": 200, "±": 400, "Ø": 800}
USUAL_FONT = "ENGINEER"  # that dimensions are written in
LETTER = 0.65  # how wide most letters are, in heights
CAPITAL = 0.875  # how high a capital is in one of the fonts of Windows, in heights
MEASURES = ("in", "ft", "ft", "in", "ft", "ft", "mm", "cm", "m")  # the unit for each way to write a length
INCHES = {"in": 1, "ft": 12, "mm": 1 / 25.4, "cm": 1 / 2.54, "m": 1 / 0.0254}  # in each unit


def width(text, font, spacing=0.2, proportional=True):
    """How long a line of text is, in heights. The program's own fonts all have letters in a square."""
    if not proportional:
        return len(text)
    widths = WIDTHS.get(font.upper(), WIDTHS[USUAL_FONT])
    letters = (widths[ord(letter) - 32] if " " <= letter <= "~" else MARKS.get(letter, OTHER) for letter in text)
    return sum(letters) / 1000 + spacing * max(0, len(text) - 1)


def length_text(inches, units):
    """A length as the program writes it. `units` are the settings for that, which are property 22."""
    marks, leading, joined, places, parts, way = units.unpack("BxBxB3xBBH")
    sign, inches = "-" if inches < 0 else "", abs(inches)
    feet = way in (1, 4)
    fraction = way in (3, 4, 5)
    unit = MEASURES[way] if way < len(MEASURES) else "in"
    value = inches if feet else inches / INCHES[unit]
    whole = ""
    if fraction:
        step = max(1, parts)
        count = math.floor(value * step + 0.5)
        if feet:
            whole, count = divmod(count, 12 * step)
        number, count = divmod(count, step)
        shared = math.gcd(count, step)
        part = f"{count // shared}/{step // shared}" if count else ""
        text = f"{number} {part}" if part and (number or leading) else part or str(number)
    else:
        places = min(places, MOST_PLACES)
        value = float(f"{value:.{places}f}")
        if feet:
            whole = int(value // 12)
            value -= 12 * whole
        text = f"{value:.{places}f}"
        if not leading and places and text.startswith("0."):
            text = text[1:]
    if feet:
        return f"{sign}{whole}'{'-' if joined else ' '}{text}\""
    return sign + text + (ENDINGS[unit] if marks else "")


def angle_text(angle, units):
    """An angle that was measured, in degrees."""
    return f"{math.degrees(angle):.{min(units.unpack('B', 8), MOST_PLACES)}f}" + ("°" if units.unpack("B") else "")


MOST_PLACES = 15
ENDINGS = {"in": '"', "ft": "'", "mm": "mm", "cm": "cm", "m": "m"}
# The red, green and blue of each colour, as the program shows it on its black screen.
_COLOURS = """
ffffff000080008000008080800000800080808000808080c0c0c00000ff00ff0000ffffff0000ff00ffffff00ffffff
fffffff0f0ffdedeffcfcfffbfbfffb0b0ff9e9eff8f8fff8080ff7070ff5e5eff4f4fff4040ff2e2eff1f1fff0f0fff
0000ff0000ed0000de0000cc0000ba0000ab000099000087000078000066000054000045000033000021000012000000
fffffffaf0fff7defff5cffff0bfffedb0ffe89effe68fffe380ffde70ffd95effd64fffd440ffcf2effcc1fffc70fff
c400ffb800edab00de9e00cc8f00ba8200ab7500996900875c00784f00664000543300452600331a00210d0012030303
fcfcfcfff0f5ffdeedffcfe3ffbfdbffb0d1ff9ec9ff8fc2ff80b8ff70b0ff5ea6ff4f9eff4094ff2e8cff1f82ff0f7a
f70073ed006bde0061cc005cba0054ab004a99004587003d78003666002e54002645001f33001721000f120008030303
fcfcfcfff5f0ffe8deffdecfffd4bfffc7b0ffbf9effb38fffa880ff9e70ff915eff874fff7d40ff732eff661fff5c0f
ff5200ed4d00de4700cc4000ba3d00ab3600993000872b00782600662100541c00451400330f00210a00120500050505
fafafafcfff0faffdefaffcff7ffbff5ffb0f5ff9ef2ff8ff2ff80f0ff70edff5eedff4febff40e8ff2ee8ff1fe6ff0f
e6ff00d6ed00c7de00b8cc00a6ba0099ab008a99007a87006b78005c66004d54003d45002e33001f21000f1200050505
fafafaf2fff0e3ffded6ffcfc7ffbfbaffb0abff9e9eff8f8fff8082ff7073ff5e66ff4f57ff404aff2e3bff1f2eff0f
1fff001ced001ade0017cc0017ba0014ab001299000f87000d78000d66000a5400084500053300052100031200050505
fafafaf0fffadefff2cfffedbfffe8b0ffe39effde8fffd680ffd170ffcc5effc74fffc240ffba2effb51fffb00fffab
00ffa600ed9900de8f00cc8200ba7800ab6e00996100875700784d00664000543600452b00332100211400120a080808
f7f7f7f0f0f0e8e8e8e0e0e0d9d9d9d1d1d1c7c7c7bfbfbfb8b8b8b0b0b0a8a8a8a1a1a19999998f8f8f878787808080
"""
# How wide each letter of its own fonts is from " " to "~", in thousandths of the height.
_WIDTHS = {
    "AEC_TECH": """
500 183 457 778 599 754 738 183 185 185 637 670 183 670 183 777 803 399 640 698 754 668 746 685 716 746 183
183 670 670 670 553 714 777 674 708 682 682 682 710 682 240 512 683 683 991 683 802 638 802 685 687 731 685
777 1320 685 731 685 183 777 183 685 1188 183 514 515 475 516 565 362 515 460 183 274 457 258 932 473 545
516 516 402 465 350 473 487 720 457 484 411 213 10 213 653
""",
    "ANTIQUE": """
500 129 403 778 622 756 756 129 194 194 637 670 129 670 129 777 806 215 651 718 754 701 751 696 730 751 129
129 670 670 670 569 749 849 680 717 684 682 682 719 762 160 604 763 683 991 763 806 644 806 765 713 731 765
851 1390 765 765 685 183 777 183 685 1188 129 570 456 480 458 457 457 482 510 107 405 511 458 664 511 540
431 540 513 478 490 513 570 931 513 513 459 221 10 221 666
""",
    "ARCHITEK": """
500 35 118 819 598 754 553 106 197 197 433 511 143 518 35 654 837 10 659 562 799 640 635 677 788 604 35 146
397 401 397 434 777 831 852 707 782 701 701 722 829 10 722 759 759 887 819 829 686 829 689 829 804 684 900
949 876 876 832 259 654 259 658 1000 106 445 432 435 443 453 401 479 429 21 294 434 10 547 396 510 426 446
384 500 401 395 366 455 383 412 559 203 10 203 594
""",
    "ENGINEER": """
500 60 255 651 572 741 771 73 151 151 361 401 73 401 73 530 671 10 567 629 702 609 582 593 534 602 73 73 346
401 346 518 649 734 576 695 654 636 624 738 648 10 592 619 597 701 626 650 533 652 556 590 660 635 631 775
701 701 657 222 530 222 458 1000 73 506 506 506 506 567 379 516 496 26 441 418 10 553 358 596 506 516 365
362 272 358 410 466 427 510 479 248 10 248 630
""",
    "HELVET": """
500 127 353 726 667 1143 808 129 306 303 420 670 147 330 142 406 640 340 658 654 683 662 651 656 659 647 146
146 677 680 679 596 1261 876 751 866 796 729 674 917 775 140 569 798 627 948 787 971 722 972 819 789 789 770
849 1252 868 897 767 268 406 257 525 828 292 687 646 613 647 651 334 634 572 115 236 613 116 954 586 656 646
645 349 589 334 574 657 967 630 631 592 323 84 323 598
""",
    "MAIN": """
500 62 250 634 675 713 675 50 125 125 188 500 62 500 62 750 650 250 650 650 650 650 650 675 650 650 62 62
375 500 375 650 725 750 750 750 750 750 750 750 750 250 760 750 750 750 750 750 750 750 750 750 750 760 750
750 750 750 750 125 750 125 500 750 50 650 650 650 660 650 700 650 650 250 450 700 250 650 650 650 650 660
650 650 650 650 650 650 675 650 650 188 10 188 450
""",
    "RNEWS": """
500 168 482 716 594 1000 1024 218 405 405 537 787 217 797 174 412 651 391 683 566 675 584 627 627 573 627
162 217 787 787 797 538 1273 1053 891 892 999 853 747 1008 1000 423 543 997 854 1198 1041 972 757 972 937
659 831 1054 1058 1385 1054 1056 864 323 412 323 649 784 223 609 703 565 707 567 594 681 737 339 407 719 339
1152 737 648 702 708 503 458 405 745 732 1071 682 742 576 408 60 408 744
""",
}
# The line types that every file has, from 1. A gap is less than 0 and a dot is 0, and W is for ones in the drawing's unit.
_STYLES = """
0.87 -0.13, 0.65 -0.35, 0.5 -0.5, 0.35 -0.65, 0.6 -0.2 0 -0.2, 0.6 -0.15 0.1 -0.15, 0.6 -0.133 0 -0.134 0
-0.133, 0.6 -0.08 0.08 -0.08 0.08 -0.08, 0 -0.1, 0.24 -0.08, 0.115 -0.05, 0.115 -0.07 1.01 -0.07, 0.99 -0.05
0.115 -0.05 0.115 -0.05, 0.6 -0.2 0.6 -0.2 0 -0.2, 0.85 -0.05 0.05 -0.05, 0.75 -0.05 0.05 -0.05 0.05 -0.05, 0.65
-0.05 0.05 -0.05 0.05 -0.05 0.05 -0.05, 0.125 -0.08, 1 -0.08 0.13 -0.08 0.13 -0.08, 2 -0.08 0.13 -0.08 0.13
-0.08, 3 -0.08 0.13 -0.08 0.13 -0.08, 0.05 -0.05 1.18 -0.05, 0.05 -0.05 2.35 -0.05, 0.05 -0.05 4.7 -0.05, 0.3
-0.05 0.05 -0.05 0.05 -0.05 0.05 -0.05, 0.6 -0.05 0.05 -0.05 0.05 -0.05 0.05 -0.05, 1.2 -0.05 0.05 -0.05 0.05
-0.05 0.05 -0.05, 1.22 -0.08, 0.72 -0.08, 0.42 -0.08, 0.05 -0.03, 0.01 -0.03, 0.01 -0.05, 0.01 -0.08, 0 -0.05, 0
-0.08, 0 -0.13, 0.3 -0.08 0.01 -0.08, 0.6 -0.08 0.01 -0.08, 1.2 -0.08 0.01 -0.08, 0.3 -0.08 0.01 -0.08 0.01
-0.08, 0.6 -0.08 0.01 -0.08 0.01 -0.08, 1.2 -0.08 0.01 -0.08 0.01 -0.08, 0.3 -0.08 0.01 -0.08 0.01 -0.08 0.01
-0.08, 0.6 -0.08 0.01 -0.08 0.01 -0.08 0.01 -0.08, 1.2 -0.08 0.01 -0.08 0.01 -0.08 0.01 -0.08, 0.3 -0.08 0.3
-0.08 0.01 -0.08, 0.6 -0.08 0.6 -0.08 0.01 -0.08, 1.2 -0.08 1.2 -0.08 0.01 -0.08, 11.52 -3.84 W
"""
PALETTE = tuple(tuple(bytes.fromhex("".join(_COLOURS.split()))[place : place + 3]) for place in range(0, 768, 3))
WIDTHS = {name: tuple(map(int, widths.split())) for name, widths in _WIDTHS.items()}
STYLES = {0: ((), False)}
for _number, _style in enumerate(_STYLES.split(","), 1):
    STYLES[_number] = tuple(map(float, _style.replace("W", "").split())), "W" in _style
