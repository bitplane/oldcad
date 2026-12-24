"""What goes wrong when reading a drawing."""


class FormatError(ValueError):
    """The file isn't a drawing, or it's damaged."""
