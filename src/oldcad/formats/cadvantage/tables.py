"""What's the same in every CAD Vantage drawing, and isn't in the file: line types and the sizes of Windows' letters."""

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
# The dashes and gaps of each line type, in dots of the screen.
DASHES = (), (18, 6), (3, 3), (9, 6, 3, 6), (9, 3, 3, 3, 3, 3)
INVISIBLE = 5  # a line type that Windows has, though the program never offers it
BOLD = 600  # how heavy the letters of a bold font are, at least
PLAIN_WEIGHT, BOLD_WEIGHT = 400, 700
SYSTEM = "System"  # what a text without a font is in
SYSTEM_DOTS = 16  # how high its letters are, which are always the same size on the screen
WINDOW_DOTS = 483  # how high the drawing is on the screen, in the program's window as it opens
INCH = 25.4


IN_LINES = "modern", "roman", "script"
LIFT = (
    0.37  # of its height, that Windows lifts a text like that off its line if it goes straight up and is on a baseline
)
IN_DOTS = "courier", "fixedsys", "ms sans serif", "ms serif", "small fonts", "system", "terminal"
ONE_SIZE = "fixedsys", "system", "terminal"


def rgb(colour):
    """The red, green and blue of a colour as it's stored."""
    return colour & 255, colour >> 8 & 255, colour >> 16 & 255


def stored(rgb):
    return rgb[0] | rgb[1] << 8 | rgb[2] << 16
