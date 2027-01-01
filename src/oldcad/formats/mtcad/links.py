"""Finds the files that a drawing is linked to, as it only has their names."""

from oldcad.shared.beside import stays


def load(beside, name):
    """What's in a file that a drawing names, or None if it isn't there.

    The name can be a whole path on the computer that the drawing was made on. The file is looked for in
    the drawing's own folder and in the ones below it that the path ends with, and nowhere else.
    """
    parts = name.replace("\\", "/").split("/")
    parts = parts[1:] if ":" in parts[0] and len(parts) > 1 else parts
    if not stays("/".join(parts)):
        return None
    return next(filter(None, (beside("/".join(parts[start:])) for start in range(len(parts)))), None)
