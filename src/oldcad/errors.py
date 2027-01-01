"""What goes wrong with a drawing."""


class FormatError(ValueError):
    """Something's wrong with a file, or with what should go in one. It's always one of the kinds below."""


class UnknownFormat(FormatError):
    """It isn't a kind of file that oldcad knows, or there's no telling which one is meant."""


class DamagedFile(FormatError):
    """The file is from a program that oldcad knows, but there's something wrong in it."""


class CannotWrite(FormatError):
    """The format has no room for the drawing, or nothing in common with it."""
