"""What programs for the Commodore 64 have in common."""

# The colours that the machine has, by their numbers, as they look on a monitor.
BLACK, WHITE, LIGHT_RED, DARK_GREY, LIGHT_GREY = 0, 1, 10, 11, 15
COLOURS = tuple(
    tuple(bytes.fromhex(one))
    for one in [
        "000000",
        "ffffff",
        "813338",
        "75cec8",
        "8e3c97",
        "56ac4d",
        "2e2c9b",
        "edf171",
        "8e5029",
        "553800",
        "c46c71",
        "4a4a4a",
        "7b7b7b",
        "a9ff9f",
        "706deb",
        "b2b2b2",
    ]
)
